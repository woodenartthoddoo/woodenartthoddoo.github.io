#!/usr/bin/env python3
"""Build the Russian page (ru/index.html) from the English page (index.html).

Run from the repository root after any change to index.html:

    python3 tools/build_ru.py

Every English text on the page is listed in tools/ru_strings.py with its
Russian translation. The script replaces them, fixes media paths for the /ru/
folder, switches language tags and structured data to Russian, and then lists
any English text it could not find a translation for, so new wording is never
silently left in English.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ru_strings import STRINGS, EXACT  # noqa: E402

BASE = 'https://woodenartthoddoo.github.io/'
src = (ROOT / 'index.html').read_text(encoding='utf-8')
s = src

# 1. Exact replacements for code fragments (template literals etc.)
for en, ru in EXACT:
    if en not in s:
        sys.exit(f'EXACT string not found in index.html: {en!r}')
    s = s.replace(en, ru)

# 2. Text replacements, longest first, only where a text is a whole value:
#    between tags (>…<) or inside quotes ("…", '…', `…`).
pairs = []
for en, ru in STRINGS:
    pairs.append((en, ru))
    if '&amp;' in en:  # the same text inside JavaScript uses a plain "&"
        pairs.append((en.replace('&amp;', '&'), ru.replace('&amp;', '&')))
pairs.sort(key=lambda p: -len(p[0]))
missing = []
# Inside an HTML attribute, only translate attributes that hold human-readable text,
# never class, id, href and similar (e.g. class="brand" must stay as it is).
TEXT_ATTRS = ('alt', 'aria-label', 'placeholder', 'content', 'title', 'data-wa', 'label')
attr_before = re.compile(r'([\w-]+)=["\']$')


def translate(m, ru):
    a = attr_before.search(m.string, max(0, m.start() - 30), m.start())
    if a and a.group(1) not in TEXT_ATTRS:
        return m.group(0)
    return m.group(1) + ru + m.group(2)


for en, ru in pairs:
    pat = re.compile(r'(?<=[>"\'`])(\s*)' + re.escape(en) + r'(\s*)(?=[<"\'`])')
    n = len(pat.findall(s))
    s = pat.sub(lambda m: translate(m, ru), s)
    if n == 0 and '&amp;' not in en and not any(e == en.replace('&', '&amp;') for e, _ in STRINGS):
        missing.append(en)

# 3. Paths: the page lives in /ru/, so media and images are one level up
s = re.sub(r'([("\'`])(media|images)/', r'\1../\2/', s)

# 4. Language, canonical URL and social tags
s = s.replace('<html lang="en">', '<html lang="ru">', 1)
s = s.replace('<link rel="canonical" href="' + BASE + '">', '<link rel="canonical" href="' + BASE + 'ru/">', 1)
s = s.replace('<meta property="og:url" content="' + BASE + '">', '<meta property="og:url" content="' + BASE + 'ru/">', 1)
s = s.replace('<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="ru_RU">',
              '<meta property="og:locale" content="ru_RU">\n<meta property="og:locale:alternate" content="en_GB">', 1)
s = s.replace('<a href="/" lang="en" hreflang="en" aria-current="page">EN</a><a href="/ru/" lang="ru" hreflang="ru">RU</a>',
              '<a href="/" lang="en" hreflang="en">EN</a><a href="/ru/" lang="ru" hreflang="ru" aria-current="page">RU</a>', 1)
s = s.replace("toLocaleDateString('en-GB'", "toLocaleDateString('ru-RU'", 1)

# 5. Structured data in Russian, FAQ rebuilt from the translated questions
m = re.search(r'<script type="application/ld\+json">\n(.*?)\n</script>', s, re.S)
data = json.loads(m.group(1).replace('<\\/', '</'))
import html as _html
faq = [(_html.unescape(q), _html.unescape(re.sub('<[^>]+>', '', a)))
       for q, a in re.findall(r'<summary>(.*?)</summary><p>(.*?)</p>', s)]
lookup = {en: ru for en, ru in pairs}
for node in data['@graph']:
    t = node['@type']
    if t == 'WebSite' or t == 'WebPage':
        node['inLanguage'] = 'ru'
    if t == 'WebPage':
        node['@id'] = BASE + 'ru/#webpage'
        node['url'] = BASE + 'ru/'
        node['name'] = _html.unescape(re.search(r'<title>(.*?)</title>', s).group(1))
        node['description'] = _html.unescape(re.search(r'<meta name="description" content="(.*?)">', s).group(1))
    if t == 'FAQPage':
        node['@id'] = BASE + 'ru/#faq'
        node['inLanguage'] = 'ru'
        node['mainEntity'] = [{'@type': 'Question', 'name': q,
                               'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]
    if isinstance(t, list):  # the business itself: keep English, add Russian service names
        for o in node['hasOfferCatalog']['itemListElement']:
            name = o['itemOffered']['name']
            o['itemOffered']['alternateName'] = lookup.get(name, name)
s = s[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + s[m.end(1):]

# 6. Report English text that is still on the page
body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)
body = re.sub(r'<svg.*?</svg>', ' ', body, flags=re.S)
keep = {'WhatsApp +960 770 1470', 'Wooden Heart Events', 'Wooden Heart', 'WhatsApp', 'Instagram', '@woodenheart_events', 'EN', 'RU', 'FAQ', 'Vista Design'}
left = []
for t in re.findall(r'>([^<>]+)<', body):
    t = t.strip()
    if re.search(r'[A-Za-z]{3}', t) and t not in keep and not re.search('[А-Яа-яЁё]', t):
        left.append(t)
for t in re.findall(r'\b(?:alt|aria-label|placeholder|content)="([^"]*)"', body):
    if re.search(r'\b(the|and|of|with|to|on|for|your|our)\b', t) and not re.search('[А-Яа-яЁё]', t):
        left.append(t)

out = ROOT / 'ru' / 'index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(s, encoding='utf-8')
print(f'Wrote {out.relative_to(ROOT)}')
if missing:
    print('\nTranslations no longer used (English text changed or removed):')
    for t in missing:
        print('  -', t)
if left:
    print('\nEnglish text still on the Russian page (add it to tools/ru_strings.py):')
    for t in sorted(set(left)):
        print('  -', t)
