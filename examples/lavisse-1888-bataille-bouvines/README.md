# Lavisse, « La Bataille de Bouvines » (1888)

Ernest Lavisse (1842-1922), « La Bataille de Bouvines », *Journal des débats*, 13 et 16 décembre 1888 (tiré à part, p. 5-61). Texte du domaine public, transcrit par Wikisource.

Récit commémoratif (≈ 5 700 mots, 89 paragraphes courts, 4 notes), tiré des chroniqueurs du XIIIe siècle, Guillaume le Breton surtout.

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 13 décembre 2026), avec un ancrage au paragraphe (`§n`), puis un alignement entre grilles :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 64 | 67 | 64 / 64 | 64 / 64 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 55 | 55 | 55 / 55 | 55 / 55 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 74 | 49 | 74 / 74 | 74 / 74 |

Vérification avec `verifier-sortie`. Le détail est dans `verifications/`. Les sorties portent encore les anciens numéros de grille et de collection (`gestes-historiens` pour le régime de preuve) ; le contenu des grilles est celui de la 1.0.0. Le régime de preuve livré (1.1.0) ajoute le mode d'inférence « fait réputé acquis », absent de ces relevés.

## Contenu

| Chemin | Contenu |
|---|---|
| `texte/` | texte brut et texte segmenté `[§n | p. X]` |
| `sorties-communes/` | les trois sorties au format du contrat de grille (JSON) et l'alignement entre grilles (`alignement-…json`) |
| `verifications/` | rapports de `verifier-sortie` (citations et ancrages) |
| `lectures/` | relevé du régime de preuve rédigé, avec diagnostic |
| `synthese.md` | ce que le croisement des trois lectures fait voir, en deux pages au plus (texte de la note de présentation) |
| `questions-au-texte.md` | cinq questions au texte tirées des trois lectures, avec leurs paragraphes (sortie de machine, non relue) |
| `visualisations/` | cartes interactives (HTML) : argumentative (deux mises en page), Perelman, régime de preuve |

## Ce que la lecture fait voir

- Guillaume le Breton porte plus de preuve que toutes les autres traces réunies ; une source tactique moderne (Delpech), nommée au §3, n'est pas citée aux passages qu'elle nourrit.
- Une règle d'anti-anachronisme est posée (§13) puis violée (Albion, Belgique, Lorraine).
- Lavisse lit Suger en témoin malgré lui (§15), bien avant la formalisation de cette couche de critique.

Une seule passe par grille : ces relevés sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : c'est le passage de la note de présentation consacré à ce texte. Les tensions entre les trois lectures sont reprises dans [`questions-au-texte.md`](questions-au-texte.md), sortie de machine ni relue ni validée par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir le texte segmenté de `texte/`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
