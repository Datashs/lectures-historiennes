# Pirenne, « L'Instruction des marchands au Moyen Âge » (1929)

Henri Pirenne (1862-1935), « L'Instruction des marchands au Moyen Âge », *Annales d'histoire économique et sociale*, t. 1, 1929, p. 13-28 (premier numéro). Texte du domaine public, transcrit par Wikisource ; une note de la transcription restée dans le corps est signalée entre crochets.

Article d'enquête (≈ 6 400 mots, 36 paragraphes, 37 notes) : les marchands laïques savaient lire et écrire dès le haut Moyen Âge.

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 13 décembre 2026), avec un ancrage au paragraphe (`§n`), puis un alignement entre grilles :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 60 | 72 | 60 / 60 | 60 / 60 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 43 | 44 | 43 / 43 | 43 / 43 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 113 | 87 | 113 / 113 | 113 / 113 |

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

- Deux régimes de preuve : l'autocitation (Mahomet et Charlemagne) pour les §3-13, les chartes citées en latin pour les §17-35.
- La thèse la plus forte (« prouve jusqu'à l'évidence ») est la moins prouvée.
- Écarts entre notes et corps, et incohérences internes (1228 / 1225 ; VIIIe siècle / « vers le VIIe siècle »).

Une seule passe par grille : ces relevés sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : deux pages au plus sur ce que le croisement des trois lectures fait voir. Les tensions entre elles sont reprises dans [`questions-au-texte.md`](questions-au-texte.md). Ces deux textes sont des sorties de machine, ni relues ni validées par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir le texte segmenté de `texte/`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
