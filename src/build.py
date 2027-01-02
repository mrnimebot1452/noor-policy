#!/usr/bin/env python3
"""Builds the five pages out of layout.html, the page bodies, content.py and art.py,
in Bangla and, under en/, in English, and the list of them for search engines (sitemap.xml).
With a folder of the app (.../noor) as argument it also writes the list of texts
for the admin panel, lib/core/policy_texts.dart. Copy that file to noor-pc too."""
import html, pathlib, re, sys
from html.parser import HTMLParser
from art import A, A2
from content import TOP, PRIVACY, TERMS, FAQ, QUICK

here = pathlib.Path(__file__).parent
esc = lambda t: html.escape(t, quote=True)
read = lambda n: (here / n).read_text().rstrip('\n')


SITE = 'https://mrnimebot1452.github.io/noor-policy/'


class English(HTMLParser):
    """Where the words stand that have English beside them, and that English."""
    def __init__(self, t):
        super().__init__(convert_charrefs=False)
        self.start = [0]
        for l in t.split('\n'):
            self.start.append(self.start[-1] + len(l) + 1)
        self.now, self.found = None, []
        self.feed(t)

    def here(self):
        l, c = self.getpos()
        return self.start[l - 1] + c

    def handle_starttag(self, tag, attrs):
        assert not self.now, (tag, self.now)  # words only, nothing inside them
        en = dict(attrs).get('data-en')
        if en is not None:
            self.now = (self.here() + len(self.get_starttag_text()), en)

    def handle_endtag(self, tag):
        if self.now:
            self.found.append((self.now[0], self.here(), self.now[1]))
            self.now = None


def english(t, page):
    for a, b, en in reversed(English(t).found):
        t = t[:a] + html.escape(en, quote=False) + t[b:]
    for bn, en in (('৯০ দিন', '90 days'), ('১৩+', '13+'), ('১×', '1×')):  # drawn words, as in site.js
        t = t.replace(f'>{bn}</text>', f'>{en}</text>')
    t, n = re.subn(r'<button id="lang"[^>]*>English</button>', f'<button id="lang" type="button" lang="bn" data-to="{"../" * (1 + (page != "home"))}{at(page)}?lang=bn">বাংলা</button>', t)
    assert n == 1, page
    return t.replace('<html lang="bn">', '<html lang="en">')


def text(k, two, tag='span', more=''):
    return f'<{tag} data-k="{k}" data-en="{esc(two[1])}"{more}>{html.escape(two[0], quote=False)}</{tag}>'


def art(name, cls='art'):
    if cls == 'art':  # a picture on the wall with its own lamp
        return f'<span class="pic">{art(name, "art ")}<i class="shade"></i><i class="beam"></i><i class="rod"></i></span>'
    return f'<svg class="{cls.strip()}" viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{A.get(name) or A2[name]}</svg>'


def cards(part, items):
    return '\n'.join(f'''<details class="card lit" id="{part}-{k}" style="--c:{tone}">
<summary>{art(k)}
<div class="head">{text(f'{part}-{k}.t', title, 'h2')}{text(f'{part}-{k}.s', short, 'span', ' class="short"')}<i class="arrow" aria-hidden="true"></i></div></summary>
<div class="body">{text(f'{part}-{k}.b', body, 'p')}</div>
</details>''' for k, tone, title, short, body in items)


def groups():
    named = {f'{p}-{x[0]}': x[2] for p, items in (('privacy', PRIVACY), ('terms', TERMS)) for x in items}
    out = []
    for g, tone, pic, name, items in FAQ:
        rows = []
        for k, q, a, to in items:
            more = f'<a class="more" href="~/{to.split("-")[0]}/#{to}">{text(to + ".t", named[to])}</a>' if to else ''
            rows.append(f'''<details class="card q lit" id="faq-{k}"><summary><div class="head">{text(f'faq-{k}.q', q, 'h3')}<i class="arrow" aria-hidden="true"></i></div></summary>
<div class="body">{text(f'faq-{k}.a', a, 'p')}{more}</div></details>''')
        out.append(f'''<section class="in group" id="{g}" style="--c:{tone}">
<div class="lead lit">{art(pic)}{text(f'faq.{g}', name, 'h2')}</div>
<div class="list">
{chr(10).join(rows)}
</div></section>''')
    return '\n'.join(out)


