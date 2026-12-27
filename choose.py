"""Create a named demo from a built-in real estate example."""
import argparse
import re
import shutil
import urllib.error
import urllib.request
from pathlib import Path

def available(name):
    if not re.fullmatch('[a-z]+(-[a-z]+)*',name) or len(name)>47 or name in ('www','ipv4'):
        raise ValueError('Use up to 47 lowercase letters and single hyphens. No digits.')
    if (Path('public')/name).exists():
        raise ValueError('This project already has that name.')
    try:
        url=f'https://{name}.t.vrcp.net/platinum-owner.txt'
        with urllib.request.urlopen(url, timeout=15):
            raise ValueError('That name is already taken. Choose another.')
    except urllib.error.HTTPError as e:
        if e.code!=404:
            raise SystemExit(f'Name check failed (HTTP {e.code}). Try again later.') from e
    except OSError as e:
        raise SystemExit(f'Name check failed ({type(e).__name__}). Try again later.') from e

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('name',nargs='?')
    parser.add_argument('--template',default='listing',choices=['listing','open-house'])
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    while True:
        name=(args.name or input('Choose a name before .t.vrcp.net: ')).strip().lower()
        try:
            available(name)
            break
        except ValueError as exc:
            if args.name is not None:
                raise SystemExit(str(exc))
            print(exc)
    if not args.check:
        shutil.copytree(Path('templates')/args.template,Path('public')/name)
    print(f'https://{name}.t.vrcp.net/ is available now. The first successful import reserves it.')
