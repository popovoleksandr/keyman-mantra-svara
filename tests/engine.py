"""Types on a compiled keyboard through Keyman Core, the engine Keyman itself uses.

Needs libkeymancore: "apt install libkeymancore-dev" on Debian and Ubuntu, or set
KEYMAN_CORE to the path of a libkeymancore.so built from the Keyman sources.
"""
import ctypes as C
import ctypes.util
import os
import re

BUILD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build')
L = C.CDLL(os.environ.get('KEYMAN_CORE') or ctypes.util.find_library('keymancore') or 'libkeymancore.so')


class Act(C.Structure):
    _fields_ = [('dele', C.c_uint), ('out', C.POINTER(C.c_uint32)), ('opt', C.c_void_p), ('alert', C.c_int),
                ('emit', C.c_int), ('caps', C.c_int), ('delctx', C.c_void_p)]


L.km_core_state_get_actions.restype = C.POINTER(Act)


def load(keyboard):
    """Return typ(keys, caps, start, fresh) for build/<keyboard>.kmx"""
    path = os.path.join(BUILD, keyboard + '.kmx')
    kb = C.c_void_p()
    if hasattr(L, 'km_core_keyboard_load_from_blob'):
        blob = open(path, 'rb').read()
        status = L.km_core_keyboard_load_from_blob(C.c_char_p(keyboard.encode()), blob, C.c_size_t(len(blob)), C.byref(kb))
    else:
        status = L.km_core_keyboard_load(C.c_char_p(path.encode()), C.byref(kb))
    assert status == 0, (path, status)
    K={}
    for c in 'abcdefghijklmnopqrstuvwxyz': K[c]=(ord(c.upper()),0);K[c.upper()]=(ord(c.upper()),1)
    for a,b in zip("1234567890","!@#$%^&*()"): K[a]=(ord(a),0);K[b]=(ord(a),1)
    for k,(a,b) in {0xba:';:',0xbb:'=+',0xbc:',<',0xbd:'-_',0xbe:'.>',0xbf:'/?',0xc0:'`~',0xdb:'[{',0xdc:'\\|',0xdd:']}',0xde:'\'"'}.items(): K[a]=(k,0);K[b]=(k,1)
    K[' ']=(32,0)
    PHYS=dict(K)
    NP={'/':0x6f,'*':0x6a,'-':0x6d,'+':0x6b,'.':0x6e,**{str(d):0x60+d for d in range(10)}}
    if keyboard[-3:] in ('_ru','_uk'):
        q="qwertyuiop[]asdfghjkl;'zxcvbnm,."; Q='QWERTYUIOP{}ASDFGHJKL:"ZXCVBNM<>'; r={'_ru':'йцукенгшщзхъфывапролджэячсмитьбю','_uk':'йцукенгшщзхїфівапролджєячсмитьбю'}[keyboard[-3:]]
        K={' ':(32,0)}
        for a,b,c in zip(q,Q,r): K[c]=PHYS[a]; K[c.upper()]=PHYS[b]
        for a,b in zip("`1234567890-=\\/","`1234567890-=\\."): K[b]=PHYS[a]
        for a,b in zip("~!@#$%^&*()_+|?",'~!"№;%:?*()_+/,'): K[b]=PHYS[a]
    def typ(keys,caps=False,start='',fresh=False):
        """keys: {NP/} and {NP4} are the keys / and 4 of the numeric keypad
        fresh: re-sync the context from the document before each key, as apps with surrounding text do"""
        st=C.c_void_p(); env=(C.c_uint8*64)()
        assert L.km_core_state_create(kb,env,C.byref(st))==0
        doc=start
        def sync():
            u=doc[-60:].encode('utf-16le')+b'\0\0'; L.km_core_state_context_set_if_needed(st,u)
        sync()
        for t in re.findall(r'\{(?:BKSP|RA\+.|NP.)\}|.',keys):
            if t=='{BKSP}': vk,m=8,0
            elif t.startswith('{NP'): vk,m=NP[t[3]],0; t=t[3]
            elif t.startswith('{RA+') : vk,s=PHYS[t[4]]; m=8|(16 if s else 0)
            else: vk,s=K[t]; m=16 if s else 0
            if caps: m|=0x100
            if fresh: sync()
            for down in(1,0):
                assert L.km_core_process_event(st,C.c_uint16(vk),C.c_uint16(m),C.c_uint8(down),C.c_uint16(0))==0
                a=L.km_core_state_get_actions(st).contents
                if not down: continue
                if a.dele: doc=doc[:-a.dele]
                i=0
                while a.out[i]: doc+=chr(a.out[i]); i+=1
                if a.emit:
                    if vk==8: doc=doc[:-1]
                    elif t==' ': doc+=' '
                    else: doc+='<?%s>'%t
                    sync()
        L.km_core_state_dispose(st)
        return doc
    return typ
