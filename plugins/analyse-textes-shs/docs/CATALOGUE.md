# Catalogue des grilles

Grilles connues qui respectent le contrat de grille (version 1). Chaque collection est un plugin distinct, installable séparément ; la confrontation repère les grilles installées par leur fichier `grille.yaml`.

| Grille | Collection | Question | Domaine de validité | Portée |
|---|---|---|---|---|
| `lecture-synthetique-article` | analyse-textes-shs (noyau) | Que soutient l'article, et comment le découper pour le cartographier ? (repérage, hors confrontation) | articles et chapitres de SHS | texte entier |
| `carte-argumentative` | analyse-textes-shs (noyau) | Les énoncés sont-ils étayés, par quelles règles de passage ? | textes argumentés : SHS, droit, rapports, essais | passages |
| `carte-rhetorique-perelman` | analyse-textes-shs (noyau) | Comment le texte cherche-t-il l'adhésion de son auditoire ? | tout texte qui vise à persuader | passages |
| `regime-de-preuve` | preuve-historienne | Sur quelles traces repose ce que le texte tient pour établi ? | histoire fondée sur des sources ; pauvre pour essais et entretiens | texte entier |

## Collections envisagées

Ce sont des pistes, pas des engagements :

- **stratigraphie de la critique**, dans `preuve-historienne` : couches datées des actes critiques que l'historien exerce sur ses traces ; grille encore à l'essai, non livrée.
- **gestes herméneutiques** sur les textes anciens (référent, attestation, usage d'une source, débat, dépendances interprétatives) : prévus pour une version ultérieure.

Les textes juridiques se lisent avec le noyau seul : la preuve y passe par l'autorité, les traités et les précédents, que la carte argumentative et la carte Perelman saisissent déjà.

## Ajouter une grille

1. Écrire la skill dans sa collection, avec une sortie commune (`export/<grille>-<texte>.json`).
2. Placer à côté de son `SKILL.md` un `grille.yaml` conforme au contrat, rubrique `non_projetable` comprise.
3. Tester la sortie sur un texte avec `verifier-sortie`.
4. Ajouter une ligne à ce catalogue.
