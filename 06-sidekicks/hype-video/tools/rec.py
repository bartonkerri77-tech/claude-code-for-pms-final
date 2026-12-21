# Record an HTML timeline (window.render(t)) to MP4 via Chrome DevTools Protocol, stdlib only.
import sys,os,json,base64,socket,struct,subprocess,time,urllib.request,shutil,tempfile
src,out,dur,fps=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
prof=tempfile.mkdtemp(); frames=tempfile.mkdtemp(); port=9333
p=subprocess.Popen([CH,'--headless=new','--disable-gpu','--hide-scrollbars',f'--remote-debugging-port={port}','--window-size=1920,1080',f'--user-data-dir={prof}','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(50):
    try: tabs=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')); break
    except Exception: time.sleep(.2)
ws=[x for x in tabs if x['type']=='page'][0]['webSocketDebuggerUrl']
path=ws.split(f':{port}')[1]
s=socket.create_connection(('127.0.0.1',port))
key=base64.b64encode(os.urandom(16)).decode()
s.send(f'GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'.encode())
buf=b''
while b'\r\n\r\n' not in buf: buf+=s.recv(4096)
buf=buf.split(b'\r\n\r\n',1)[1]
def send(o):
    d=json.dumps(o).encode(); m=os.urandom(4); h=bytes([0x81])
    n=len(d); h+=bytes([0x80|n]) if n<126 else (bytes([0x80|126])+struct.pack('>H',n) if n<65536 else bytes([0x80|127])+struct.pack('>Q',n))
    s.sendall(h+m+bytes(b^m[i%4] for i,b in enumerate(d)))
def recvexact(n):
    global buf
    while len(buf)<n:
        c=s.recv(1<<20)
        if not c: raise SystemExit('closed')
        buf+=c
    r,buf=buf[:n],buf[n:]; return r
def recv():
    data=b''
    while True:
        b0,b1=recvexact(2); n=b1&127
        if n==126: n=struct.unpack('>H',recvexact(2))[0]
        elif n==127: n=struct.unpack('>Q',recvexact(8))[0]
        data+=recvexact(n)
        if b0&0x80: return json.loads(data)
i=[0]
def call(m,params=None):
    i[0]+=1; send({'id':i[0],'method':m,'params':params or {}})
    while True:
        r=recv()
        if r.get('id')==i[0]:
            if 'error' in r: raise SystemExit(str(r['error']))
            return r.get('result')
call('Emulation.setDeviceMetricsOverride',{'width':1920,'height':1080,'deviceScaleFactor':1,'mobile':False})
call('Page.enable'); call('Page.navigate',{'url':'file://'+os.path.abspath(src)+'?rec'})
time.sleep(2.5)
call('Runtime.evaluate',{'expression':'document.fonts.ready.then(()=>1)','awaitPromise':True})
N=int(dur*fps)
for f in range(N):
    call('Runtime.evaluate',{'expression':f'render({f/fps})'})
    r=call('Page.captureScreenshot',{'format':'jpeg','quality':92})
    open(f'{frames}/f{f:05d}.jpg','wb').write(base64.b64decode(r['data']))
    if f%300==0: print('frame',f,'/',N,flush=True)
p.terminate()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',f'{frames}/f%05d.jpg','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart',out],check=True)
shutil.rmtree(frames,ignore_errors=True); shutil.rmtree(prof,ignore_errors=True)
print('done',out)
