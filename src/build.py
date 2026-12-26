"""Builds the LewisCloud site from src/.
site/    real pages, ready to upload to any static host
preview/ one file holding every page, for the private preview link"""
import pathlib, re, shutil
from pictures import pic
S = pathlib.Path(__file__).parent
W = S.parent
PAGES = {  # file name: (menu label, browser title, description)
 'home': (None, 'LewisCloud | Cloud security for small businesses', 'New to the cloud, or already on AWS? LewisCloud explains what moving involves and checks AWS accounts for risky settings.'),
 'new-to-the-cloud': ('New to the cloud', 'New to the cloud | LewisCloud', 'What the cloud is, when moving helps, when it does not, and what a safe move looks like.'),
 'aws-security-check': ('AWS Security Check', 'AWS Security Check | LewisCloud', 'A read-only check of your AWS account that tells you what to fix now, what needs a decision and what to leave alone.'),
 'services': ('Services', 'Services | LewisCloud', 'What LewisCloud offers today and what is planned.'),
 'security': ('Security', 'Security | LewisCloud', 'What we can and cannot see in your AWS account, how we protect it and what we do if something goes wrong.'),
 'questions': ('Questions', 'Questions | LewisCloud', 'Straight answers about our experience, access to your account and your data.'),
 'privacy': ('Privacy', 'Privacy | LewisCloud', 'What information LewisCloud collects, why, how long we keep it and your rights.'),
 'contact': ('Contact us', 'Contact | LewisCloud', 'Ask LewisCloud for a free first call or a pilot AWS Security Check.'),
}
SEARCH = 'Website for LewisCloud, a new cloud security company. A short dark homepage with a cloud drawing offers two paths, and a menu leads to pages on moving to the cloud, the AWS security check, services, security, privacy, questions and contact.'
css = (S/'style.css').read_text()
js = (S/'script.js').read_text()
# [[pic:name|description]] in a page becomes a drawing from pictures.py
body = {k: re.sub(r'\[\[pic:(\w+)\|([^\]]+)\]\]', lambda m: pic(m[1], m[2]), (S/f'{k}.html').read_text()) for k in PAGES}

def links(html, preview):
    return re.sub(r'\{([a-z-]+)\}', lambda m: ('#'+m[1]) if preview else ('index.html' if m[1]=='home' else m[1]+'.html'), html)

def shell(main, title, desc, current=None, extra=''):
    nav = ''.join(f'<a href="{{{k}}}"{" class=btn" if k=="contact" else " class=m" if k=="privacy" else ""}{" aria-current=page" if k==current else ""}>{v[0]}</a>' for k, v in PAGES.items() if v[0])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
{extra}<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101114">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
  <a href="{{home}}" aria-label="LewisCloud home"><img src="logo.svg" alt="LewisCloud" width="183" height="26"></a>
  <button id="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav id="nav" aria-label="Main">{nav}</nav>
</header>
<main id="main" tabindex="-1">
{main}</main>
<footer class="band">
  <img src="logo.svg" alt="LewisCloud" width="169" height="24">
  <div><p>LEWISCLOUD INNOVATIONS LIMITED, Nigeria</p>
  <p class="flinks"><a href="{{privacy}}">Privacy</a><a href="{{security}}">Security</a><a href="{{contact}}">Contact</a></p></div>
</footer>
<script src="script.js"></script>
</body>
</html>
'''
for d in ('site', 'preview'):
    (W/d).mkdir(exist_ok=True)
    (W/d/'style.css').write_text(css); (W/d/'script.js').write_text(js)
    if d == 'preview':
        for f in ('figtree.woff2','logo.svg','favicon.svg','apple-touch-icon.png'): shutil.copyfile(W/'site'/f, W/d/f)
for k, (_, t, d) in PAGES.items():
    (W/'site'/('index.html' if k=='home' else k+'.html')).write_text(links(shell(body[k], t, d, k), False))
(W/'site'/'.well-known').mkdir(exist_ok=True)
(W/'site'/'.well-known'/'security.txt').write_text('Contact: mailto:ayodelelewis@outlook.com\nExpires: 2027-06-30T00:00:00Z\nPreferred-Languages: en\n')
for f in ('_headers', '_redirects', 'robots.txt'): shutil.copyfile(S/f, W/'site'/f)
lost = '<section class="band"><h1 class="t">We can’t find that page</h1><p class="lead">It may have moved when we rebuilt the site.</p><p class="acts"><a class="btn" href="{home}">Go to the homepage</a></p></section>\n'
(W/'site'/'404.html').write_text(re.sub(r'(href|src)="(?!https?:|mailto:|#)', r'\1="/', links(shell(lost, 'Page not found | LewisCloud', 'Page not found.'), False)))
main = ''.join(f'<div data-page="{k}" data-title="{v[1]}"{"" if k=="home" else " hidden"}>\n{body[k]}</div>\n' for k, v in PAGES.items())
(W/'preview'/'index.html').write_text(links(shell(main, 'LewisCloud', PAGES['home'][2], None, f'<meta name="claude:search" content="{SEARCH}">\n'), True))
