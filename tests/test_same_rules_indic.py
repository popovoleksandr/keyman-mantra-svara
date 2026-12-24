"""The Hindi and Bengali keyboards must give the same text, letter for letter, for the same keys,
and their svara keys must follow the Latin keyboard.

Checks every fifth combination; --all checks every one.
"""
import itertools
import random
import re
import sys
import unicodedata as U
from engine import load
LA, HI, BN = load('mantra_svara'), load('mantra_svara_hi'), load('mantra_svara_bn')

# --- Hindi and Bengali: the same keys, the same letters
DEV = 'अआइईउऊऋॠऌॡएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहािीुूृॄॢॣेैोौंःँ़्ऽ०१२३४५६७८९'
BEN = 'অআইঈউঊঋৠঌৡএঐওঔকখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলবশষসহািীুূৃৄৢৣেৈোৌংঃঁ়্ঽ০১২৩৪৫৬৭৮৯'
assert len(DEV) == len(BEN)
M = dict(zip(DEV, BEN))
# what Bengali has no letter or sign for
M.update({'ऎ': 'এ', 'ऒ': 'ও', 'ॆ': 'ে', 'ॊ': 'ো', 'ळ': 'ল' + chr(0x9bc), chr(0x1cda): chr(0x951) * 2, 'ॐ': 'ওঁ'})
M.update({chr(0xa8e0 + i): c for i, c in enumerate('⁰¹²³⁴⁵⁶⁷⁸⁹')})
def bengali(s):
    s = ''.join(M.get(c, c) for c in s)
    return re.sub('ত্(?![তথনমযরব])', 'ৎ', s)   # t without a vowel, outside its conjuncts

LET = 'aiueokgcjtdnpbmyrlvsh'
SIG = './\\!`~_+*13 -|\'^'
seqs = set()
for n in (1, 2): seqs |= {''.join(x) for x in itertools.product(LET + 'fzqxw' + SIG + '2"<>,', repeat=n)}
for a in ['', '.', '`', '~', '_', '.+', '*', 't', 'k+']:
    for c in LET:
        for b in ['', c, c + c, '+' + c, 'h', 'a', 'aa', 'i', 'ai', 'au', '.r']:
            for s in ['', '/', '//', '///', '\\', '\\\\', '\\\\\\', '!', '!!', '/\\', '\\/', '/!', '!/', '\\\\/', '//!', '*4', '*20', '*+4', '*4+2', '/*1',
                      '{BKSP}', '/{BKSP}', '\\\\{BKSP}', '//{BKSP}', '{BKSP}{BKSP}', '~~', '~~/', '/.h', '//.m', '\\\\`m', '/u', '//i', '\\\\u', 't', 'tt', 'tv{BKSP}']:
                seqs.add(a + c + b + s)
R = random.Random(7)
for _ in range(12000): seqs.add(''.join(R.choice(LET * 3 + SIG * 2) for _ in range(R.randint(3, 12))))
seqs = sorted(seqs, key=lambda q: (len(q), q))
if '--all' not in sys.argv: seqs = seqs[::5]
bad = sk = 0; ex = []
for q in seqs:
    if re.search(r'[vw]\+?h', q): sk += 1; continue   # b and v are one letter in Bengali, so vh is bh there
    h, b = HI(q, fresh=True), BN(q, fresh=True)
    if bengali(h) != b:
        bad += 1
        if len(ex) < 25: ex.append((q, h, bengali(h), b))
print('hi and bn compared', len(seqs) - sk, 'different', bad, 'skipped', sk)
for e in ex: print('  ', *e)
failed = bad

# --- The svara keys: the same marks as on the Latin keyboard.
# Udātta and pracaya are one mark in these scripts, so ! after a single / and / after ! are left out,
# and so is ! after ai and au, which are long vowels here and two letters in transliteration.
SVARA = {chr(0x302): 'U', chr(0x30c): 'A', chr(0x30d): 'U', chr(0x331): 'A', chr(0x951): 'U', chr(0x952): 'A', chr(0x1cda): 'UU',
         '/': '/', '\\': '\\', '!': '!', '।': '|', '॥': '||'}
marks = lambda s: ''.join(SVARA.get(c, '') for c in U.normalize('NFD', s))
bases = ['a', 'i', 'ka', 'ki', 'ku', 'k.r', 'kaa', 'kii', 'kuu', 'ke', 'ko', 'kai', 'kau', 'a`m', 'a.m', 'a.h', 'ka~~', 'g~m', 'm', 'n', 't', 'k', '.s', '1', '3', '2', ' ', '']
keys = [''.join(x) for n in (1, 2, 3, 4) for x in itertools.product('/\\!', repeat=n)]
bad = n = 0; ex = []
for base in bases:
    for k in keys:
        if re.search(r'(?<!/)/!|!/', k) or ('!' in k and base in ('kai', 'kau')): continue
        want = marks(LA(base + k, fresh=True)); n += 1
        for name, typ in (('hi', HI), ('bn', BN)):
            got = marks(typ(base + k, fresh=True))
            if got != want:
                bad += 1
                if len(ex) < 25: ex.append((name, base + k, want, got))
print('svara keys compared', n, 'different', bad)
for e in ex: print('  ', *e)
sys.exit(failed + bad > 0)