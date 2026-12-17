"""The same keys must give the same signs on the Latin, Russian and Ukrainian keyboards.

Checks every fifth combination; --all checks every one.
"""
import itertools
import random
import sys
import unicodedata as U
from engine import load
T = {'la': load('mantra_svara'), 'ru': load('mantra_svara_ru'), 'uk': load('mantra_svara_uk')}
LA='aiueorlmnhtdskg'; CY={'ru':'аиуеорлмнхтдшкг','uk':'аіуеорлмнхтдшкг'}
def tr(s,l):
    d=dict(zip(LA+LA.upper()+'ŋŊ',CY[l]+CY[l].upper()+'ӈӇ')); return ''.join(d.get(c,c) for c in s)
N=lambda s:U.normalize('NFD',s)
SIG='./\\!`~_+1*- '
seqs=set()
let=LA+LA.upper()
for n in(1,2,3): seqs|={''.join(x) for x in itertools.product('aAiuerlmnhtdskg'+SIG,repeat=n)} if n<3 else set()
for a in ['','.','`','~','_','.+','*','n+']:
    for c in let:
        for b in ['',c,c+c,'+'+c,'h']:
            for s in ['','/','//','///','\\','\\\\','\\\\\\','!','!!','/\\','\\/','/!','!/','\\\\/','//!','*4','*20','*+4','*4+2','/*1','{BKSP}','/{BKSP}','\\\\{BKSP}','!{BKSP}','~~','~~/']: seqs.add(a+c+b+s)
R=random.Random(7)
for _ in range(8000): seqs.add(''.join(R.choice(LA*2+'AIURMNOS'+SIG*3) for _ in range(R.randint(3,12))))
seqs=sorted(seqs,key=lambda q:(len(q),q))
if '--all' not in sys.argv: seqs=seqs[::5]
failed=0
for l in('ru','uk'):
    bad=n=0; sk=0; ex=[]
    for q in seqs:
        if 'n~~' in q.lower(): sk+=1; continue
        if (l=='uk' and any(x in q.lower() for x in('gg','g+g'))) or (l=='ru' and '`e' in q.lower()): sk+=1; continue
        for f in (0,):
            a=N(tr(N(T['la'](q,fresh=True)),l)); b=N(T[l](tr(q,l) if '{' not in q else tr(q.replace('{BKSP}','\1'),l).replace('\1','{BKSP}'),fresh=True)); n+=1
            if a!=b:
                bad+=1
                if len(ex)<25: ex.append((q,a,b,[f'{ord(c):04X}' for c in a],[f'{ord(c):04X}' for c in b]))
    failed+=bad
    print(l,'compared',n,'different',bad,'skipped',sk)
    for e in ex: print('  ',*e[:3],e[3],e[4])
sys.exit(failed > 0)
