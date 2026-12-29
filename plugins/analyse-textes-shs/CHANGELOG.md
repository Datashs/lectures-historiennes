# Journal des versions

## 1.0.0 — 29 décembre 2026
- Première version publiée, reprise de la 0.3.1. Versions de grille passées à 1.0.0. La lecture synthétique propose désormais un sectionnement du texte ; elle précède les cartes et sort de la confrontation.
- `verifier-sortie` : lit les textes segmentés `[§n | p. X]` (pages et paragraphes) et rattache une citation tirée d'une note `[nN]` au paragraphe où la note est appelée.
- Le régime de preuve est fourni par la collection `preuve-historienne` ; le catalogue, le contrat et la confrontation la nomment.
- L'exemple `forgotten-congress` et la note de présentation v0.2 quittent le plugin ; une nouvelle note de présentation figure dans le dépôt (`docs/presentation.md`).

## 0.3.1 — 11 décembre 2026
- Contrat de grille : le sens des relations est explicité (`de` = ce qui appuie, conteste, précise, désamorce ou dépend ; `vers` = ce qui est visé). Dans l'exemple, le type local `repose_sur`, qui se lisait à rebours de la flèche, devient `atteste`. Même correction dans la copie du contrat de `verifier-sortie`.
- Nouveau document de référence pour la suite : `docs/GUIDE-METHODOLOGIQUE-v2.md` (décisions, exigences et ordre de travail du programme de recherche ; ne modifie pas le comportement des skills).

## 0.3.0 — 7 décembre 2026
- Le plugin devient un **noyau** : grilles génériques, confrontation, infrastructure commune. Les grilles propres à un type de texte vivent dans des collections distinctes.
- Nouveau : `docs/CONTRAT-GRILLE.md` (déclaration `grille.yaml`, vocabulaire pivot, sortie commune JSON, vérification) et `docs/CATALOGUE.md`.
- Nouvelle skill `verifier-sortie`, avec un script qui contrôle le format, les types déclarés, la présence des citations dans le texte et l'accord avec les ancrages.
- `confrontation-lectures` : repère les grilles des collections installées, vérifie les sorties avant de les aligner, aligne par ancrage et par type pivot, écrit un fichier d'alignement.
- Les trois grilles du noyau déclarent leur `grille.yaml` et produisent une sortie commune.
- `regime-de-preuve` et son exemple (Richer) passent dans la collection `gestes-historiens` (v0.5.0).

## 0.2.0 — 6 décembre 2026
- Nouvelle skill `regime-de-preuve`, avec graphe de la preuve.
- Interface de choix des grilles dans `confrontation-lectures`.
- Note de présentation (`docs/note-presentation.pdf`).

## 0.1.1 — 3 décembre 2026
- Première version diffusée : lecture synthétique, carte argumentative, carte Perelman, confrontation.
