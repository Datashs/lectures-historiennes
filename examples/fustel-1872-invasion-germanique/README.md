# Fustel de Coulanges, « L'invasion germanique au Ve siècle » (1872)

Numa Denis Fustel de Coulanges (1830-1889), « L'Invasion germanique au Ve siècle, son caractère et ses effets », *Revue des Deux Mondes*, 1872, t. 99, p. 241-268. Texte du domaine public, transcrit par Wikisource (pages de la revue).

Article de revue (≈ 12 300 mots, 61 paragraphes, 9 notes). Fustel y soutient que l'établissement des Germains en Gaule ne fut ni une invasion ni une conquête, et que le régime féodal a son germe dans l'Empire. Il écrit en 1872 contre l'historiographie de la conquête (Boulainvilliers, Augustin Thierry).

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 13 décembre 2026), avec un ancrage au paragraphe (`§n`), puis un alignement entre grilles :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 92 | 100 | 92 / 92 | 92 / 92 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 74 | 69 | 74 / 74 | 74 / 74 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 133 | 95 | 133 / 133 | 133 / 133 |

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

- La preuve porte autant sur l'historiographie que sur l'objet : la thèse « ni invasion ni conquête » s'appuie sur la datation de l'opinion adverse (née au XVIIe siècle) autant que sur les chroniqueurs.
- Neuf arguments e silentio, dont trois portent des thèses (le silence des chroniqueurs sur une conquête, §2 ; sur une spoliation, §40) ; la condition de validité est formulée une fois, non examinée.
- La critique du témoin est dense : Salvien disqualifié comme déclamateur (§27), Grégoire de Tours traité en témoin de seconde main et confronté aux fastes consulaires (§32).
- Les textes normatifs (lois germaniques) n'ont pas de catégorie propre dans le régime de preuve.

Une seule passe par grille : ces relevés sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : deux pages au plus sur ce que le croisement des trois lectures fait voir. Les tensions entre elles sont reprises dans [`questions-au-texte.md`](questions-au-texte.md). Ces deux textes sont des sorties de machine, ni relues ni validées par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir le texte segmenté de `texte/`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
