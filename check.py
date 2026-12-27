from pathlib import Path
import re, sys

def check(root):
    sites = list(root.iterdir())
    if not sites:
        sys.exit('Add at least one site')
    for site in sites:
        if site.name in ("www","ipv4") or not re.fullmatch('[a-z]+(-[a-z]+)*', site.name) or len(site.name)>47 or not (site/'index.html').is_file():
            sys.exit('Use public/site-name/index.html with up to 47 lowercase letters and single hyphens. No digits.')
    paths = list(root.rglob('*'))
    if len(paths)>5000 or sum(p.stat().st_size for p in paths)>100*1024**2:
        sys.exit('Published tree exceeds 5,000 entries or 100 MiB')
    for p in paths:
        if p.is_symlink() or not re.fullmatch('[A-Za-z0-9_@-][A-Za-z0-9_@.-]*',p.name):
            sys.exit('Remove symlinks, hidden files and unusual filenames')
        if p.is_file() and p.suffix.lower()[1:] not in 'html css js mjs json svg webp avif png gif jpg jpeg ico woff woff2 ttf mp4 webm pdf txt xml webmanifest'.split():
            sys.exit('Unsupported static file type')
if __name__=='__main__':
    check(Path('public'))
