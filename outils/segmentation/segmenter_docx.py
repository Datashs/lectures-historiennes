#!/usr/bin/env python3
"""Découpe déterministe d'un .docx en paragraphes (§n) et notes (nN), au même format que segmenter.py.

Usage : python3 -I segmenter_docx.py article.docx prefixe

Chaque paragraphe non vide du corps devient un segment §n (numérotation continue) ; les titres (styles
« Heading », « Titre ») deviennent des segments « titre » non numérotés ; les notes de bas de page appelées
dans un paragraphe sont placées juste après lui, numérotées selon leur ordre d'appel. Un .docx n'a pas de
pagination stable : l'étiquette de page vaut « p. 1 » pour tous les segments.
"""
import re, sys, zipfile, json
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def texte(el):
    out = []
    for n in el.iter():
        if n.tag == W + "t" and n.text:
            out.append(n.text)
        elif n.tag == W + "tab":
            out.append(" ")
        elif n.tag == W + "footnoteReference":
            out.append(f"\x00{n.get(W + 'id')}\x00")
    return "".join(out)


def main():
    src, pre = sys.argv[1], sys.argv[2]
    z = zipfile.ZipFile(src)
    notes = {}
    if "word/footnotes.xml" in z.namelist():
        for fn in ET.fromstring(z.read("word/footnotes.xml")).findall(W + "footnote"):
            t = re.sub(r"\s+", " ", texte(fn).replace("\x00", "")).strip()
            if t:
                notes[fn.get(W + "id")] = t
    body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
    segs, npara, nnote = [], 0, 0
    for p in body.iter(W + "p"):
        brut = texte(p)
        appels = re.findall(r"\x00(\d+)\x00", brut)
        t = re.sub(r"\s+", " ", re.sub(r"\x00(\d+)\x00", " ", brut)).strip()
        if not t:
            continue
        sty = p.find(f"{W}pPr/{W}pStyle")
        style = sty.get(W + "val") if sty is not None else ""
        if re.match(r"(Heading|Titre|Title)", style, re.I):
            segs.append(dict(type="titre", page=1, texte=t))
        else:
            npara += 1
            segs.append(dict(type="para", id=f"§{npara}", page=1, texte=t))
        for a in appels:
            if a in notes:
                nnote += 1
                segs.append(dict(type="note", id=f"n{nnote}", page=1, texte=notes[a], word_id=a))
    json.dump(segs, open(pre + ".seg.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(pre + ".seg.txt", "w", encoding="utf-8") as f:
        for s in segs:
            f.write(f"[{s.get('id', 'titre')} | p. {s['page']}] {s['texte']}\n\n")
    print(f"paragraphes={npara} notes={nnote}")


if __name__ == "__main__":
    main()
