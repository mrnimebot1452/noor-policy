#!/usr/bin/env python3
"""Builds index.html out of page.html, content.py and art.py.
With a folder of the app (.../noor) as argument it also writes the list of texts
for the admin panel, lib/core/policy_texts.dart. Copy that file to noor-pc too."""
import html, pathlib, re, sys
from art import A
from content import TOP, PRIVACY, TERMS

here = pathlib.Path(__file__).parent
esc = lambda t: html.escape(t, quote=True)


def text(k, two, tag='span', more=''):
    return f'<{tag} data-k="{k}" data-en="{esc(two[1])}"{more}>{html.escape(two[0], quote=False)}</{tag}>'


def cards(part, items):
    out = []
    for i, (k, tone, title, short, body) in enumerate(items):
        k = f'{part}-{k}'
        art = A[k.split('-', 1)[1]]
        out.append(f'''<details class="card" id="{k}" style="--c:{tone}">
<summary><svg class="art" viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{art}</svg>
<div class="head">{text(k + '.t', title, 'h3')}{text(k + '.s', short, 'span', ' class="short"')}<i class="arrow" aria-hidden="true"></i></div></summary>
<div class="body">{text(k + '.b', body, 'p')}</div>
</details>''')
    return '\n'.join(out)


assert set(A) == {x[0] for x in PRIVACY + TERMS}
page = (here / 'page.html').read_text()
page = re.sub(r'\{\{([\w.]+)(?: (\w+)(?: ([^}]*))?)?\}\}', lambda m: text(m[1], TOP[m[1]], m[2] or 'span', ' ' + m[3] if m[3] else ''), page)
page = page.replace('<!--privacy-->', cards('privacy', PRIVACY)).replace('<!--terms-->', cards('terms', TERMS))
page = re.sub(r'(\d\.\d)00\b', r'\1', page)
(here.parent / 'index.html').write_text(page)

if len(sys.argv) > 1:
    q = lambda t: "'" + t.replace('\\', '\\\\').replace("'", "\\'").replace('$', '\\$').replace('\n', '\\n') + "'"
    used = set(re.findall(r'data-k="([\w.]+)"', page))
    parts = [(('শুরু আর শেষ', 'Top and bottom'), [(k, v) for k, v in TOP.items() if k in used])]
    for name, part, items in ((('গোপনীয়তা', 'Privacy'), 'privacy', PRIVACY), (('শর্ত', 'Terms'), 'terms', TERMS)):
        parts += [((f'{name[0]}: {t[0]}', f'{name[1]}: {t[1]}'), [(f'{part}-{k}.t', t), (f'{part}-{k}.s', s), (f'{part}-{k}.b', b)]) for k, _, t, s, b in items]
    rows = ['/// The texts of the policy website, topic by topic: key, Bangla, English.', '/// Written by src/build.py of the repo noor-policy; do not change it here.',
            'const policyTexts = <(String bn, String en, List<(String key, String bn, String en)> texts)>[']
    for n, items in parts:
        rows += [f'  ({q(n[0])}, {q(n[1])}, ['] + [f'    ({q(k)}, {q(v[0])}, {q(v[1])}),' for k, v in items] + ['  ]),']
    (pathlib.Path(sys.argv[1]) / 'lib/core/policy_texts.dart').write_text('\n'.join(rows + ['];']) + '\n')
print(len(page) // 1024, 'KB')
