#!/usr/bin/env python3
import argparse
import os
import sys
import shutil

PNG_SIG = b"\x89PNG\r\n\x1a\n"

def check_png(path):
    try:
        with open(path, 'rb') as f:
            sig = f.read(8)
            if sig != PNG_SIG:
                return False, 'bad signature'
            # read IHDR chunk
            length = int.from_bytes(f.read(4), 'big')
            chunk = f.read(4)
            if chunk != b'IHDR':
                return False, 'no IHDR'
            ihdr = f.read(13)
            width = int.from_bytes(ihdr[0:4], 'big')
            height = int.from_bytes(ihdr[4:8], 'big')
            if width != 1024 or height != 1024:
                return False, f'bad dims {width}x{height}'
            # size
        size = os.path.getsize(path)
        if size > 1024*1024:
            return False, f'too large {size} bytes'
        return True, f'ok {width}x{height} {size} bytes'
    except Exception as e:
        return False, str(e)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--verify', action='store_true')
    args = p.parse_args()

    repo_root = os.path.dirname(__file__)
    src = os.path.join(repo_root, 'entry.png')
    ok, msg = check_png(src)
    if not ok:
        print('ERROR', msg)
        sys.exit(1)
    if args.verify:
        print('OK', msg)
        sys.exit(0)
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(outdir, mode=0o755, exist_ok=True)
    dst = os.path.join(outdir, 'entry.png')
    shutil.copy2(src, dst)
    os.chmod(dst, 0o644)
    print('COPIED', dst, msg)
    sys.exit(0)

if __name__=='__main__':
    main()
