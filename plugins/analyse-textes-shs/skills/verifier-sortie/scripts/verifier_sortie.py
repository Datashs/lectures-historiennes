#!/usr/bin/env python3
"""Vérifie la sortie JSON d'une grille de lecture (contrat de grille, version 1).

Usage :
    python3 verifier_sortie.py TEXTE SORTIE.json [--grille grille.yaml]
                               [--rapport rapport.md] [--seuil 0.85]
                               [--decalage-pages N]

TEXTE : le texte analysé (.txt, .md ; .pdf si pdftotext est installé).
Le script contrôle le format, la cohérence avec grille.yaml, la présence de
chaque citation dans le texte et l'accord entre l'endroit trouvé et l'ancrage
déclaré. Il n'utilise que la bibliothèque standard (PyYAML si disponible).

Codes de sortie : 0 = conforme (citations éventuellement signalées),
2 = erreurs de format, 3 = fichier illisible.
"""
import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
import unicodedata

CONTRAT = 1
TYPES_PIVOT = {"enonce", "trace", "decision", "acteur"}
SOUS_TYPES = {
    "enonce": {"these", "these_intermediaire", "donnee", "accord_prealable",
               "fait", "interpretation", "objection"},
    "trace": {"archive", "imprime", "serie", "temoignage", "objet",
              "donnee_auteur", "secondaire"},
    "decision": {"lecture", "application", "restitution", "choix_conceptuel",
                 "regle_de_passage"},
    "acteur": set(),
}
RELATIONS_PIVOT = {"appuie", "conteste", "precise", "neutralise", "derive_de"}
STATUTS = {"explicite", "reconstruit", "attribue"}
MAX_MOTS_CITATION = 25


# ---------------------------------------------------------------- texte
def lire_texte(chemin):
    if chemin.lower().endswith(".pdf"):
        if not shutil.which("pdftotext"):
            sys.exit("pdftotext absent : convertir le PDF en texte d'abord.")
        res = subprocess.run(["pdftotext", "-layout", chemin, "-"],
                             capture_output=True, text=True, check=True)
        return res.stdout
    with open(chemin, encoding="utf-8", errors="replace") as f:
        return f.read()


RE_PAGE_MARQUE = re.compile(r"\[\s*p\.?\s*(\d{1,4})\s*\]", re.I)
RE_PARA_MARQUE = re.compile(r"^\s*\[?§\s*(\d{1,4})\]?", re.M)
# Texte segmenté : « [§12 | p. 8] », « [titre | p. 8] », notes « [n3 | p. 8] » ou « [n3 | p. ?] »,
# appels de note dans le corps : « [n3] ».
RE_SEG_PAGE = re.compile(r"^\s*\[(?:§\s*\d{1,4}|titre)\s*\|\s*p\.\s*(\d{1,4})\s*\]", re.M)
RE_NOTE_SEG = re.compile(r"^\s*\[n(\d{1,4})\s*(?:\|[^\]]*)?\]", re.M)
RE_APPEL_NOTE = re.compile(r"\[n(\d{1,4})\]")


