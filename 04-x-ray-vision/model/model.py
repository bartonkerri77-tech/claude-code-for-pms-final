"""Replay model of Dispatch ranking, built from 00-rook/code/dispatch-routing.

Facts used: ping history (rook-database), each responder's 5- and 14-minute
areas (travel_times), and the scoring rules in config.py / history.py / routing.py.
Assumptions (labelled in output): everyone listed for an area is available;
capability match is equal for all (callouts carry no required tags); each
responder answers at random with their own observed take / turn-down / miss
rates for that period and distance (home 5 min vs 14 min).
"""
import random, sys, json
from collections import defaultdict, Counter

D = sys.argv[1] if len(sys.argv) > 1 else '.'
R = dict(x.split('=') for x in "a=Captain Vantage;b=Cindermark;c=Corporal Ashgrove;d=Farlight;e=Halfmoon;f=Ironvale;g=Meteor Mite;h=Nightwell;i=Sgt. Bulwark;j=Sgt. Falkirk;k=Stormwrack;l=The Drift;m=The Gale;n=The Longcast;o=The Undertow;p=Vesper".split(';'))
A = dict(x.split('=') for x in "A=Eastgate;B=Foundry Row;C=Greenway;D=Harborside;E=Hillcrest;F=Kingsbridge;G=Lakeshore;H=Midtown;I=Mill District;J=Northfield;K=Old Town;L=Riverside;M=Southport;N=Uptown;O=Westbury".split(';'))
NEAR = {  # responder -> {area: est minutes}, from travel_times (<=14 min)
 'Meteor Mite':'Eastgate=5 Foundry Row=14 Midtown=14','The Gale':'Eastgate=5 Foundry Row=14 Midtown=14',
 'Sgt. Bulwark':'Foundry Row=5 Eastgate=14 Uptown=14','The Drift':'Greenway=5 Harborside=14 Southport=14',
 'The Undertow':'Harborside=5 Greenway=14 Riverside=14 Southport=14','Captain Vantage':'Hillcrest=5 Midtown=14 Old Town=14',
 'Sgt. Falkirk':'Kingsbridge=5 Northfield=14 Uptown=14','The Longcast':'Lakeshore=5 Old Town=14 Westbury=14',
 'Nightwell':'Midtown=5 Eastgate=14 Hillcrest=14 Old Town=14','Cindermark':'Mill District=5 Riverside=14 Uptown=14',
 'Corporal Ashgrove':'Northfield=5 Kingsbridge=14 Westbury=14','Vesper':'Old Town=5 Hillcrest=14 Lakeshore=14 Midtown=14',
 'Ironvale':'Riverside=5 Harborside=14 Mill District=14','Stormwrack':'Southport=5 Greenway=14 Harborside=14',
 'Farlight':'Uptown=5 Foundry Row=14 Kingsbridge=14 Mill District=14','Halfmoon':'Westbury=5 Lakeshore=14 Northfield=14'}
# area names contain spaces: re-parse properly
EST = {}
for r, s in NEAR.items():
    parts = s.split('=')
    area = parts[0]
    for p in parts[1:]:
        mins, _, nxt = p.partition(' ')
        EST[(r, area)] = int(mins); area = nxt
CANDS = defaultdict(list)
for (r, a), m in EST.items(): CANDS[a].append(r)
FOUR = {'Farlight', 'The Undertow', 'Vesper', 'Meteor Mite'}

toks = open(f'{D}/pings.txt').read().split()
bits = open(f'{D}/bits.txt').read().strip()
assert len(toks) == len(bits) == 1319, (len(toks), len(bits))
calls = []
for t, b in zip(toks, bits):
    mmdd, area, s = t[:4], A[t[4]], t[5:]
    pings = []
    for i in range(0, len(s), 2):
        r, o = R[s[i]], s[i+1]
        out = 'missed' if o == 'm' else 'turned down'
        pings.append([r, out])
    if b == '1': pings[-1][1] = 'taken'
    calls.append({'post': mmdd >= '0812', 'area': area, 'pings': pings, 'day': mmdd})

def prox(m): return 0.0 if m >= 45 else 1 - m / 45
def band(r, a): return 'home' if EST[(r, a)] == 5 else 'away'

# --- observed behaviour rates, per responder x period x band, smoothed toward the pooled band rate
def rates(post):
    cnt = defaultdict(Counter); pool = defaultdict(Counter)
    for c in calls:
        if c['post'] != post: continue
        for r, o in c['pings']:
            k = band(r, c['area']); cnt[(r, k)][o] += 1; pool[k][o] += 1
    out = {}
    for r in NEAR:
        for k in ('home', 'away'):
            pt = sum(pool[k].values()); n = cnt[(r, k)]; tot = sum(n.values()) + 3
            out[(r, k)] = {o: (n[o] + 3 * pool[k][o] / pt) / tot for o in ('taken', 'turned down', 'missed')}
    return out
PRE, POST = rates(False), rates(True)

OLD = dict(wp=0.45, wa=0.40); NEW = dict(wp=0.60, wa=0.25)
def clamp(x): return max(0.0, min(1.0, x))
def update(sc, r, o, miss_pen=0.12):
    sc[r] = clamp(sc[r] + (0.08 if o == 'taken' else -(miss_pen if o == 'missed' else 0.12)))

def replay_actual(period_post, start=None):
    """Apply the code's scoring rules to the real pings, in order."""
    sc = dict(start) if start else {r: 0.5 for r in NEAR}
    for c in calls:
        if c['post'] != period_post: continue
        for r, o in c['pings']: update(sc, r, o)
    return sc

def rank(sc, area, w):
    return sorted(CANDS[area], key=lambda r: -(w['wp'] * prox(EST[(r, area)]) + w['wa'] * sc[r] + 0.15))