assert set(A) == {x[0] for x in PRIVACY + TERMS}
PAGES = ['home', 'privacy', 'terms', 'faq', 'contact']
at = lambda p: '' if p == 'home' else p + '/'
SVG = {'pay': '<rect x="2.5" y="6" width="19" height="12.500" rx="3"/><circle cx="12" cy="12.200" r="2.800"/><path d="M6 9.500v.01M18 15v.01"/>',
       'fault': '<path d="M6 16.500V11a6 6 0 0 1 12 0v5.500l1.500 2h-15zM10 21h4M12 2.500V5"/>',
       'data': '<circle cx="12" cy="8" r="4"/><path d="M4.500 20.500c.6-4.500 3.500-6.500 7.500-6.500s6.900 2 7.500 6.500"/>',
       'text': '<path d="M12 6.500C9.500 4.800 6.500 4.300 3 4.500V18c3.500-.2 6.500.3 9 2 2.500-1.700 5.500-2.200 9-2V4.500c-3.500-.2-6.500.3-9 2zM12 6.500V20"/>'}
TONE = {'pay': '#b9822b', 'fault': '#c8743e', 'data': '#6a5ac0', 'text': '#2fa06b'}
WHAT = {'home': (('নূরঘর অ্যাপ: গোপনীয়তা ও শর্ত', 'NoorGhor app: privacy and terms'), 'নূরঘর কোন তথ্য নেয়, কেন নেয়, আর নূরঘর ব্যবহারের নিয়মগুলো কী, সব এখানে সহজ কথায়।', 'What NoorGhor asks for and why, and the rules for using the app, all in plain words.'),
        'privacy': (('গোপনীয়তার নীতি | নূরঘর অ্যাপ', 'Privacy policy | NoorGhor app'), 'নূরঘর কোন তথ্য নেয়, কেন নেয়, কোথায় রাখে আর কে দেখতে পারে, ছবিসহ সহজ কথায়।', 'What the NoorGhor app collects, why, where it is kept and who can see it, in plain words with pictures.'),
        'terms': (('ব্যবহারের শর্ত | নূরঘর অ্যাপ', 'Terms of use | NoorGhor app'), 'নূরঘর ব্যবহারের নিয়মগুলো, ছবিসহ সহজ কথায়।', 'The rules for using the NoorGhor app, in plain words with pictures.'),
        'faq': (('প্রশ্ন ও উত্তর | নূরঘর অ্যাপ', 'Questions and answers | NoorGhor app'), 'নামাজের সময়, অ্যালার্ম, অ্যাকাউন্ট, টাকা আর কমিউনিটি নিয়ে সবচেয়ে দরকারি প্রশ্নের সোজা উত্তর।', 'Plain answers about prayer times, alarms, accounts, payments and the community in the NoorGhor app.'),
        'contact': (('যোগাযোগ | নূরঘর অ্যাপ', 'Contact | NoorGhor app'), 'নূরঘরের টেলিগ্রামসহ সব ঠিকানা, আর কী লিখলে তাড়াতাড়ি সমাধান হয়।', 'Telegram and the other ways to reach the makers of NoorGhor, and what to write to get help quickly.')}
