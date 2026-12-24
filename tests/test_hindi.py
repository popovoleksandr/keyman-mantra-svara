"""The Hindi keyboard: Devanagari with svaras, typed with the keys of the Latin keyboard."""
import sys
from engine import load
typ = load('mantra_svara_hi')
u,a,p=chr(0x302),chr(0x30c),chr(0x30d); uu,aa,kp=u+u,a+a,chr(0x331)+p; n=chr(0x93c); d=[chr(0xa8e0+i) for i in range(10)]
T=[ # keys, expected
# a consonant comes with a virama; the vowel takes it away or becomes a vowel sign
('k','क्'),('ka','क'),('kaa','का'),('kaaa','कअ'),('ki','कि'),('kii','की'),('kiii','किइ'),('ku','कु'),('kuu','कू'),('kuuu','कुउ'),
('ke','के'),('ko','को'),('kai','कै'),('kau','कौ'),('kaii','कई'),('kauu','कऊ'),('kaiii','कइइ'),
('k.r','कृ'),('k.rr','कॄ'),('k.l','कॢ'),('k.ll','कॣ'),('k.e','कॆ'),('k.o','कॊ'),
('a','अ'),('aa','आ'),('aaa','अअ'),('i','इ'),('ii','ई'),('iii','इइ'),('u','उ'),('uu','ऊ'),('uuu','उउ'),('e','ए'),('o','ओ'),
('ai','ऐ'),('au','औ'),('aii','अई'),('auu','अऊ'),('.r','ऋ'),('.rr','ॠ'),('.l','ऌ'),('.ll','ॡ'),('.e','ऎ'),('.o','ऒ'),
('a+a','अअ'),('a+i','अइ'),('a+u','अउ'),('ka+a','कअ'),('ka+i','कइ'),('ka+u','कउ'),('ki+i','किइ'),('ku+u','कुउ'),('i+i','इइ'),('u+u','उउ'),
('kaae','काए'),('kie','किए'),('aaie','आइए'),('ka.r','कऋ'),
# the consonants
('kakhagagha¬na','कखगघङ'),('cachajajha~na','चछजझञ'),('.ta.tha.da.dha.na','टठडढण'),('tathadadhana','तथदधन'),('paphababhama','पफबभम'),
('yaralava','यरलव'),('¬sa.sasaha','शषसह'),('_la','ळ'),('_ra','ड'+n),('_da','ड'+n),('_rha','ढ'+n),('_dha','ढ'+n),('_ga','ग'+n),('_ja','ज'+n),
('_ka','क'+n),('_kha','ख'+n),('fa','फ'+n),('za','ज'+n),('qa','क'+n),('xa','क्ष'),('wa','व'),('¬ya','य'+n),
('k.sa','क्ष'),('j~na','ज्ञ'),('¬srii','श्री'),('k.r.s.na','कृष्ण'),('dharma','धर्म'),('tat','तत्'),('k+ha','क्ह'),('buddhi','बुद्धि'),('sa¬nga','सङ्ग'),
('kar*anaa','करना'),('a*a','अ*अ'),
# anusvāra, visarga, candrabindu
('a¬m','अं'),('a.m','अं'),('a.h','अः'),('a~~','अँ'),('a^^','अँ'),('g~m','ग्ँ'),('ha¬msa','हंस'),('du.hkha','दुःख'),('maa~~','माँ'),('huu~~','हूँ'),
# svaras
('ka/','क'+u),('ka//','क'+uu),('ka///','क/'),('ka////','क//'),('ka\\','क'+a),('ka\\\\','क'+aa),('ka\\\\\\','क\\'),
('ka!','क'+p),('ka!!','क!'),('kaa!','का!'),('ke!','के!'),('ki!','कि'+p),('ku!!','कु!'),('k.r!','कृ'+p),('k.r!!','कृ!'),('a!','अ'+p),('aa!','आ!'),
('kaa/','का'+u),('kaa//','का'+uu),('kaa///','का/'),('kaa\\','का'+a),('kaa\\\\','का'+aa),('kaa\\\\\\','का\\'),('a/','अ'+u),('.r\\','ऋ'+a),('ai//','ऐ'+uu),
# replacing one svara by another
('ka/\\','क'+a),('ka//\\','क'+a),('ka!\\','क'+a),('ka\\/','क'+u),('ka\\\\/','क'+u),('ka\\!','क'+p),('ka\\\\!','क'+p),('ka//!','क'+p),
('ko/\\','को'+a),('ko\\\\/','को'+u),('kaa/\\','का'+a),('kaa\\\\/','का'+u),
# ! is the same mark as /, so it does not replace it
('ka/!','क'+p),('ka!/','क'+u),
# the svara stays after anusvāra, visarga and candrabindu
('na/.h','नः'+u),('na.h/','नः'+u),('ta/¬m','तं'+u),('ta¬m/','तं'+u),('ta/.m','तं'+u),('ta\\\\.m','तं'+aa),('ta//.h','तः'+uu),('a/~~','अँ'+u),('a\\^^','अँ'+a),
('na/.h\\','नः'+a),('ta\\~m','तँ'+a),
# ai and au with the svara on the a
('na/u','नौ'+u),('nau/','नौ'+u),('ka\\i','कै'+a),('a/i','ऐ'+u),('ka\\\\u','कौ'+aa),('ka//i','कै'+uu),('a\\\\u','औ'+aa),
# m and n carry a svara, other consonants do not
('m/','म्'+u),('m//','म्'+uu),('n\\','न्'+a),('n\\\\','न्'+aa),('t/','त्/'),('t\\','त्।'),('km/h','क्म्'+u+'ह्'),
# kampa
('1\\','१'+kp),('3\\','३'+kp),('1\\\\','१\\'),('2\\','२।'),('1\\/','१'+kp+'/'),('ve1\\','वे१'+kp),
# dandas, om, avagraha
('a \\','अ ।'),('a \\\\','अ ॥'),('a \\\\\\','अ \\'),('|','।'),('||','॥'),('|||','|'),('a |','अ ।'),('a{RA+\\}','अ।'),('a{RA+\\}{RA+\\}','अ॥'),
('OM','ॐ'),('OMM','ओम्'),('om','ओम्'),('x OM ','क्ष् ॐ '),('SOMA','सोम'),('naOM','नओम्'),('ta OM','त ॐ'),
("'sya",'ऽस्य'),('¬¬sya','ऽस्य'),("so'ham",'सोऽहम्'),
# digits and gāna
('1234567890','१२३४५६७८९०'),('{RA+1}{RA+2}{RA+0}','120'),('{NP1}{NP2}{NP0}','१२०'),
('to*4','तो'+d[4]),('taa*20','ता'+d[2]+d[0]),('to*+4','तो*४'),('to*4+2','तो'+d[4]+'२'),('2*3','२*३'),('*4','*४'),('a *1','अ *१'),('t*4','त्'+d[4]),
('to*(yaa*)2i','तो˹या˺२इ'),('a *(b','अ ˹ब्'),('*(a*)','˹अ˺'),('a*+(','अ*('),('a*+)','अ*)'),('5*(2+3)','५*(२+३)'),('to*4*(ya','तो'+d[4]+'˹य'),
# backspace takes the svara first, and a consonant goes with its virama and nukta
('ka/{BKSP}','क'),('ka//{BKSP}','क'),('ka\\{BKSP}','क'),('ka\\\\{BKSP}','क'),('ka!{BKSP}','क'),('na/.h{BKSP}','नः'),('na/.h{BKSP}{BKSP}','न'),
('k{BKSP}',''),('ka{BKSP}',''),('kaa{BKSP}','क'),('kt{BKSP}','क्'),('_r{BKSP}',''),('_ra{BKSP}',''),('1\\{BKSP}','१'),('3\\{BKSP}{BKSP}',''),
# a full stop before a letter, quotes and dashes
('i.+e.','इ.ए.'),('a.+r','अ.र्'),('a.+ta','अ.त'),("''",'‘'),("'''",'’'),("''''",'‚'),('""','“'),('"""','”'),('""""','„'),
('--','–'),('---','—'),('<<','‹'),('<<<','«'),('>>','›'),('>>>','»'),
# the numeric keypad and capitals
('ka{NP/}','क'+u),('ka{NP/}{NP/}','क'+uu),('to{NP*}{NP4}','तो'+d[4]),('{NP1}\\','१'+kp),('ka{NP+}i','कइ'),
('KA','क'),('Kaa','का'),('RAAMA','राम'),('.Sa','ष'),('¬Sa','श'),
(',;:?()[]{}@#$%&=',',;:?()[]{}@#$%&='),
# mantras and words
('OM sva\\sti na\\ indro// v.r\\ddha¬sra!vaa.h | sva\\sti na/.h puu\\.saa vi\\¬svave//daa.h |',
 'ॐ स्व'+a+'स्ति न'+a+' इन्द्रो'+uu+' वृ'+a+'द्धश्र'+p+'वाः । स्व'+a+'स्ति नः'+u+' पू'+a+'षा वि'+a+'श्ववे'+uu+'दाः ।'),
('tat sa\\vi\\turvare//.nya¬m bhargo// de\\vasya\\ dhiimahi | dhiyo\\ yo na/.h praco\\dayaa//t ||',
 'तत् स'+a+'वि'+a+'तुर्वरे'+uu+'ण्यं भर्गो'+uu+' दे'+a+'वस्य'+a+' धीमहि । धियो'+a+' यो नः'+u+' प्रचो'+a+'दया'+uu+'त् ॥'),
('sa\\hasra/¬siir.saa\\ puru/.sa.h','स'+a+'हस्र'+u+'शीर्षा'+a+' पुरु'+u+'षः'),('bhuumi/¬m vi\\¬svato/','भूमिं'+u+' वि'+a+'श्वतो'+u),
('braa\\\\hma\\.no// \'sya\\','ब्रा'+aa+'ह्म'+a+'णो'+uu+' ऽस्य'+a),
('namaste bhaarata','नमस्ते भारत'),('hindii','हिन्दी'),('la_rakaa','लड'+n+'का'),('pa_rhanaa','पढ'+n+'ना'),('kaii','कई'),('bhaaii','भाई'),('zaruur','ज'+n+'रूर्'),
('hare k.r.s.na!!','हरे कृष्ण!'),('¬srii.h','श्रीः'),('j~naana¬m','ज्ञानं'),
]
bad=0
for k,e in T:
    k=k.replace('¬','`')
    for fresh in(False,True):
        g=typ(k,fresh=fresh)
        if g!=e: bad+=1; print('FAIL',k,'fresh' if fresh else '','| want',ascii(e),e,'| got',ascii(g),g)
for k,e in [('raama','राम'),('om','ॐ'),('ka/','क'+u),('1\\','१'+kp)]:
    g=typ(k,caps=True)
    if g!=e: bad+=1; print('FAIL caps',k,e,g)
g=typ('/',start='देव'); bad+=g!='देव'+u; print('existing text:',g)
print('HI:',len(T)*2+5,'checks,',bad,'failed')
sys.exit(bad > 0)
