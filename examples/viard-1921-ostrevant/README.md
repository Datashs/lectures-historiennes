# Viard, « L'Ostrevant » (1921)

Jules Viard (1862-1939), « L'Ostrevant. Enquête au sujet de la frontière française sous Philippe VI de Valois », *Bibliothèque de l'École des chartes*, t. 82, 1921, p. 316-329. Texte du domaine public, transcrit par Wikisource.

Enquête d'archives et édition (≈ 3 800 mots de l'auteur et 79 notes ; un mémoire du XIVe siècle édité aux §15-34, traité comme une trace).

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 13 décembre 2026), avec un ancrage au paragraphe (`§n`), puis un alignement entre grilles :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 38 | 43 | 38 / 38 | 38 / 38 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 30 | 30 | 30 / 30 | 30 / 30 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 70 | 55 | 70 / 70 | 68 / 70 |

Vérification avec `verifier-sortie`. Le détail est dans `verifications/`. Les sorties portent encore les anciens numéros de grille et de collection (`gestes-historiens` pour le régime de preuve) ; le contenu des grilles est celui de la 1.0.0. Le régime de preuve livré (1.1.0) ajoute le mode d'inférence « fait réputé acquis », absent de ces relevés.

## Contenu

| Chemin | Contenu |
|---|---|
| `texte/` | texte brut et texte segmenté `[§n | p. X]` |
| `sorties-communes/` | les trois sorties au format du contrat de grille (JSON) et l'alignement entre grilles (`alignement-…json`) |
| `verifications/` | rapports de `verifier-sortie` (citations et ancrages) |
| `lectures/` | relevé du régime de preuve rédigé, avec diagnostic |
| `synthese.md` | ce que le croisement des trois lectures fait voir, en deux pages au plus (sortie de machine, non relue) |
| `questions-au-texte.md` | cinq questions au texte tirées des trois lectures, avec leurs paragraphes (sortie de machine, non relue) |
| `visualisations/` | cartes interactives (HTML) : argumentative (deux mises en page), Perelman, régime de preuve |

## Ce que la lecture fait voir

- C'est le texte le mieux appuyé du corpus : peu d'affirmations sans trace, une seule modalisation trop forte parmi les affirmations centrales.
- La critique se concentre dans l'apparat : elle affaiblit le rattachement de 870 posé dans l'introduction, sans que l'introduction soit révisée.
- Seule série d'actes constituée par l'auteur dans le corpus.

Une seule passe par grille : ces relevés sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : deux pages au plus sur ce que le croisement des trois lectures fait voir. Les tensions entre elles sont reprises dans [`questions-au-texte.md`](questions-au-texte.md). Ces deux textes sont des sorties de machine, ni relues ni validées par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir le texte segmenté de `texte/`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
