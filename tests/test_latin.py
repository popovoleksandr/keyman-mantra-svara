import sys
from engine import load
typ = load('mantra_svara')
u,uu,a,aa,p='\u0302','\u0302\u0302','\u030c','\u030c\u030c','\u030d'
T=[ # keys, expected
('to*(yaa*)2i','to˹yā˺2i'),('o*1*(y','o¹˹y'),('*(a*)','˹a˺'),('a *(b','a ˹b'),('a*+(','a*('),('a*+)','a*)'),('a*({BKSP}','a'),('a(b)','a(b)'),('5*(2+3)','5*(2+3)'),("a'*(","a'*("),('a{NP*}(','a˹'),
('o*4','o⁴'),('aa*20','ā²⁰'),('ii*1','ī¹'),('.r*3','ṛ³'),('a/*2','â²'),('a*+4','a*4'),('a*4+2','a⁴2'),('a*4{BKSP}','a'),('2*3','2*3'),('*4','*4'),('a *1','a *1'),('o*0123456789','o⁰¹²³⁴⁵⁶⁷⁸⁹'),
('g~m','gm\u0310'),('g~m/','gm\u0310'+u),('~M','M\u0310'),('``sya',"'sya"),('```s',"'ś"),('a \\','a ।'),('a \\\\','a ॥'),('a \\\\\\','a \\'),('t\\','t।'),('a{RA+\\}','a।'),('a{RA+\\}{RA+\\}','a॥'),('aaa iii uuu','aa ii uu'),('AAA Iii','AA Ii'),
('a/','â'),('a//','â'+u),('a///','a/'),('a////','a//'),('a\\','ǎ'),('a\\\\','ǎ'+a),('a\\\\\\','a\\'),
('a!','a'+p),('a!!','a!'),('e!','e!'),('aa!','ā!'),('.r!','ṛ'+p),('.r!!','ṛ!'),
('aa/','ā'+u),('aa//','ā'+uu),('aa///','ā/'),('aa\\','ā'+a),('aa\\\\','ā'+aa),('aa\\\\\\','ā\\'),
# replacing one svara by another, every pair
('a/\\','ǎ'),('a//\\','ǎ'),('a!\\','ǎ'),('a\\/','â'),('a\\\\/','â'),('a!/','â'),('a/!','a'+p),('a//!','a'+p),('a\\!','a'+p),('a\\\\!','a'+p),
('o/\\','ǒ'),('o\\\\/','ô'),('aa/\\','ā'+a),('aa//\\','ā'+a),('aa\\/','ā'+u),('aa\\\\/','ā'+u),
('.r/!','ṛ'+p),('.r//!','ṛ'+p),('.r\\!','ṛ'+p),('.r\\\\!','ṛ'+p),('.r!/','ṛ'+u),('.r!\\','ṛ'+a),
# backspace removes the svara, then the letter
('a/{BKSP}','a'),('a//{BKSP}','a'),('a\\{BKSP}','a'),('a\\\\{BKSP}','a'),('a!{BKSP}','a'),('a/{BKSP}{BKSP}',''),
('aa//{BKSP}','ā'),('aa\\\\{BKSP}','ā'),('aa/{BKSP}','ā'),('aa\\{BKSP}','ā'),('.r!{BKSP}','ṛ'),('1\\{BKSP}','1'),('xy{BKSP}','x'),('3\\{BKSP}','3'),
# consonants, kampa
('m//','m'+uu),('`m//','ṁ'+uu),('.h\\','ḥ'+a),('n//','n'+uu),('gm^^','gm\u0310'),('gm^^/','gm\u0310'+u),('g(m^^\\\\)','g(m\u0310'+aa+')'),('n(e/)','n(ê)'),
('1\\','1\u0331\u030d'),('3\\','3\u0331\u030d'),('1\\\\','1\\'),('prasa\\ve\\1\\','prasǎvě1\u0331\u030d'),
('km/h','km'+u+'h'),('km///h','km/h'),('and/or','and/or'),('http://x','http://x'),
# capitals
('A/','Â'),('AA\\','Ā'+a),('O//','Ô'+u),('E\\','Ě'),('.R/','Ṛ'+u),('I!','I'+p),('U\\\\','Ǔ'+a),
# mantra signs
('OM','ॐ'),('OMM','OM'),('SOMA','SOMA'),('x OM ','x ॐ '),('O`m','Oṁ'),('`OM','`ॐ'),('ROOM','ROOM'),('AA OM','Ā ॐ'),('BHAAOM','BHĀOM'),
('|','।'),('||','॥'),('|||','|'),('a |','a ।'),
# Heidelberg Transliteration [US]
('aaiiuu','āīū'),('AaIiUu','ĀĪŪ'),('AAIIUU','ĀĪŪ'),('a+a','aa'),('i+i','ii'),('u+u','uu'),
('.r.rr.l.ll','ṛṝḷḹ'),('.R.Rr.RR.L.Ll.LL','ṚṜṜḶḸḸ'),('.m.h.t.d.n.s.e.o','ṃḥṭḍṇṣĕŏ'),('.M.H.T.D.N.S.E.O','ṂḤṬḌṆṢĔŎ'),
('`m`n`s~n','ṁṅśñ'),('`M`N`S~N','ṀṄŚÑ'),('_l_r_d_g_j_k_kh','ḻṟṟġzk\u0332k\u0332h\u0332'),('_L_R_D_G_J_K_Kh','ḺṞṞĠZK\u0332K\u0332h\u0332'),
('n+gN+gN+G','ŋŊŊ'),('*a','ª'),('a~~','a\u0303'),('a~~/','a\u0303'+u),('i.+e.','i.e.'),
("''",'‘'),("'''",'’'),("''''",'‚'),('""','“'),('"""','”'),('""""','„'),("'sya","'sya"),
('--','–'),('---','—'),('<<','‹'),('<<<','«'),('>>','›'),('>>>','»'),
('e{RA+`}','e\u0300'),('e{RA+~}','e\u0303'),('s{RA+/}','s\u0301'),('o{RA+/}{RA+/}','o\u030b'),('a{RA+^}','a'+u),('s{RA+6}','s'+u),('s{RA+v}','s'+a),
('a{RA+-}','a\u0304'),('a{RA+-}{RA+-}','a\u0331'),('a{RA+u}{RA+u}','a\u032e'),('a{RA+u}','a\u0306'),('n{RA+n}','n\u0307'),('n{RA+m}','n\u0307'),('a{RA+;}','a\u0308'),('s{RA+;}{RA+;}','s\u0324'),
('r{RA+o}{RA+o}{RA+-}','r\u0325\u0304'),('a{RA+o}','a\u030a'),('a{RA+C}','a\u0310'),('n{RA+.}','n\u0323'),('c{RA+,}','c\u0327'),('a{RA+(}','a\u0328'),('{RA+9}{RA+0}','ʿʾ'),('a{RA+1}','a'+p),
# the numeric keypad types the same characters
('a{NP/}','â'),('a{NP/}{NP/}','â'+u),('a{NP/}{NP/}{NP/}','a/'),('aa/{NP/}','ā'+uu),('a\\{NP/}','â'),('A{NP/}','Â'),('o{NP*}{NP4}','o⁴'),('aa{NP*}{NP2}{NP0}','ā²⁰'),('o*{NP4}','o⁴'),('o{NP*}4','o⁴'),
('{NP1}\\','1\u0331\u030d'),('{NP3}\\','3\u0331\u030d'),('a{NP+}a','aa'),('n{NP+}g','ŋ'),('a{NP*}{NP+}{NP4}','a*4'),('{NP-}{NP-}','–'),('{NP0}{NP1}{NP2}{NP3}{NP4}{NP5}{NP6}{NP7}{NP8}{NP9}','0123456789'),('2{NP*}3','2*3'),('and{NP/}or','and/or'),
# plain US keys
("abcdefghijklmnopqrstuvwxyz","abcdefghijklmnopqrstuvwxyz"),("ABCDEFGHIJKLNMOPQRSTUVWXYZ","ABCDEFGHIJKLNMOPQRSTUVWXYZ"),("1234567890-=[]; ',.","1234567890-=[]; ',."),("@#$%&*()_+{}:\"<>?~`^","@#$%&*()_+{}:\"<>?~`^"),
]
bad=0
for k,e in T:
    for fresh in(False,True):
        g=typ(k,fresh=fresh)
        if g!=e: bad+=1; print('FAIL',k,'fresh' if fresh else '','| want',ascii(e),e,'| got',ascii(g),g)
for k,e in [('puru.sa suukta','PURUṢA SŪKTA'),('PURU','puru'),('`saanti','ŚĀNTI'),('om','ॐ'),('a{RA+v}','A'+a),('a/','Â')]:
    g=typ(k,caps=True)
    if g!=e: bad+=1; print('FAIL caps',k,e,g)
g=typ('/',start='deva'); bad+=g!='devâ'; print('existing text:',g)
print(len(T)*2+7,'checks,',bad,'failed')
sys.exit(bad > 0)