def reperes(texte, decalage=0):
    """Renvoie deux fonctions : position -> page, position -> paragraphe.

    decalage : écart entre la page physique du fichier et la pagination de
    la publication (page publiée = page physique + decalage)."""
    # Pages : sauts de page (\f) ou marques [p. 12].
    pages = []  # (position, numéro)
    if "\f" in texte:
        n = 1 + decalage
        pages.append((0, n))
        for m in re.finditer("\f", texte):
            n += 1
            pages.append((m.end(), n))
        source_pages = ("sauts de page, décalage %+d" % decalage) if decalage \
            else "sauts de page (numérotation physique du fichier)"
    marques = [(m.start(), int(m.group(1))) for m in RE_PAGE_MARQUE.finditer(texte)]
    # Des [p. n] ne sont des marques de page que s'ils sont nombreux et croissants
    # (sinon ce sont des renvois bibliographiques).
    if len(marques) >= 3 and all(a[1] <= b[1] for a, b in zip(marques, marques[1:])):
        pages = marques
        source_pages = "marques [p. n]"
    seg = [(m.start(), int(m.group(1))) for m in RE_SEG_PAGE.finditer(texte)]
    if len(seg) >= 3 and all(a[1] <= b[1] for a, b in zip(seg, seg[1:])):
        pages = seg
        source_pages = "texte segmenté [§n | p. X]"
    if not pages:
        source_pages = None

    # Paragraphes : marques §n si présentes, sinon blocs séparés par une ligne vide.
    paras = [(m.start(), int(m.group(1))) for m in RE_PARA_MARQUE.finditer(texte)]
    if paras:
        source_paras = "marques §n"
    else:
        paras, n = [], 0
        for m in re.finditer(r"(?:^|\n\s*\n)(\s*\S)", texte):
            n += 1
            paras.append((m.start(1), n))
        source_paras = "blocs séparés par une ligne vide"

    def chercher(table, pos):
        val = None
        for p, num in table:
            if p <= pos:
                val = num
            else:
                break
        return val

    # Notes placées hors du corps (texte segmenté) : une citation tirée de la
    # note n se rattache au paragraphe où la note est appelée.
    notes = [(m.start(), int(m.group(1))) for m in RE_NOTE_SEG.finditer(texte)]
    blocs = sorted([(p, "§", n) for p, n in paras] + [(p, "n", n) for p, n in notes])
    appels = {}
    for m in RE_APPEL_NOTE.finditer(texte):
        num = int(m.group(1))
        if num not in appels:
            appels[num] = chercher(paras, m.start())
    if notes:
        source_paras += " ; notes rattachées au paragraphe d'appel"

    def para_de(pos):
        dernier = None
        for p, sorte, num in blocs:
            if p <= pos:
                dernier = (sorte, num)
            else:
                break
        if dernier and dernier[0] == "n":
            # note sans appel repérable dans le corps : on garde le paragraphe qui précède
            return appels.get(dernier[1]) or chercher(paras, pos)
        return chercher(paras, pos)

    return ((lambda pos: chercher(pages, pos)) if pages else None,
            para_de, source_pages, source_paras)


TRANS = str.maketrans({
    "’": "'", "‘": "'", "ʼ": "'", "`": "'",
    "“": '"', "”": '"', "«": '"', "»": '"',
    "–": "-", "—": "-", "‑": "-", " ": " ", " ": " ",
})


def normaliser(texte):
    """Normalise et garde la correspondance avec les positions d'origine."""
    sortie, index = [], []
    t = unicodedata.normalize("NFC", texte)
    i, n = 0, len(t)
    espace = False
    while i < n:
        c = t[i]
        if c == "­":  # trait d'union conditionnel
            i += 1
            continue
        if c == "-" and i + 1 < n and t[i + 1] == "\n":  # césure de fin de ligne
            i += 2
            while i < n and t[i] in " \t":
                i += 1
            continue
        c = c.translate(TRANS).lower()
        if c.isspace() or c in '"':
            if not espace and sortie:
                sortie.append(" ")
                index.append(i)
            espace = True
        else:
            sortie.append(c)
            index.append(i)
            espace = False
        i += 1
    return "".join(sortie).strip(), index


def fragments(citation):
    """Coupe une citation aux ellipses ([...], (...), …, ...)."""
    morceaux = re.split(r"\s*(?:\[\s*(?:\.\.\.|…)\s*\]|\(\s*(?:\.\.\.|…)\s*\)|…|\.\.\.)\s*", citation)
    return [m for m in (normaliser(x)[0] for x in morceaux) if m]


def occurrences_exactes(frags, tnorm):
    """Toutes les positions où les fragments apparaissent dans l'ordre."""
    res, depart = [], 0
    while True:
        k0 = tnorm.find(frags[0], depart)
        if k0 < 0:
            return res
        pos, ok = k0 + len(frags[0]), True
        for fr in frags[1:]:
            k = tnorm.find(fr, pos)
            if k < 0 or k - pos > 2000:  # une ellipse ne couvre pas des pages entières
                ok = False
                break
            pos = k + len(fr)
        if ok:
            res.append(k0)
        depart = k0 + 1


def chercher_citation(citation, tnorm, seuil):
    """Renvoie (verdict, [positions normalisées], ratio)."""
    frags = fragments(citation)
    if not frags:
        return "vide", [], 0.0
    occ = occurrences_exactes(frags, tnorm)
    if occ:
        return "exacte", occ, 1.0
    # Recherche approchée : on part des mots les plus longs du fragment le plus long.
    fr = max(frags, key=len)
    mots = sorted(set(re.findall(r"\w{5,}", fr)), key=len, reverse=True)[:3]
    meilleur = (0.0, None)
    for mot in mots:
        for m in re.finditer(re.escape(mot), tnorm):
            off = fr.find(mot)
            a = max(0, m.start() - off - 10)
            fen = tnorm[a:a + len(fr) + 20]
            sm = difflib.SequenceMatcher(None, fr, fen, autojunk=False)
            bloc = sm.find_longest_match(0, len(fr), 0, len(fen))
            r = min(sm.ratio() * (len(fr) + len(fen)) / (2 * len(fr)), 1.0)
            if r > meilleur[0]:
                meilleur = (r, a + max(0, bloc.b - bloc.a))
    if meilleur[0] >= seuil:
        return "approchée", [meilleur[1]], meilleur[0]
    return "introuvable", [], meilleur[0]


