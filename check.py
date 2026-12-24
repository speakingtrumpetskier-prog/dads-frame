#!/usr/bin/env python3
"""Checks content.json, then stamps manifest.json so the frame picks it up. Run it before every push. Needs: pip install chess"""
import json,re,hashlib,os,sys,time,datetime,chess
C=json.load(open('content.json'));D=C['days'];bad=[]
SHOW=['mon','tue','wed','thu','fri','sat','sun']
FIRST=[str(datetime.date(2026,12,25)+datetime.timedelta(i)) for i in range(7)]
def say(k,m):bad.append(f'{k}: {m}')
def board(c,k):
    b=chess.Board(None)
    for side,t in((chess.WHITE,c['board']['white']),(chess.BLACK,c['board']['black'])):
        for q in t.split():
            m=re.fullmatch(r'([KQRBN]?)([a-h][1-8])',q)
            if not m:say(k,'bad piece '+q);continue
            b.set_piece_at(chess.parse_square(m[2]),chess.Piece(chess.PIECE_SYMBOLS.index((m[1] or 'P').lower()),side))
    return b
def chess_day(c,k):
    b=board(c,k)
    for i,s in enumerate(c['steps']):
        if s.get('reset'):b=board(c,k);continue
        if s.get('move'):
            if ' ' in s['move'].strip():say(k,f'step {i}: one move per step (no castling)');return
            m=chess.Move.from_uci(s['move']);p=b.piece_at(m.from_square)
            if not p:say(k,f'step {i}: nothing on {s["move"][:2]}');return
            b.turn=p.color
            if m.promotion:say(k,f'step {i}: promotion is not drawn');return
            if not b.is_legal(m):say(k,f'step {i}: {s["move"]} is not legal');return
            b.push(m)
        if 'checkmate' in s.get('say','').lower() and not b.is_checkmate():say(k,f'step {i}: says checkmate, and it is not')
        if s.get('fall'):
            p=b.piece_at(chess.parse_square(s['fall']))
            if not p or p.piece_type!=chess.KING or not b.is_checkmate():say(k,f'step {i}: only a checkmated king falls over')
        if len(s.get('say',''))>42:say(k,f'step {i}: line is over 42 letters')
for k,c in D.items():
    d=datetime.date.fromisoformat(k)
    if c['id']!=SHOW[d.weekday()]:say(k,f"{c['id']} is the wrong show for a {d:%A}")
    if not c.get('h'):say(k,'no headline')
    if len(c.get('h',''))>(34 if c['id'] in('tue','wed') else 90):say(k,'headline too long')
    if len(c.get('p',''))>(95 if c['id']=='tue' else 185):say(k,'text too long')
    if len(c.get('note',''))>140:say(k,'note too long')
    if '\u2014' in json.dumps(c,ensure_ascii=False):say(k,'has a long dash')
    for u in([c['url']] if 'url' in c else [])+c.get('photos',[]):
        if not u.startswith('https://'):say(k,'link must start with https://')
    if c['id']=='tue' and not(c.get('price') and c.get('from') and c.get('url')):say(k,'needs price, from and url')
    if c['id']=='wed':chess_day(c,k)
for k in FIRST:
    if k not in D:say(k,'the first week must stay in the file')
if bad:print('\n'.join(bad));sys.exit(1)
f={}
for r,_,n in os.walk('.'):
    if '.git' in r.split(os.sep):continue
    for x in n:
        p=os.path.relpath(os.path.join(r,x),'.')
        if p in('index.html','content.json') or p.startswith('films/'):f[p]=hashlib.sha256(open(p,'rb').read()).hexdigest()
m=json.load(open('manifest.json')) if os.path.exists('manifest.json') else {}
if m.get('files')!=f:json.dump({'v':max(int(time.time()),m.get('v',0)+1),'files':dict(sorted(f.items()))},open('manifest.json','w'),indent=1)
last=max(D);print('ok',len(D),'days, last',last,'version',json.load(open('manifest.json'))['v'])
