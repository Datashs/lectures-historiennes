---
name: verifier-sortie
description: "Vérifier la sortie d'une grille de lecture selon le contrat de grille : format commun, cohérence avec grille.yaml, présence des citations dans le texte et accord avec les ancrages déclarés."
---

# Vérifier la sortie d'une grille

Travailler en français. Cette skill ne lit pas le texte : elle contrôle qu'une lecture déjà produite est ancrée et comparable. Elle sert au noyau `analyse-textes-shs` et à toute collection de grilles qui respecte le contrat (`references/contrat.md`).

## Quand l'utiliser
- Avant toute confrontation de lectures : chaque sortie retenue passe par cette vérification.
- À la fin d'une grille isolée, si l'utilisateur veut une sortie vérifiée.
- Pour mettre une grille d'une autre collection en conformité avec le contrat.

## Entrées
- Le texte analysé, en texte brut (.txt ou .md). Pour un PDF, le convertir avec `pdftotext -layout` en gardant les sauts de page.
- La sortie de la grille au format commun : `export/<grille>-<texte>.json` (voir `references/contrat.md`, section 3). Si la grille n'a produit qu'une note ou un HTML, construire d'abord ce fichier à partir de sa version texte, en reprenant pour chaque objet une citation littérale courte.
- Le fichier `grille.yaml` de la grille, s'il existe (dans le dossier de sa skill).

## Procédure
1. **Fixer la pagination.** Si l'ancrage déclaré est la page et que le texte vient d'un PDF, repérer la page physique où commence la pagination de la publication (première page de l'article) et en déduire le décalage : page publiée = page physique + décalage. Le noter.
2. **Lancer le script** :

   ```bash
   python3 -I "${CLAUDE_PLUGIN_ROOT}/skills/verifier-sortie/scripts/verifier_sortie.py" \
       TEXTE.txt export/<grille>-<texte>.json \
       --grille CHEMIN/grille.yaml --decalage-pages N \
       --rapport export/verification-<grille>-<texte>.md
   ```

   Si `${CLAUDE_PLUGIN_ROOT}` n'est pas substitué (usage hors Claude Code), chercher le script dans le dossier de cette skill. Il n'utilise que la bibliothèque standard de Python, plus PyYAML s'il est présent.
3. **Lire le rapport** :
   - *Erreurs de format* (code de sortie 2) : corriger la sortie (id manquant, type pivot inconnu, relation vers un id absent) et relancer. Ne jamais corriger en supprimant l'objet en cause.
   - *Citation introuvable* : revenir au texte. Si la citation était une paraphrase, la remplacer par les mots exacts ; si le passage n'existe pas, le signaler comme erreur de lecture et retirer l'objet de la confrontation, en le gardant dans la sortie avec la mention « non vérifié ».
   - *Citation approchée* : vérifier à la main ; en général, une différence d'édition, d'OCR ou de typographie.
   - *Écart d'ancrage* : la citation existe mais ailleurs. Distinguer l'erreur de renvoi (corriger l'ancrage) du cas légitime où la citation vient d'un autre endroit que l'affirmation (par exemple une modalisation tirée de la conclusion) ; dans ce cas, le dire dans le rapport.
   - *Plusieurs occurrences* : le script retient celle qui s'accorde avec l'ancrage. Une formule fréquente est une mauvaise citation de contrôle : en choisir une plus distinctive.
4. **Rendre** le rapport et, s'il y a lieu, la sortie corrigée. Dire combien d'objets sont vérifiés, combien sont à revoir, et ce qui a été corrigé.

## Limites
- Le script contrôle que les mots cités existent à l'endroit annoncé, pas que la lecture est juste.
- Les pages ne sont calculables que si le texte garde ses sauts de page ou porte des marques `[p. n]` régulières ; les paragraphes, que si les blocs sont séparés par des lignes vides ou marqués `§n`. Sinon, l'accord des ancrages est « non calculable », ce qui n'est pas une erreur.
- Les notes de bas de page sont rattachées à la page où elles figurent dans le fichier.