RE_ANC_PAGE = re.compile(r"\bp{1,2}\.?\s*(\d{1,4})(?:\s*[-–]\s*(\d{1,4}))?", re.I)
RE_ANC_PARA = re.compile(r"§\s*(\d{1,4})(?:\s*[-–]\s*(\d{1,4}))?")


def plage(regex, ancrage):
    m = regex.search(ancrage or "")
    if not m:
        return None
    a = int(m.group(1))
    b = int(m.group(2)) if m.group(2) else a
    return (a, b)


# ---------------------------------------------------------------- format
def charger_grille(chemin):
    if not chemin:
        return None
    try:
        import yaml
    except ImportError:
        print("PyYAML absent : contrôle de grille.yaml ignoré.", file=sys.stderr)
        return None
    with open(chemin, encoding="utf-8") as f:
        return yaml.safe_load(f)


def controler_format(sortie, grille):
    err, avert = [], []
    for champ in ("contrat", "grille", "texte", "ancrage", "objets", "relations"):
        if champ not in sortie:
            err.append(f"champ manquant en tête : `{champ}`")
    if sortie.get("contrat") not in (None, CONTRAT):
        err.append(f"version de contrat {sortie.get('contrat')} (attendue : {CONTRAT})")
    if sortie.get("ancrage") not in (None, "page", "paragraphe"):
        err.append("`ancrage` doit valoir `page` ou `paragraphe`")
    for champ in ("modele", "date", "version_grille", "collection"):
        if champ not in sortie:
            avert.append(f"provenance incomplète : `{champ}` absent")

    objets = sortie.get("objets") or []
    ids = {}
    types_loc_obj = set((grille or {}).get("objets") or {})
    types_loc_rel = set((grille or {}).get("relations") or {})
    attendus_obj = (grille or {}).get("objets") or {}
    attendus_rel = (grille or {}).get("relations") or {}
    for o in objets:
        oid = o.get("id")
        if not oid:
            err.append(f"objet sans `id` : {str(o)[:60]}")
            continue
        if oid in ids:
            err.append(f"`id` en double : {oid}")
        ids[oid] = o
        t = (o.get("type") or "")
        base, _, sous = t.partition("/")
        if base not in TYPES_PIVOT:
            err.append(f"{oid} : type pivot inconnu `{t}`")
        elif sous and sous not in SOUS_TYPES[base]:
            avert.append(f"{oid} : sous-type `{sous}` hors liste pour `{base}`")
        if o.get("statut") not in STATUTS:
            err.append(f"{oid} : `statut` absent ou inconnu ({o.get('statut')})")
        if not o.get("ancrage") and not o.get("citation"):
            err.append(f"{oid} : ni ancrage ni citation")
        if o.get("statut") != "reconstruit" and not o.get("citation"):
            avert.append(f"{oid} : pas de citation pour un objet {o.get('statut')}")
        if o.get("citation") and len(o["citation"].split()) > MAX_MOTS_CITATION:
            avert.append(f"{oid} : citation de plus de {MAX_MOTS_CITATION} mots")
        if grille:
            tl = o.get("type_local")
            if tl not in types_loc_obj:
                avert.append(f"{oid} : type local `{tl}` non déclaré dans grille.yaml")
            elif attendus_obj.get(tl) and attendus_obj[tl] != t and not t.startswith(attendus_obj[tl]):
                avert.append(f"{oid} : `{tl}` traduit par `{t}`, grille.yaml dit `{attendus_obj[tl]}`")
    for r in sortie.get("relations") or []:
        lib = f"{r.get('de')}→{r.get('vers')}"
        for bout in ("de", "vers"):
            if r.get(bout) not in ids:
                err.append(f"relation {lib} : `{bout}` renvoie à un id absent")
        if r.get("type") not in RELATIONS_PIVOT:
            err.append(f"relation {lib} : type pivot inconnu `{r.get('type')}`")
        if r.get("statut") not in STATUTS:
            avert.append(f"relation {lib} : `statut` absent ou inconnu")
        if grille:
            tl = r.get("type_local")
            if tl not in types_loc_rel:
                avert.append(f"relation {lib} : type local `{tl}` non déclaré")
            elif attendus_rel.get(tl) and attendus_rel[tl] != r.get("type"):
                avert.append(f"relation {lib} : `{tl}` traduit par `{r.get('type')}`, grille.yaml dit `{attendus_rel[tl]}`")
    if grille:
        for champ in ("contrat", "grille", "domaine", "objets", "relations", "non_projetable"):
            if champ not in grille:
                err.append(f"grille.yaml : rubrique `{champ}` manquante")
    return err, avert, ids


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("texte")
    ap.add_argument("sortie")
    ap.add_argument("--grille")
    ap.add_argument("--rapport")
    ap.add_argument("--seuil", type=float, default=0.85)
    ap.add_argument("--decalage-pages", type=int, default=0,
                    help="page publiée = page physique du fichier + N")
    a = ap.parse_args()

    try:
        texte = lire_texte(a.texte)
        with open(a.sortie, encoding="utf-8") as f:
            sortie = json.load(f)
        grille = charger_grille(a.grille)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Fichier illisible : {e}", file=sys.stderr)
        sys.exit(3)

    err, avert, ids = controler_format(sortie, grille)
    tnorm, index = normaliser(texte)
    page_de, para_de, src_pages, src_paras = reperes(texte, a.decalage_pages)
    systeme = sortie.get("ancrage")

    lignes, compte = [], {"exacte": 0, "approchée": 0, "introuvable": 0,
                          "sans citation": 0, "ancrage ok": 0,
                          "ancrage écart": 0, "ancrage non calculable": 0}
    for oid, o in ids.items():
        cit = o.get("citation")
        if not cit:
            compte["sans citation"] += 1
            lignes.append((oid, "sans citation", "", o.get("ancrage", ""), "—"))
            continue
        verdict, positions, ratio = chercher_citation(cit, tnorm, a.seuil)
        compte[verdict if verdict in compte else "introuvable"] += 1
        trouve, accord = "", "—"
        if positions:
            attendu = plage(RE_ANC_PAGE if systeme == "page" else RE_ANC_PARA,
                            o.get("ancrage"))
            choix = None  # (accord, page, paragraphe)
            for pos in positions:
                orig = index[min(pos, len(index) - 1)]
                pg = page_de(orig) if page_de else None
                pa = para_de(orig)
                obtenu = pg if systeme == "page" else pa
                if attendu is None or obtenu is None:
                    acc = "non calculable"
                elif attendu[0] - 1 <= obtenu <= attendu[1] + 1:
                    acc = "ok"
                else:
                    acc = "écart"
                if choix is None or (acc == "ok" and choix[0] != "ok"):
                    choix = (acc, pg, pa)
            accord, pg, pa = choix
            trouve = ", ".join(x for x in (f"p. {pg}" if pg else "",
                                           f"§{pa}" if pa else "") if x)
            if len(positions) > 1:
                trouve += f" ({len(positions)} occurrences)"
            compte["ancrage " + accord] += 1
        etiquette = verdict if verdict != "approchée" else f"approchée ({ratio:.2f})"
        lignes.append((oid, etiquette, trouve, o.get("ancrage", ""), accord))

    out = []
    out.append(f"# Vérification : {sortie.get('grille', '?')} — {sortie.get('texte', '?')}\n")
    out.append(f"- Contrat : {sortie.get('contrat')} ; ancrage déclaré : {systeme}")
    out.append(f"- Repérage des pages dans le texte : {src_pages or 'aucun (pages non calculables)'}")
    out.append(f"- Repérage des paragraphes : {src_paras}")
    out.append(f"- Objets : {len(ids)} ; relations : {len(sortie.get('relations') or [])}\n")
    out.append("## Bilan\n")
    for k, v in compte.items():
        out.append(f"- {k} : {v}")
    out.append(f"\n## Format : {len(err)} erreur(s), {len(avert)} avertissement(s)\n")
    out += [f"- ERREUR — {e}" for e in err]
    out += [f"- avertissement — {w}" for w in avert]
    out.append("\n## Citations\n")
    out.append("| id | citation | trouvée à | ancrage déclaré | accord |")
    out.append("|---|---|---|---|---|")
    for l in lignes:
        out.append("| " + " | ".join(str(x).replace("|", "/") for x in l) + " |")
    pb = [l[0] for l in lignes if l[1] == "introuvable" or l[4] == "écart"]
    out.append("\n## À revoir\n")
    out.append(", ".join(pb) if pb else "Rien à signaler.")
    rapport = "\n".join(out) + "\n"
    if a.rapport:
        with open(a.rapport, "w", encoding="utf-8") as f:
            f.write(rapport)
    print(rapport)
    sys.exit(2 if err else 0)


if __name__ == "__main__":
    main()
