#!/usr/bin/env python3
import sys
import os
import subprocess
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(__file__))
ENTRY = os.path.join(ROOT, 'entry.png')

PNG_SIG = b"\x89PNG\r\n\x1a\n"

def check_png(path):
    with open(path,'rb') as f:
        sig = f.read(8)
        if sig!=PNG_SIG:
            print('ERROR bad signature')
            return False
        # IHDR
        length = int.from_bytes(f.read(4),'big')
        chunk = f.read(4)
        if chunk!=b'IHDR':
            print('ERROR no IHDR')
            return False
        ihdr = f.read(13)
        width = int.from_bytes(ihdr[0:4],'big')
        height = int.from_bytes(ihdr[4:8],'big')
        if width!=1024 or height!=1024:
            print('ERROR bad dims', width, height)
            return False
    size = os.path.getsize(path)
    if size>1000000:
        print('ERROR too large', size)
        return False
    return True

if __name__=='__main__':
    ok = check_png(ENTRY)
    if not ok:
        sys.exit(1)
    # call main --verify
    res = subprocess.run(['python3','main.py','--verify'], cwd=ROOT)
    if res.returncode!=0:
        print('ERROR main verify failed')
        sys.exit(1)
    # compose twice sha256
    import hashlib
    def sha(path):
        with open(path,'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    s1 = sha(ENTRY)
    subprocess.run(['python3','tools/compose.py'], cwd=ROOT)
    s2 = sha(ENTRY)
    if s1!=s2:
        print('ERROR sha mismatch')
        sys.exit(1)
    print('OK')
    sys.exit(0)