used, seen = {}, set()
for page in PAGES:
    nav = ''.join(f'<a href="~/{at(p)}"{" aria-current=page" if p == page else ""}>{text("nav." + p, TOP["nav." + p])}</a>' for p in PAGES)
    door = lambda p, tone, pic, name: f'''<a class="card door-card lit" href="~/{at(p)}" style="--c:{tone}">{art(pic)}
<span class="head">{text(name, TOP[name], 'h3')}{text('home.' + p, TOP['home.' + p], 'span', ' class="short"')}<i class="arrow go" aria-hidden="true"></i></span></a>'''
    question = {k: (q, tone) for _, tone, _, _, items in FAQ for k, q, _, _ in items}
    ask = '' if page == 'contact' else '<div class="ask"><div>{{contact.title h2}}{{contact.say p}}</div><a class="btn" href="~/contact/">{{contact.go}}</a></div>'
    title = WHAT[page][0]
    en = WHAT[page][2]
    put = {
        'body': read(page + '.html'), 'header': read('header.html'), 'defs': read('defs.svg'), 'door': read('door.svg'), 'ask': ask, 'nav': nav, 'page': page, 'at': at(page),
        'title': f'<title data-en="{esc(title[1])}">{title[0]}</title>', **{k: f'[[{k}]]' for k in ('url', 'name', 'about', 'locale')},
        'cards': cards(page, PRIVACY if page == 'privacy' else TERMS) if page in ('privacy', 'terms') else '',
        'groups': groups() if page == 'faq' else '', 'scene': A2.get(page, ''),
        'doors': '\n'.join([door('privacy', '#2f6f86', 'safe', 'privacy.title'), door('terms', '#8a3f5e', 'agree', 'terms.title'), door('faq', '#2c5f9e', 'faq', 'faq.title'), door('contact', '#1f7a5c', 'contact', 'nav.contact')]),
        'quick': '\n'.join(f'<li class="lit"><a href="~/faq/#faq-{k}" style="--c:{question[k][1]}">{text(f"faq-{k}.q", question[k][0])}</a></li>' for k in QUICK),
        'tips': '\n'.join(f'<li class="lit" style="--c:{TONE[k]}"><svg viewBox="0 0 24 24" aria-hidden="true">{SVG[k]}</svg><h3 data-k="write.{k}" data-en="{esc(TOP["write." + k][1])}">{TOP["write." + k][0]}</h3>{text(f"write.{k}.b", TOP[f"write.{k}.b"], "p")}</li>' for k in SVG),
    }
    t = read('layout.html')
    for _ in range(3):
        t = re.sub(r'<!--(\w+)-->', lambda m: put[m[1]], t)
    t = re.sub(r'\{\{([\w.]+)(?: (\w+)(?: ([^}]*))?)?\}\}', lambda m: text(m[1], TOP[m[1]], m[2] or 'span', ' ' + m[3] if m[3] else ''), t)
    t = re.sub(r'(\d\.\d)00\b', r'\1', t)
    assert '{{' not in t and len(re.findall(' id="([^"]+)"', t)) == len(set(re.findall(' id="([^"]+)"', t))), page
    for d, out in (('', t), ('en/', english(t, page))):
        name, about = (title[1], en) if d else (title[0], WHAT[page][1])
        for k, v in (('url', SITE + d + at(page)), ('name', name), ('about', about), ('locale', 'en_US' if d else 'bn_BD')):
            out = out.replace(f'[[{k}]]', esc(v))
        # the English pages lie one folder deeper, and only the files they share do not
        out = re.sub(r'~/(?=img/|font/|style\.css|\w+\.js)', '../' * ((page != 'home') + bool(d)) or './', out).replace('~/', './' if page == 'home' else '../')
        assert '~/' not in out and '[[' not in out, page
        f = here.parent / d / at(page) / 'index.html'
        f.parent.mkdir(exist_ok=True)
        f.write_text(out + '\n')
    used[page] = set(re.findall(r'data-k="([\w.-]+)"', t))
    seen |= used[page]
    print(page, len(t) // 1024, 'KB')
assert not set(TOP) - seen, set(TOP) - seen
links = lambda p: ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{d}{at(p)}"/>' for l, d in (('bn', ''), ('en', 'en/'), ('x-default', '')))
(here.parent / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + ''.join(f'<url><loc>{SITE}{d}{at(p)}</loc>{links(p)}</url>\n' for d in ('', 'en/') for p in PAGES) + '</urlset>\n')

if len(sys.argv) > 1:
    q = lambda t: "'" + t.replace('\\', '\\\\').replace("'", "\\'").replace('$', '\\$').replace('\n', '\\n') + "'"
    parts = [(('সব পাতার বোতাম আর হোম', 'Buttons and the front page'), [(k, v) for k, v in TOP.items() if not k.startswith(('faq.', 'write.', 'contact.'))]),
             (('যোগাযোগের পাতা', 'The contact page'), [(k, v) for k, v in TOP.items() if k.startswith(('write.', 'contact.'))])]
    for name, part, items in ((('গোপনীয়তা', 'Privacy'), 'privacy', PRIVACY), (('শর্ত', 'Terms'), 'terms', TERMS)):
        parts += [((f'{name[0]}: {t[0]}', f'{name[1]}: {t[1]}'), [(f'{part}-{k}.t', t), (f'{part}-{k}.s', s), (f'{part}-{k}.b', b)]) for k, _, t, s, b in items]
    parts.append((('প্রশ্ন ও উত্তর', 'Questions'), [(k, v) for k, v in TOP.items() if k.startswith('faq.')] + [(f'faq.{g}', n) for g, _, _, n, _ in FAQ]))
    parts += [((f'প্রশ্ন: {q_[0]}', f'Question: {q_[1]}'), [(f'faq-{k}.q', q_), (f'faq-{k}.a', a)]) for _, _, _, _, items in FAQ for k, q_, a, _ in items]
    rows = ['/// The texts of the policy website, topic by topic: key, Bangla, English.', '/// Written by src/build.py of the repo noor-policy; do not change it here.',
            'const policyTexts = <(String bn, String en, List<(String key, String bn, String en)> texts)>[']
    for n, items in parts:
        rows += [f'  ({q(n[0])}, {q(n[1])}, ['] + [f'    ({q(k)}, {q(v[0])}, {q(v[1])}),' for k, v in items] + ['  ]),']
    (pathlib.Path(sys.argv[1]) / 'lib/core/policy_texts.dart').write_text('\n'.join(rows + ['];']) + '\n')
