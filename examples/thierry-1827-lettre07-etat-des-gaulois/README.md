# Augustin Thierry, lettre VII « Sur l'état des Gaulois après la conquête » (1827)

Augustin Thierry (1795-1856), *Lettres sur l'histoire de France*, lettre VII « Sur l'état des Gaulois après la conquête » (1827 ; éd. définitive, Paris, Garnier, 1866, p. 100-115). Texte du domaine public, Project Gutenberg n° 70676 (pagination de l'édition 1866).

Lettre (≈ 3 300 mots, 23 paragraphes, 27 notes). Thierry cite la loi salique, la dit « lettre morte », puis raconte d'après Grégoire de Tours et les Vies de saints l'expédition franque de 532 en Auvergne.

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 14 décembre 2026), avec un ancrage au paragraphe (`§n`), puis un alignement entre grilles :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 37 | 45 | 37 / 37 | 37 / 37 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 29 | 29 | 29 / 29 | 29 / 29 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 57 | 55 | 57 / 57 | 56 / 57 |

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

- La loi est citée exactement puis restreinte (« Le texte des lois est une lettre morte », §6) ; l'analogie avec la Grèce sous les Turcs sert de règle de méthode (§7).
- Un épisode (Auvergne, 532, guerre entre rois francs) est généralisé à la condition des vaincus (thèse reconstruite).
- « Les seuls documents » (§23) est démenti par l'usage de l'Histoire des Francs ; deux recoupements ne sont pas indépendants.
- La critique pratique déjà le sens des mots (« sénateur », n. 26) et la lecture des Vies de saints malgré leur intention (§23) ; la critique du témoin ne vise que le merveilleux.

Une seule passe par grille : ces relevés sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : deux pages au plus sur ce que le croisement des trois lectures fait voir. Les tensions entre elles sont reprises dans [`questions-au-texte.md`](questions-au-texte.md). Ces deux textes sont des sorties de machine, ni relues ni validées par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir le texte segmenté de `texte/`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
