"""The Bengali keyboard: Bengali script with svaras, typed with the keys of the Latin keyboard."""
import sys
from engine import load
typ = load('mantra_svara_bn')
u,a,p=chr(0x302),chr(0x30c),chr(0x30d); uu,aa,kp=u+u,a+a,chr(0x331)+p; n=chr(0x9bc)
T=[ # keys, expected
# a consonant comes with a hasanta; the vowel takes it away or becomes a vowel sign
('k','ক্'),('ka','ক'),('kaa','কা'),('kaaa','কঅ'),('ki','কি'),('kii','কী'),('kiii','কিই'),('ku','কু'),('kuu','কূ'),('kuuu','কুউ'),
('ke','কে'),('ko','কো'),('kai','কৈ'),('kau','কৌ'),('kaii','কঈ'),('kauu','কঊ'),
('k.r','কৃ'),('k.rr','কৄ'),('k.l','কৢ'),('k.ll','কৣ'),('k.e','কে'),('k.o','কো'),
('a','অ'),('aa','আ'),('aaa','অঅ'),('i','ই'),('ii','ঈ'),('iii','ইই'),('u','উ'),('uu','ঊ'),('uuu','উউ'),('e','এ'),('o','ও'),
('ai','ঐ'),('au','ঔ'),('aii','অঈ'),('auu','অঊ'),('.r','ঋ'),('.rr','ৠ'),('.l','ঌ'),('.ll','ৡ'),('.e','এ'),('.o','ও'),
('a+a','অঅ'),('a+i','অই'),('a+u','অউ'),('ka+i','কই'),('ka+u','কউ'),('ki+i','কিই'),('ku+u','কুউ'),
# the consonants; b and v are both ব
('kakhagagha¬na','কখগঘঙ'),('cachajajha~na','চছজঝঞ'),('.ta.tha.da.dha.na','টঠডঢণ'),('tathadadhana','তথদধন'),('paphababhama','পফবভম'),
('yaralava','যরলব'),('¬sa.sasaha','শষসহ'),('_la','ল'+n),('_ra','ড'+n),('_da','ড'+n),('_rha','ঢ'+n),('_ga','গ'+n),('_ja','জ'+n),
('_ka','ক'+n),('_kha','খ'+n),('fa','ফ'+n),('za','জ'+n),('qa','ক'+n),('xa','ক্ষ'),('wa','ব'),('¬ya','য'+n),
('k.sa','ক্ষ'),('j~na','জ্ঞ'),('¬srii','শ্রী'),('k.r.s.na','কৃষ্ণ'),('dharma','ধর্ম'),('buddhi','বুদ্ধি'),('sa¬nga','সঙ্গ'),('k+ha','ক্হ'),
# t without a vowel is ৎ, and ত in its conjuncts
('t','ৎ'),('ta','ত'),('taa','তা'),('ti','তি'),('tu','তু'),('te','তে'),('to','তো'),('tai','তৈ'),('t.r','তৃ'),('tha','থ'),('t+ha','ৎহ'),
('tat','তৎ'),('sat','সৎ'),('tat sat','তৎ সৎ'),('utsava','উৎসব'),('tatkaala','তৎকাল'),('aatmaa','আত্মা'),('ratna','রত্ন'),('satya','সত্য'),
('tri','ত্রি'),('tva','ত্ব'),('tattva','তত্ত্ব'),('utthaana','উত্থান'),('patra','পত্র'),('asti','অস্তি'),('t¬ya','ত্য'+n),
('t{BKSP}',''),('tt{BKSP}','ৎ'),('tr{BKSP}','ৎ'),('tth{BKSP}','ৎ'),('ta{BKSP}',''),('a.+t','অ.ৎ'),('a.+ta','অ.ত'),('t/','ৎ/'),('t\\','ৎ।'),('t*4','ৎ⁴'),
# anusvāra, visarga, candrabindu
('a¬m','অং'),('a.m','অং'),('a.h','অঃ'),('a~~','অঁ'),('a^^','অঁ'),('g~m','গ্ঁ'),('ha¬msa','হংস'),('du.hkha','দুঃখ'),('baa¬mlaa','বাংলা'),
# svaras
('ka/','ক'+u),('ka//','ক'+uu),('ka///','ক/'),('ka////','ক//'),('ka\\','ক'+a),('ka\\\\','ক'+aa),('ka\\\\\\','ক\\'),
('ka!','ক'+p),('ka!!','ক!'),('kaa!','কা!'),('ke!','কে!'),('ki!','কি'+p),('k.r!','কৃ'+p),('k.r!!','কৃ!'),('a!','অ'+p),
('kaa/','কা'+u),('kaa//','কা'+uu),('kaa///','কা/'),('kaa\\\\','কা'+aa),('.r\\','ঋ'+a),('ai//','ঐ'+uu),
('ka/\\','ক'+a),('ka//\\','ক'+a),('ka!\\','ক'+a),('ka\\/','ক'+u),('ka\\\\/','ক'+u),('ka\\!','ক'+p),('ka\\\\!','ক'+p),('ka//!','ক'+p),
('ka/!','ক'+p),('ka!/','ক'+u),
('na/.h','নঃ'+u),('na.h/','নঃ'+u),('ta/¬m','তং'+u),('ta¬m/','তং'+u),('ta\\\\.m','তং'+aa),('ta//.h','তঃ'+uu),('ta//¬m','তং'+uu),('a/~~','অঁ'+u),('a//^^','অঁ'+uu),
('na/u','নৌ'+u),('nau/','নৌ'+u),('ka\\i','কৈ'+a),('a/i','ঐ'+u),('ka\\\\u','কৌ'+aa),('ka//i','কৈ'+uu),('a//u','ঔ'+uu),
('m/','ম্'+u),('m//','ম্'+uu),('n\\','ন্'+a),('km/h','ক্ম্'+u+'হ্'),
('1\\','১'+kp),('3\\','৩'+kp),('1\\\\','১\\'),('2\\','২।'),('1\\/','১'+kp+'/'),('ve1\\','বে১'+kp),
# dandas, om, avagraha
('a \\','অ ।'),('a \\\\','অ ॥'),('a \\\\\\','অ \\'),('|','।'),('||','॥'),('|||','|'),('a{RA+\\}','অ।'),('a{RA+\\}{RA+\\}','অ॥'),
('OM','ওঁ'),('OMM','ওম্'),('om','ওম্'),('x OM ','ক্ষ্ ওঁ '),('SOMA','সোম'),('naOM','নওম্'),
("'sya",'ঽস্য'),('¬¬sya','ঽস্য'),("so'ham",'সোঽহম্'),
# digits and gāna: raised digits, as on the Latin keyboard
('1234567890','১২৩৪৫৬৭৮৯০'),('{RA+1}{RA+2}{RA+0}','120'),('{NP1}{NP2}{NP0}','১২০'),
('to*4','তো⁴'),('taa*20','তা²⁰'),('to*+4','তো*৪'),('to*4+2','তো⁴২'),('2*3','২*৩'),('*4','*৪'),
('to*(yaa*)2i','তো˹যা˺২ই'),('a *(b','অ ˹ব্'),('a*+(','অ*('),('5*(2+3)','৫*(২+৩)'),
# backspace
('ka/{BKSP}','ক'),('ka//{BKSP}','ক'),('ka\\\\{BKSP}','ক'),('na/.h{BKSP}','নঃ'),('k{BKSP}',''),('kaa{BKSP}','ক'),('_ra{BKSP}',''),('1\\{BKSP}','১'),
('i.+e.','ই.এ.'),("''",'‘'),('""','“'),('--','–'),('<<<','«'),
('ka{NP/}','ক'+u),('to{NP*}{NP4}','তো⁴'),('KA','ক'),('RAAMA','রাম'),
# mantras and words; y inside a word is typed ¬y where it is written য়
('OM sva\\sti na\\ indro// v.r\\ddha¬sra!vaa.h | sva\\sti na/.h puu\\.saa vi\\¬svave//daa.h |',
 'ওঁ স্ব'+a+'স্তি ন'+a+' ইন্দ্রো'+uu+' বৃ'+a+'দ্ধশ্র'+p+'বাঃ । স্ব'+a+'স্তি নঃ'+u+' পূ'+a+'ষা বি'+a+'শ্ববে'+uu+'দাঃ ।'),
('tat sa\\vi\\turvare//.nya¬m bhargo// de\\vasya\\ dhiimahi | dhi¬yo\\ yo na/.h praco\\da¬yaa//t ||',
 'তৎ স'+a+'বি'+a+'তুর্বরে'+uu+'ণ্যং ভর্গো'+uu+' দে'+a+'বস্য'+a+' ধীমহি । ধিয'+n+'ো'+a+' যো নঃ'+u+' প্রচো'+a+'দয'+n+'া'+uu+'ৎ ॥'),
('sa\\hasra/¬siir.saa\\ puru/.sa.h','স'+a+'হস্র'+u+'শীর্ষা'+a+' পুরু'+u+'ষঃ'),
('namo bhagavate vaasudevaa¬ya','নমো ভগবতে বাসুদেবায'+n),('ja¬ya','জয'+n),('hare k.r.s.na!!','হরে কৃষ্ণ!'),('¬srii.h','শ্রীঃ'),('j~naana¬m','জ্ঞানং'),
]
bad=0
for k,e in T:
    k=k.replace('¬','`')
    for fresh in(False,True):
        g=typ(k,fresh=fresh)
        if g!=e: bad+=1; print('FAIL',k,'fresh' if fresh else '','| want',ascii(e),e,'| got',ascii(g),g)
for k,e in [('raama','রাম'),('om','ওঁ'),('ka/','ক'+u),('1\\','১'+kp)]:
    g=typ(k,caps=True)
    if g!=e: bad+=1; print('FAIL caps',k,e,g)
g=typ('/',start='দেব'); bad+=g!='দেব'+u; print('existing text:',g)
print('BN:',len(T)*2+5,'checks,',bad,'failed')
sys.exit(bad > 0)
