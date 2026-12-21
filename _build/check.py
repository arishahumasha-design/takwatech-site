import re, glob, os, sys, urllib.request
from html.parser import HTMLParser
root = sys.argv[1]
files = [f for f in glob.glob(root + '/**/*.html', recursive=True) if '.git' not in f]
refs, external, bad = set(), set(), []
VOID = {'meta','link','img','br','input','source','hr','area','base','col','embed','wbr','path','rect','circle'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]; s.err=[]
    def handle_starttag(s, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v: s.refs.append(v)
        if tag not in VOID: s.stack.append(tag)
    def handle_startendtag(s, tag, attrs):
        for k, v in attrs:
            if k in ('href','src') and v: s.refs.append(v)
    def handle_endtag(s, tag):
        if tag in VOID: return
        if s.stack and s.stack[-1]==tag: s.stack.pop()
        else: s.err.append(f'unexpected </{tag}> (open: {s.stack[-3:]})')
for f in files:
    p = P(); p.refs=[]; p.feed(open(f, encoding='utf-8').read())
    if p.err or p.stack: bad.append((f, p.err[:3], p.stack))
    for r in p.refs:
        if r.startswith(('mailto:', '#')): continue
        if r.startswith('http'): external.add(r); continue
        refs.add(r.split('#')[0])
print('markup problems:', bad or 'none')
print('external links (anchors only, not loaded):', sorted(external))
fails = []
for r in sorted(refs):
    try:
        c = urllib.request.urlopen('http://127.0.0.1:8790' + r).status
    except Exception as e:
        c = str(e)
    if c != 200: fails.append((r, c))
print(len(refs), 'local refs checked; failures:', fails or 'none')
for pth in ['/', '/apps/dokan-hisab/', '/apps/bornomala/', '/about/', '/bornomala/privacy/', '/404.html', '/robots.txt', '/sitemap.xml', '/CNAME', '/favicon.svg']:
    print(pth, urllib.request.urlopen('http://127.0.0.1:8790' + pth).status)
# CSS url() refs
css = open(root + '/assets/site.css', encoding='utf-8').read()
print('css url():', re.findall(r'url\(([^)]*)\)', css), '@import:', '@import' in css)