def simulate(start, w, beh, post=True, miss_pen=0.12, runs=400, seed=1):
    agg = Counter(); untaken = 0; first_near = 0; n_calls = 0; endsc = Counter()
    for k in range(runs):
        rnd = random.Random(seed + k); sc = dict(start)
        for c in calls:
            if c['post'] != post: continue
            n_calls += 1; a = c['area']; order = rank(sc, a, w); got = False
            if EST[(order[0], a)] == 5: first_near += 1
            for r in order:
                p = beh[(r, band(r, a))]; x = rnd.random()
                o = 'taken' if x < p['taken'] else ('turned down' if x < p['taken'] + p['turned down'] else 'missed')
                agg[r] += 1; update(sc, r, o, miss_pen)
                if o == 'taken': got = True; break
            if not got: untaken += 1
        for r in NEAR: endsc[r] += sc[r]
    return {'pings': {r: agg[r] / runs for r in NEAR}, 'untaken': untaken / n_calls,
            'first_near': first_near / n_calls, 'score': {r: endsc[r] / runs for r in NEAR}}

def wait90(beh, f):
    """#1 assumption: a share f of each responder's EXTRA misses since 4.2
    (above their own pre-4.2 miss rate for that band) would have been answered
    yes within 90s."""
    out = {}
    for key, p in beh.items():
        extra = max(0.0, p['missed'] - PRE[key]['missed']) * f
        out[key] = {'taken': p['taken'] + extra, 'turned down': p['turned down'], 'missed': p['missed'] - extra}
    return out

def actual(post):
    n = Counter(); un = 0; fn = 0; k = 0
    for c in calls:
        if c['post'] != post: continue
        k += 1
        for r, _ in c['pings']: n[r] += 1
        if c['pings'][-1][1] != 'taken': un += 1
        if EST[(c['pings'][0][0], c['area'])] == 5: fn += 1
    return {'pings': dict(n), 'untaken': un / k, 'first_near': fn / k}

if __name__ == '__main__':
    start12 = replay_actual(False)
    reset = {r: 0.5 for r in NEAR}
    # how often does the real first ping match the code's top-ranked responder?
    def agreement(post, w):
        sc = dict(start12) if post else {r: 0.5 for r in NEAR}; hit = n = 0
        for c in calls:
            if c['post'] != post: continue
            n += 1; hit += rank(sc, c['area'], w)[0] == c['pings'][0][0]
            for r, o in c['pings']: update(sc, r, o)
        return hit / n
    S = {
      'Actual (database)': None,
      'Model: 4.2 as shipped': dict(start=start12, w=NEW, beh=POST),
      '#2 Misses cost nothing': dict(start=start12, w=NEW, beh=POST, miss_pen=0.0),
      '#4 Old weights (0.45 / 0.40)': dict(start=start12, w=OLD, beh=POST),
      '#1 90s wait, half of extra misses answered': dict(start=start12, w=NEW, beh=wait90(POST, 0.5)),
      '#1 90s wait, all extra misses answered': dict(start=start12, w=NEW, beh=wait90(POST, 1.0)),
      '#1 + #2 together (all extra answered, misses free)': dict(start=start12, w=NEW, beh=wait90(POST, 1.0), miss_pen=0.0),
      'Check: 4.2 as shipped, scores reset to 0.5 on 12 Aug': dict(start=reset, w=NEW, beh=POST),
    }
    res = {}
    for name, cfg in S.items():
        res[name] = actual(True) if cfg is None else simulate(**cfg)
    pre_model = simulate(reset, OLD, PRE, post=False)
    out = {'start12': start12, 'agree_pre': agreement(False, OLD), 'agree_post': agreement(True, NEW),
           'pre_actual': actual(False), 'pre_model': pre_model, 'res': res, 'four': sorted(FOUR),
           'post_rates_four': {r: POST[(r, 'home')] for r in FOUR}, 'pre_rates_four': {r: PRE[(r, 'home')] for r in FOUR}}
    json.dump(out, open(f'{D}/results.json', 'w'), indent=1)
    weeks = 26 / 7
    print('code-top matches real first ping: pre %.0f%%, post %.0f%%' % (100 * out['agree_pre'], 100 * out['agree_post']))
    print('pre-4.2 check  actual untaken %.1f%% near-first %.0f%% | model untaken %.1f%% near-first %.0f%%' % (
        100 * out['pre_actual']['untaken'], 100 * out['pre_actual']['first_near'], 100 * pre_model['untaken'], 100 * pre_model['first_near']))
    print('scores at 12 Aug (replay from 0.5 on 29 Jun):', {r: round(v, 2) for r, v in start12.items() if r in FOUR}, 'others min', round(min(v for r, v in start12.items() if r not in FOUR), 2))
    print('%-55s %8s %8s %8s %8s' % ('scenario (12 Aug-6 Sep)', 'four/wk', 'other12', 'untaken', 'nearfirst'))
    for name, x in res.items():
        f4 = sum(x['pings'].get(r, 0) for r in FOUR) / weeks / 4
        o12 = sum(v for r, v in x['pings'].items() if r not in FOUR) / weeks / 12
        print('%-55s %8.1f %8.1f %7.1f%% %7.0f%%' % (name, f4, o12, 100 * x['untaken'], 100 * x['first_near']))
    print('four end scores:', {k: round(sum(v['score'][r] for r in FOUR) / 4, 2) for k, v in res.items() if 'score' in v})
    print('pre-4.2 pings/wk per responder, four:', round(sum(out['pre_actual']['pings'].get(r, 0) for r in FOUR) / (44 / 7) / 4, 1))
    print('post home rates four:', {r: {k: round(v, 2) for k, v in p.items()} for r, p in out['post_rates_four'].items()})
