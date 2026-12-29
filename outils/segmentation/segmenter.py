#!/usr/bin/env python3
"""Découpe déterministe d'un PDF d'article en paragraphes numérotés (§n) et notes (nN).

Usage : python3 -I segmenter.py article.pdf sortie_prefixe [--taille-corps 12] [--de-page 1 --a-page N]

Produit :
  <prefixe>.seg.txt  : un segment par bloc, précédé de « [§12 | p. 8] », « [n17 | p. 8] » ou « [titre | p. 8] »
  <prefixe>.seg.json : liste des segments {id, type, page, texte}

Règles (PDF composés en LaTeX ou traitement de texte, une colonne) :
  - corps : taille de police proche de la taille dominante ; nouveau paragraphe si la ligne est en retrait
    alors que la précédente était pleine, ou si la ligne précédente s'arrêtait nettement avant la marge droite ;
  - titres : taille nettement supérieure au corps ; segment « titre », non numéroté ;
  - notes : taille nettement inférieure ; nouvelle note quand la ligne commence par « 12. » ;
  - numéros de page seuls sur leur ligne : ignorés ;
  - un paragraphe coupé par un saut de page continue sur la page suivante (ancré à sa page de début).
La numérotation est la même pour tous les lecteurs : c'est la couche commune des lectures.
"""
import argparse, json, re, statistics
from collections import Counter
import pymupdf


def lignes(doc, p0, p1):
    out = []
    for pn in range(p0 - 1, p1):
        page = doc[pn]
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                t = "".join(s["text"] for s in l["spans"]).strip()
                if not t:
                    continue
                tailles = [s["size"] for s in l["spans"] if s["text"].strip()]
                out.append(dict(page=pn + 1, x0=l["bbox"][0], x1=l["bbox"][2], taille=max(tailles), texte=t))
    return out


def joindre(a, b):
    if a.endswith("-") and b[:1].islower():
        return a[:-1] + b
    return a + " " + b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf"); ap.add_argument("prefixe")
    ap.add_argument("--de-page", type=int, default=1); ap.add_argument("--a-page", type=int)
    a = ap.parse_args()
    doc = pymupdf.open(a.pdf)
    L = lignes(doc, a.de_page, a.a_page or len(doc))
    corps = statistics.mode(round(l["taille"]) for l in L)
    cl = [l for l in L if abs(l["taille"] - corps) < 0.8]
    marge_g = Counter(round(l["x0"]) for l in cl).most_common(1)[0][0]
    marge_d = statistics.median(l["x1"] for l in cl)
    bloc = [l["x1"] for l in cl if l["x0"] > marge_g + 20]
    marge_d_bloc = sorted(bloc)[int(len(bloc) * 0.75)] if len(bloc) >= 8 else marge_d

    def droite(ligne):
        return marge_d_bloc if ligne["x0"] > marge_g + 20 else marge_d
    segs, cur, prev = [], None, None
    npara = 0

    def fermer():
        nonlocal cur
        if cur:
            cur["texte"] = re.sub(r"\s+", " ", cur["texte"]).strip()
            if not cur.pop("_dejà", False):
                segs.append(cur)
        cur = None

    for l in L:
        t, sz = l["texte"], l["taille"]
        if re.fullmatch(r"\d{1,4}", t) and abs(sz - corps) < 0.8 and l["x0"] > marge_g + 100:
            continue  # numéro de page
        if sz >= corps + 1.5:  # titre
            if cur and cur["type"] == "titre" and cur["page"] == l["page"] and prev and abs(prev["taille"] - sz) < 0.5:
                cur["texte"] += " " + t
            else:
                fermer(); cur = dict(type="titre", page=l["page"], texte=t)
            prev = l; continue
        if sz <= corps - 1.2:  # note
            m = re.match(r"(\d{1,3})\.\s", t)
            if m:
                fermer(); cur = dict(type="note", id=f"n{m.group(1)}", page=l["page"], texte=t[m.end():])
            elif cur and cur["type"] == "note":
                cur["texte"] = joindre(cur["texte"], t)
            # ligne de note orpheline ignorée sinon
            prev = l; continue
        # corps
        retrait = l["x0"] > marge_g + 8
        prev_corps = prev if (prev and abs(prev["taille"] - corps) < 0.8) else None
        prev_courte = prev_corps is not None and prev_corps["x1"] < droite(prev_corps) - 25
        prev_pleine_retrait_bloc = prev_corps is not None and prev_corps["x0"] > marge_g + 20  # bloc cité
        nouveau = (cur is None or cur["type"] != "para" or prev_courte
                   or (retrait and prev_corps is not None and not prev_courte
                       and abs(l["x0"] - prev_corps["x0"]) > 6 and not (prev_pleine_retrait_bloc and l["x0"] > marge_g + 20)))
        if cur and cur["type"] == "note" and not prev_courte:
            nouveau = True
        if cur and cur["type"] != "para":
            # retour au corps après une note ou un titre : continuation possible d'un paragraphe coupé par la page
            dernier = next((s for s in reversed(segs + ([cur] if cur else [])) if s["type"] == "para"), None)
            fermer()
            if dernier is not None and dernier.get("_ouvert") and (not retrait or abs(l["x0"] - dernier.get("_x0", -99)) < 4):
                cur = dernier; cur["_dejà"] = True
                cur["texte"] = joindre(cur["texte"], t); cur["_ouvert"] = l["x1"] >= droite(l) - 25
                prev = l; continue
            nouveau = True
        if nouveau:
            fermer(); npara += 1
            cur = dict(type="para", id=f"§{npara}", page=l["page"], texte=t)
        else:
            cur["texte"] = joindre(cur["texte"], t)
        cur["_ouvert"] = l["x1"] >= droite(l) - 25
        cur["_x0"] = l["x0"]
        prev = l
    fermer()
    for s in segs:
        s.pop("_ouvert", None); s.pop("_x0", None)
    # remettre les segments dans l'ordre de lecture (une continuation a pu être déplacée)
    with open(a.prefixe + ".seg.json", "w", encoding="utf-8") as f:
        json.dump(segs, f, ensure_ascii=False, indent=1)
    with open(a.prefixe + ".seg.txt", "w", encoding="utf-8") as f:
        for s in segs:
            tag = s.get("id", "titre")
            f.write(f"[{tag} | p. {s['page']}] {s['texte']}\n\n")
    print(f"corps={corps} marge_g={marge_g} marge_d={marge_d:.0f} paragraphes={npara} notes={sum(s['type']=='note' for s in segs)}")


if __name__ == "__main__":
    main()
