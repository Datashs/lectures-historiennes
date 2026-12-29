# Exemple de référence : Pirenne, « Mahomet et Charlemagne » (1922)

Henri Pirenne (1862-1935), « Mahomet et Charlemagne », *Revue belge de philologie et d'histoire*, t. 1, 1922, p. 77-86. Texte du domaine public, transcrit par Wikisource.

L'article est court (3 120 mots, 16 paragraphes, 4 notes). Il expose la thèse que Pirenne développera dans son livre posthume de 1937 : la rupture entre l'Antiquité et le Moyen Âge ne vient pas des invasions germaniques, mais de l'expansion de l'Islam, qui ferme la Méditerranée et déplace le centre de l'Occident vers le Nord. C'est un **article-programme** : il raconte une histoire et annonce une enquête plus qu'il ne la rapporte. Il se prête donc à la fois à la lecture d'un texte savant et à celle d'une source pour l'histoire de l'historiographie.

## Ce qui a été lancé

Trois grilles, en lecture indépendante, une passe chacune (claude-opus-5-5, 13 décembre 2026), avec un ancrage au paragraphe (`§n`) :

| Grille | Plugin | Objets | Relations | Citations exactes | Ancrage au § déclaré |
|---|---|---|---|---|---|
| Carte argumentative | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 60 | 71 | 60 / 60 | 59 / 60 |
| Carte rhétorique Perelman | `analyse-textes-shs` (grille 0.3.0, identique à la 1.0.0) | 59 | 56 | 58 / 58 (1 objet reconstruit, sans citation) | 57 / 58 |
| Régime de preuve | `preuve-historienne` (grille 0.5.1, identique à la 1.0.0) | 39 | 7 | 39 / 39 | 39 / 39 |

Vérification refaite avec `verifier-sortie` 1.0.0, qui rattache les citations de notes à leur paragraphe d'appel. Les deux écarts restants viennent de la note 1, appelée depuis le titre de l'article et non depuis un paragraphe. Les sorties ont été produites avant la version 1.0.0 et portent encore les anciens numéros de grille et de collection (`gestes-historiens`) ; le contenu des grilles est celui de la 1.0.0. Le régime de preuve livré (1.1.0) ajoute le mode d'inférence « fait réputé acquis », absent de ces relevés.

## Contenu

| Chemin | Contenu |
|---|---|
| `texte/` | texte brut et texte segmenté `[§n | p. X]` (pages de la revue) |
| `sorties-communes/` | les trois sorties au format du contrat de grille (JSON) et l'alignement entre grilles (`alignement-…json`) |
| `verifications/` | rapports de `verifier-sortie` (citations et ancrages) |
| `lectures/` | relevé du régime de preuve rédigé, avec diagnostic |
| `synthese.md` | ce que le croisement des trois lectures fait voir, en deux pages au plus (sortie de machine, non relue) |
| `questions-au-texte.md` | cinq questions au texte tirées des trois lectures, avec leurs paragraphes (sortie de machine, non relue) |
| `visualisations/` | cartes interactives (HTML) : argumentative (deux mises en page), Perelman, régime de preuve |

## Ce que la lecture fait voir

- 82 % des affirmations factuelles (28 sur 34) n'ont pas de trace.
- La preuve est forte là où l'enjeu est faible (dates, règnes, origine des auteurs). Elle manque au point décisif : la continuité économique jusqu'au VIIe siècle et sa rupture au VIIIe ne s'appuient sur aucune trace.
- Limite de la grille révélée par ce texte : les faits de notoriété (dates de règne, de conquête) sont comptés comme affirmations sans trace. La version 1.1.0 du régime de preuve y répond par le mode « fait réputé acquis ».

Une seule passe par grille : ces chiffres sont indicatifs, leur stabilité n'est pas mesurée.

Pour commencer, lire la [`synthese.md`](synthese.md) : deux pages au plus sur ce que le croisement des trois lectures fait voir. Les tensions entre elles sont reprises dans [`questions-au-texte.md`](questions-au-texte.md). Ces deux textes sont des sorties de machine, ni relues ni validées par l'auteur du dépôt.

## Rejouer

Installer les deux plugins, fournir `texte/pirenne-1922-mahomet-charlemagne.seg.txt`, et lancer `confrontation-lectures` avec les grilles carte argumentative, carte Perelman et régime de preuve. Les lectures varieront d'une exécution à l'autre : c'est l'objet du programme.
