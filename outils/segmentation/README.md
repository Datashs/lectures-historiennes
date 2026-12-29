# Découpage en paragraphes : une option

Les grilles ancrent chaque objet dans le texte : à la page quand le texte est paginé, au paragraphe sinon. C'est le fonctionnement par défaut, et il suffit pour une lecture. Pour un ancrage plus fin, et pour comparer des lectures d'une passe à l'autre, on peut d'abord découper le texte en **paragraphes numérotés**, de façon déterministe, avant toute lecture. Chaque segment porte une étiquette :

    [§12 | p. 8] texte du paragraphe…
    [titre | p. 8] intertitre
    [n3 | p. 9] texte de la note 3

Les appels de note restent dans le corps sous la forme `[n3]` quand la source les fournit. La page est celle de la publication quand elle est connue.

Ce découpage n'est pas fait par les plugins. Quand on l'utilise, on donne le fichier `.seg.txt` aux grilles et à `verifier-sortie`, qui lit ces étiquettes (pages, paragraphes, notes rattachées à leur paragraphe d'appel).

| Script | Entrée | Dépendance |
|---|---|---|
| `segmenter.py` | PDF d'article composé (une colonne) : corps, titres et notes repérés par la taille de police | `pymupdf` |
| `segmenter_docx.py` | document Word (.docx) : paragraphes, titres et notes de bas de page | bibliothèque standard |
| `segmenter_wikisource.py` | page Wikisource (rendu HTML), avec la pagination de l'édition d'origine | `beautifulsoup4`, `lxml` |

Exemples :

    python3 -I segmenter.py article.pdf sortie/article
    python3 -I segmenter_docx.py article.docx sortie/article
    curl -A "lecture" "https://fr.wikisource.org/wiki/Mahomet_et_Charlemagne?action=render" -o page.html
    python3 -I segmenter_wikisource.py page.html sortie/pirenne

Les textes de `textes/domaine-public/` ont été produits avec `segmenter_wikisource.py`, sauf Langlois et Seignobos, tiré du Project Gutenberg. Relire la sortie : un PDF mal composé (deux colonnes, notes en petites capitales) peut tromper le découpage.
