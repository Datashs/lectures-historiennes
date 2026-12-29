# Guizot, premier essai « Du régime municipal dans l'Empire romain » (1823)

François Guizot (1787-1874), *Essais sur l'histoire de France*, 1823, premier essai « Du régime municipal dans l'Empire romain, au cinquième siècle de l'ère chrétienne, lors de la grande invasion des Germains en Occident » ; texte et pages de la 4e éd., Paris, 1836, p. 1-50. Texte du domaine public ; OCR Internet Archive relu à la main, notes latines recoupées avec l'édition de 1823 (deux références de pages restent incertaines, marquées [?]).

Essai issu d'un cours (≈ 10 000 mots, 151 paragraphes, 67 notes). Le despotisme impérial a détruit la classe moyenne par le régime municipal, c'est pourquoi il n'y avait plus de nation à l'arrivée des Barbares.

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 14 décembre 2026), avec un ancrage au paragraphe (`§n`), puis un alignement entre grilles :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 59 | 64 | 59 / 59 | 59 / 59 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 45 | 43 | 45 / 45 | 45 / 45 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 85 | 66 | 85 / 85 | 81 / 81 |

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

- La thèse est posée au §7 avant toute preuve, sur un double argument e silentio (la nation « muette »), et dite démontrée au §126.
- Le tableau « du Ve siècle » est fait de lois des IIe-VIe siècles non datées (Digeste, Code Théodosien, Code de Justinien), citées souvent par deux recueils modernes (Roth, 1801 ; Théorie des lois politiques de la France, 1792) ; la norme y vaut condition vécue.
- La Novelle 46 de Léon le Philosophe (Orient, IXe siècle) sert d'aveu final pour l'Occident du Ve.
- Aucune critique de date, de texte ou de témoin ; la critique porte sur les catégories de l'historien (« ce que nous appelons aujourd'hui municipaux ») et sur ce que les lois livrent sans le vouloir.

Une seule passe par grille : ces relevés sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : deux pages au plus sur ce que le croisement des trois lectures fait voir. Les tensions entre elles sont reprises dans [`questions-au-texte.md`](questions-au-texte.md). Ces deux textes sont des sorties de machine, ni relues ni validées par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir le texte segmenté de `texte/`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
