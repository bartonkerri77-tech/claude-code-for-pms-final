# Original, simple soundtrack synthesized from scratch (no samples). 96 bpm, A minor -> C major ending.
import math,random,wave,struct,sys
import json as _j
# optional 2nd arg: section times as JSON; defaults fit the 102.5 s cut
SEC={'dur':102.5,'bass':6,'research':23,'reveal':35,'proto':60.5,'end':97.5}
if len(sys.argv)>2: SEC.update(_j.loads(sys.argv[2]))
SR=22050; DUR=SEC['dur']; N=int(SR*DUR); out=[0.0]*N
BEAT=60/96; BAR=4*BEAT
def hz(m): return 440*2**((m-69)/12)
TL=2048
SINE=[math.sin(2*math.pi*i/TL) for i in range(TL)]
SOFT=[math.sin(2*math.pi*i/TL)+.3*math.sin(4*math.pi*i/TL)+.12*math.sin(6*math.pi*i/TL) for i in range(TL)]
TRI=[(4*abs(i/TL-.5)-1) for i in range(TL)]
def note(t0,dur,midi,amp,table=SINE,att=.01,rel=.2,det=0.0):
    f=hz(midi)*(1+det); s0=int(t0*SR); n=int((dur+rel)*SR); ph=0.0; step=f*TL/SR
    for i in range(n):
        j=s0+i
        if j>=N: break
        t=i/SR
        env=min(1,t/att) if t<att else (1 if t<dur else max(0,1-(t-dur)/rel))
        out[j]+=amp*env*table[int(ph)%TL]; ph+=step
def pluck(t0,midi,amp):
    f=hz(midi); s0=int(t0*SR); n=int(.5*SR); step=f*TL/SR; ph=0.0
    for i in range(n):
        j=s0+i
        if j>=N: break
        out[j]+=amp*math.exp(-i/SR*9)*TRI[int(ph)%TL]; ph+=step
def kick(t0,amp):
    s0=int(t0*SR); ph=0.0
    for i in range(int(.28*SR)):
        j=s0+i
        if j>=N: break
        t=i/SR; f=48+90*math.exp(-t*28); ph+=2*math.pi*f/SR
        out[j]+=amp*math.exp(-t*11)*math.sin(ph)
random.seed(7)
def hat(t0,amp):
    s0=int(t0*SR); prev=0.0
    for i in range(int(.06*SR)):
        j=s0+i
        if j>=N: break
        x=random.uniform(-1,1); hp=x-prev; prev=x
        out[j]+=amp*math.exp(-i/SR*70)*hp
# progression: Am, F, C, G (2 bars each); roots in MIDI
PROG=[(57,[57,60,64]),(53,[53,57,60]),(48,[52,55,60]),(55,[55,59,62])]
END=SEC['end']
t=0.0;k=0
while t<END:
    root,ch=PROG[k%4]; dur=min(2*BAR,END-t)
    # pad: two slightly detuned soft voices per chord tone
    pa=.045 if t<SEC['bass'] else .06
    for m in ch:
        note(t,dur,m+12,pa,SOFT,att=1.2,rel=1.0,det=.002); note(t,dur,m+12,pa*.7,SOFT,att=1.2,rel=1.0,det=-.003)
    # bass from 6 s
    if t>=SEC['bass']:
        for b in range(int(dur/BEAT)):
            if b%2==0: note(t+b*BEAT,BEAT*1.6,root-12,.16,SINE,att=.01,rel=.25)
    t+=2*BAR;k+=1
# drums and arp by section
b=0
while b*BEAT<END:
    tb=b*BEAT
    if tb>=SEC['research']: kick(tb,.5 if tb<SEC['reveal'] else .6)
    if tb>=SEC['reveal']: hat(tb+BEAT/2,.12)
    if SEC['proto']<=tb<END:
        k=int(tb/(2*BAR))%4; root,ch=PROG[k]
        seq=[ch[0]+24,ch[1]+24,ch[2]+24,ch[1]+24]
        pluck(tb,seq[b%4],.09); pluck(tb+BEAT/2,seq[(b+2)%4],.06)
    b+=1
# resolution: C major swell
for m in [48,55,60,64,67,72]:
    note(END,4.2,m+ (12 if m<55 else 0),.07,SOFT,att=.5,rel=1.2)
note(END,4.5,36,.18,SINE,att=.05,rel=1)
pluck(END,84,.1);pluck(END+.3,79,.08);pluck(END+.6,76,.07)
# master: fades and normalize
fi=int(1.5*SR); fo=int(2.5*SR)
for i in range(fi): out[i]*=i/fi
for i in range(fo): out[N-1-i]*=i/fo
pk=max(abs(x) for x in out) or 1; g=.85/pk
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in out)); w.close()
print('ok')
