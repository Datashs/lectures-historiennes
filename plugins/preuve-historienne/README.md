# preuve-historienne — v1.1.0

Par Philippe Rygiel. Une **collection locale** du noyau `analyse-textes-shs`, pour les textes d'historiens : elle regarde comment l'historien construit sa preuve.

| Skill | Question |
|---|---|
| `regime-de-preuve` | Sur quelles traces repose ce que le texte tient pour établi, et par quelle chaîne de transmission ? |

Pour chaque affirmation factuelle, la grille relève la trace invoquée (liste fixe de types), la chaîne de transmission (production, survie, documentation, mobilisation), le mode d'inférence, la critique pratiquée, l'indépendance des traces, les contre-indices et l'adéquation de la modalisation. Elle conclut par un diagnostic : affirmations sans trace, faits de seconde main, fausses convergences, maillons dans l'ombre, écarts de modalisation, usages de l'e silentio. Elle ne vérifie pas les sources : elle décrit ce que le texte en dit et en fait.


## Place dans l'ensemble

Le noyau (carte argumentative, carte Perelman, avec la lecture synthétique pour le repérage) vaut pour tout texte argumentatif. Le régime de preuve s'y ajoute pour les textes d'historiens ; il n'est pas utile pour les juristes, dont la preuve passe par l'autorité, les traités et les précédents. La grille déclare dans `grille.yaml` sa traduction vers le vocabulaire pivot et produit une sortie commune vérifiable. Avec le noyau installé, la confrontation peut croiser un régime de preuve et une carte argumentative du même texte. Sans lui, la collection fonctionne seule, sans confrontation ni vérification par script.

## Domaine de validité

Articles et chapitres d'histoire fondés sur des sources ; rapports d'expertise historique. Le relevé est pauvre pour les essais, entretiens et synthèses sans appareil de notes, et ce résultat est significatif : voir l'exemple de Pirenne dans le dépôt (`examples/pirenne-1922-mahomet-charlemagne/`), où 82 % des affirmations n'ont pas de trace. La grille vaut aussi pour lire des **sources** de l'histoire de l'historiographie.

## Limites connues

- Depuis la 1.1.0, les faits que l'auteur tient pour acquis de la discipline (dates de règne, de conquête) sont relevés comme « fait réputé acquis », distinct de l'« affirmation nue ». Les relevés produits avec la 1.0.0 ne font pas cette distinction.
- Une lecture, pas un verdict : les qualifications (mode d'inférence, adéquation de la modalisation) sont des jugements de l'analyste.

## Licence

CC BY 4.0. Citer : Philippe Rygiel, *preuve-historienne*, v1.1.0, 2026.
