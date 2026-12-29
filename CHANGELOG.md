# Journal des versions du dépôt

Chaque plugin a son propre journal (`plugins/*/CHANGELOG.md`).

## 1.0.0 — 29 décembre 2026

Première version publiée, sous le titre *Lectures historiennes et critique computationnelle : argumentation et administration de la preuve*.

- **Plugins** : `analyse-textes-shs` 1.0.0 (noyau, issu de la 0.3.1) et `preuve-historienne` 1.1.0 (nouvelle collection, qui reprend la skill `regime-de-preuve` de `gestes-historiens` 0.5.1 et lui ajoute le mode d'inférence « fait réputé acquis »). La lecture synthétique propose désormais un sectionnement du texte et sort de la confrontation. Les deux cartes sont inchangées.
- **Hors de cette version** : la stratigraphie de la critique, encore expérimentale ; les métriques ; les gestes herméneutiques sur les textes anciens (prototype `gestes-historiens`), réservés à une version ultérieure.
- **Exemple de référence** : Pirenne, « Mahomet et Charlemagne » (1922), domaine public, trois grilles ancrées au paragraphe, vérifications, alignement, visualisations. Six autres textes d'historiens, de 1823 à 1929, lus avec les mêmes grilles.
- **Textes** : `textes/domaine-public/`, six textes découpés en paragraphes (juristes internationalistes et historiens, 1872-1922).
- **Outils** : `outils/segmentation/`, découpage déterministe en paragraphes (PDF, Word, Wikisource), en option. L'ancrage par défaut des grilles reste inchangé (page, repli sur le paragraphe).
- **Vérification** : `verifier-sortie` lit les textes segmentés et rattache les citations de notes à leur paragraphe d'appel.
- **Documentation** : note de présentation (`docs/presentation.md`) et schéma du graphe (`docs/schema-graphe.svg`).
- **Retirés** : exemples sur des textes sous droits ou non publiés (article du *Journal of Migration History*, « The forgotten congress », Richer), notes de chantier (diplomatique assistée, gestes d'Antoine Prost).

## Filiation (versions de travail, non publiées)

- 10 décembre 2026 : dépôt initial, *Lecture critique et herméneutique computationnelle*, avec `analyse-textes-shs` 0.3.0 et `gestes-historiens` 0.5.0.
- 11 décembre 2026 : `analyse-textes-shs` 0.3.1 et `gestes-historiens` 0.5.1 (sens des relations explicité, `repose_sur` devient `atteste`).
