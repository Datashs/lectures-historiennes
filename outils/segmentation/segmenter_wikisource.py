#!/usr/bin/env python3
"""Découpe une page Wikisource en paragraphes (§n) et notes (nN), au même format que segmenter.py.

Usage : python3 -I segmenter_wikisource.py page.html prefixe ['{"erreur": "correction"}']

page.html : rendu de la page (https://fr.wikisource.org/wiki/<Titre>?action=render).
Produit <prefixe>.txt (texte brut, notes en fin) et <prefixe>.seg.txt
(« [§12 | p. 8] », « [titre | p. 8] », « [n3 | p. ?] » ; appels de note « [n3] » dans le corps).
Les pages sont celles de l'édition d'origine, lues dans les marqueurs de page de Wikisource.
Le troisième argument, facultatif, corrige des erreurs d'OCR (remplacements littéraux).
Dépendance : beautifulsoup4 et lxml.
"""
import sys, re, json
from bs4 import BeautifulSoup, NavigableString, Tag
src, prefix = sys.argv[1], sys.argv[2]
fixes = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
s = BeautifulSoup(open(src, encoding='utf-8').read(), 'lxml')
for sel in ['style', 'script', '#headertemplate', '.mw-editsection']:
    for e in s.select(sel): e.decompose()
notes = []
for i, li in enumerate(s.select('ol.references li'), 1):
    for a in li.select('.mw-cite-backlink'): a.decompose()
    notes.append(' '.join(li.get_text().replace('↑', '').split()))
for e in s.select('.mw-references-wrap, ol.references'): e.decompose()
def clean(t):
    t = ' '.join(t.split())
    for a, b in fixes.items(): t = t.replace(a, b)
    t = t.replace('COUL ANGES', 'COULANGES')
    return t
segs = []; page = None; n = 0
ROMAN = re.compile(r'^(?:[IVXL]+)\.?$')
def walk(node):
    global page, n
    for c in node.children:
        if isinstance(c, Tag):
            cls = c.get('class') or []
            if 'pagenum' in cls:
                page = c.get('id') or page; continue
            if c.name == 'p':
                start = page
                for pn in c.select('.pagenum'):
                    # page number before any text -> this paragraph starts on that page
                    before = ''.join(x for x in pn.find_all_previous(string=True) if x.find_parent('p') is c)
                    if not before.strip(): start = pn.get('id')
                    page = pn.get('id'); pn.decompose()
                for sup in c.select('sup.reference'):
                    m = re.search(r'\d+', sup.get_text()); sup.replace_with(f'[n{m.group()}]' if m else '')
                t = clean(c.get_text())
                if not t: continue
                if ROMAN.match(t) or len(t) < 40 and t.isupper():
                    segs.append(('titre', start, t))
                else:
                    n += 1; segs.append((f'§{n}', start, t))
            else:
                txt = ' '.join(c.get_text().split())
                if c.name in ('div','center','span','h2','h3','h4') and not c.find('p') and ROMAN.match(txt):
                    segs.append(('titre', page, txt)); continue
                walk(c)
walk(s)
# also catch standalone roman numerals outside <p> (centered section headings)
with open(prefix + '.seg.txt', 'w', encoding='utf-8') as f:
    for sid, p, t in segs: f.write(f'[{sid} | p. {p}] {t}\n\n')
    for i, t in enumerate(notes, 1): f.write(f'[n{i} | p. ?] {clean(t)}\n\n')
with open(prefix + '.txt', 'w', encoding='utf-8') as f:
    f.write('\n\n'.join(t for _, _, t in segs))
    if notes: f.write('\n\nNOTES\n\n' + '\n'.join(f'{i}. {clean(t)}' for i, t in enumerate(notes, 1)))
print(prefix, sum(len(t.split()) for _, _, t in segs), 'mots,', n, '§,', len(notes), 'notes, pages', segs[0][1], '-', segs[-1][1])
