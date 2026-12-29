# Lectures historiennes et critique computationnelle

*Argumentation et administration de la preuve.*

Version 1.0.0 (décembre 2026). Philippe Rygiel, ENS de Lyon, LARHRA.

Ce dépôt réunit des outils de lecture des textes savants, sous forme de plugins pour Claude. Ils facilitent la description des stratégies argumentatives repérables à la lecture d'un texte, ainsi que des stratégies rhétoriques à l'œuvre et, pour les textes d'historiens, de la façon dont l'historien construit sa preuve. Ils ne produisent pas une lecture de plus : ils appliquent des grilles explicites, ancrent chaque constat dans le texte, vérifient ces ancrages, et font de la confrontation entre lectures une liste de questions au texte. La machine relève, confronte, vérifie, annote, mais n'interprète pas. La démarche, ses fondements et ses limites sont exposés dans la [note de présentation](docs/presentation.md), également disponible en [PDF](docs/presentation.pdf).

Le projet est né de la rédaction d'un article : Philippe Rygiel, « L'histoire au révélateur de l'intelligence artificielle. Ce que les grands modèles de langue font aux pratiques historiennes », prépublication, Zenodo, 29 juin 2026, <https://doi.org/10.5281/zenodo.21035997>.

> **Références de la grille « régime de preuve »**
>
> La grille ne propose pas de théorie nouvelle de la preuve historique. Elle traduit en catégories de relevé une tradition de réflexion sur le métier. La typologie des traces, et notamment la distinction entre témoignages volontaires et involontaires, vient de Marc Bloch. La critique externe et interne, le recoupement et l'argument du silence reprennent la méthode exposée par Langlois et Seignobos. L'indice comme mode d'inférence renvoie au paradigme indiciaire décrit par Carlo Ginzburg. L'inférence sérielle ou quantitative renvoie à François Simiand, qui fait de la statistique l'équivalent de l'expérimentation pour les sciences sociales. La chaîne de transmission, du témoignage à l'archive puis à la preuve documentaire, suit l'analyse de Paul Ricœur. La place faite à l'analogie, à la vraisemblance et à la modalisation doit à Antoine Prost. L'attention aux renvois à l'historiographie doit à Michel de Certeau et à son analyse de la citation comme instrument d'accréditation. Le relevé des contre-indices et l'évaluation de l'incertitude cumulée le long des chaînes d'hypothèses sont propres à la grille.
>
> - Bloch, Marc, *Apologie pour l'histoire ou Métier d'historien*, Paris, Armand Colin, 1949.
> - Certeau, Michel de, *L'écriture de l'histoire*, Paris, Gallimard, 1975.
> - Ginzburg, Carlo, « Signes, traces, pistes : racines d'un paradigme de l'indice », *Le Débat*, n° 6, novembre 1980, p. 3-44 (dernière version de « Spie. Radici di un paradigma indiziario », dans *Crisi della ragione*, Turin, Einaudi, 1979, p. 57-106).
> - Langlois, Charles-Victor, et Seignobos, Charles, *Introduction aux études historiques*, Paris, Hachette, 1898.
> - Prost, Antoine, *Douze leçons sur l'histoire*, Paris, Seuil, 1996.
> - Ricœur, Paul, *La mémoire, l'histoire, l'oubli*, Paris, Seuil, 2000.
> - Simiand, François, *Statistique et expérience : remarques de méthode*, Paris, Librairie des sciences politiques et sociales, Marcel Rivière, 1922.

Les outils lisent la production scientifique, mais aussi des **sources** : la doctrine des juristes internationalistes du XIXe siècle pour l'histoire du droit, les articles des revues historiques pour l'histoire des sciences humaines.

## Architecture : un noyau, une collection locale

```mermaid
flowchart TB
  S["Texte : pages, ou paragraphes numérotés [§n | p. X] en option"]
  subgraph N["Noyau · analyse-textes-shs 1.0.0 · tout texte argumentatif"]
    G["Grilles<br/>carte argumentative · carte Perelman"]
    L["Repérage<br/>lecture synthétique · sections à cartographier"]
    C["Confrontation<br/>choix des grilles · alignement · questions au texte"]
    I["Infrastructure<br/>contrat de grille · vocabulaire pivot · vérification"]
  end
  subgraph H["Collection · preuve-historienne 1.1.0 · textes d'historiens"]
    P["Régime de preuve<br/>traces · transmission · inférence · critique · modalisation"]
  end
  S --> N
  S --> H
  H -- "grille.yaml + sortie commune" --> N
```

| Plugin | Rôle | Version |
|---|---|---|
| [`plugins/analyse-textes-shs`](plugins/analyse-textes-shs/README.md) | Noyau, pour tout texte argumentatif (histoire, SHS, droit, essais) : carte argumentative, carte rhétorique selon Perelman, lecture synthétique, confrontation des lectures, vérification des sorties, contrat de grille | 1.0.0 |
| [`plugins/preuve-historienne`](plugins/preuve-historienne/README.md) | Collection locale pour les textes d'historiens : régime de preuve | 1.1.0 |

Principe : **un noyau pour tous les textes argumentatifs, des ontologies locales pour les domaines.** Un texte juridique se lit avec le noyau seul ; un texte d'historien reçoit en plus le régime de preuve. Chaque grille garde ses objets et ses critères ; elle déclare son domaine de validité et traduit ses types vers un vocabulaire pivot pauvre, ce qui permet de la confronter aux autres. Voir le [contrat de grille](plugins/analyse-textes-shs/docs/CONTRAT-GRILLE.md) et le [catalogue](plugins/analyse-textes-shs/docs/CATALOGUE.md).

La lecture synthétique sert au repérage : elle balaie le texte et propose les sections à cartographier. Elle n'entre pas dans la confrontation.

![Schéma du graphe](docs/schema-graphe.png)

*Chaque grille produit une couche d'objets typés, ancrés dans les mêmes paragraphes ; les couches ne communiquent que par ces ancrages et un vocabulaire pivot. Détail : [note de présentation](docs/presentation.md).*

## Exemple de référence : Pirenne, « Mahomet et Charlemagne » (1922)

Carte argumentative, carte rhétorique Perelman et régime de preuve, ancrés au paragraphe, avec vérifications, alignement et visualisations ([`examples/pirenne-1922-mahomet-charlemagne/`](examples/pirenne-1922-mahomet-charlemagne/README.md)). La preuve est forte là où l'enjeu est faible (dates, règnes) ; elle manque au point décisif, la rupture économique.

## Six autres exemples, de 1823 à 1929

Tous du domaine public, lus avec les deux cartes du noyau et le régime de preuve :

| Dossier | Texte |
|---|---|
| [`guizot-1823-essai1-regime-municipal/`](examples/guizot-1823-essai1-regime-municipal/README.md) | Guizot, premier des *Essais sur l'histoire de France* (1823) |
| [`thierry-1827-lettre07-etat-des-gaulois/`](examples/thierry-1827-lettre07-etat-des-gaulois/README.md) | Thierry, *Lettres sur l'histoire de France*, lettre VII (1827) |
| [`fustel-1872-invasion-germanique/`](examples/fustel-1872-invasion-germanique/README.md) | Fustel de Coulanges, « L'invasion germanique au Ve siècle » (1872) |
| [`lavisse-1888-bataille-bouvines/`](examples/lavisse-1888-bataille-bouvines/README.md) | Lavisse, « La Bataille de Bouvines » (1888), l'exemple commenté dans la note de présentation |
| [`viard-1921-ostrevant/`](examples/viard-1921-ostrevant/README.md) | Viard, « L'Ostrevant » (1921) |
| [`pirenne-1929-instruction-marchands/`](examples/pirenne-1929-instruction-marchands/README.md) | Pirenne, « L'Instruction des marchands au Moyen Âge » (1929) |

## Ce que contient le dépôt

| Chemin | Contenu |
|---|---|
| `plugins/` | les deux plugins, avec leurs skills et leur documentation |
| `examples/` | l'exemple de référence (Pirenne 1922) et six autres textes d'historiens, chacun avec une synthèse et des questions au texte, sorties de machine signalées comme telles |
| `textes/domaine-public/` | textes prêts à lire, découpés en paragraphes : juristes internationalistes (Le Berquier) et historiens (Fustel de Coulanges, Pirenne, Bloch, Langlois et Seignobos) |
| `outils/segmentation/` | découpage déterministe en paragraphes numérotés (PDF, Word, Wikisource), facultatif : utile pour un ancrage fin |
| `docs/presentation.md`, `docs/presentation.pdf` | note de présentation : intuition de départ, architecture, exemple commenté, positionnement, formalisation, limites, horizons |
| `docs/schema-graphe.svg` | schéma du graphe (couches, ancrages, alignement), avec sa version PNG et le script qui le produit |
| `scripts/build.sh` | validation et empaquetage des plugins |

## Utilisation

1. Fournir le texte (PDF ou texte). Les grilles ancrent à la page quand le texte est paginé, au paragraphe sinon.
2. En option, pour un ancrage plus fin, découper d'abord le texte en paragraphes numérotés (`outils/segmentation/`), ou partir d'un texte de `textes/domaine-public/`.
3. Si le texte dépasse 5 000 mots environ, commencer par une lecture synthétique : elle propose un découpage en sections, à corriger avant de lancer les cartes.
4. Lancer une grille seule (« fais une carte argumentative de ce texte ») ou la confrontation (`analyse-textes-shs:confrontation-lectures`), qui demande quelles grilles lancer.
5. Vérifier les sorties avec `verifier-sortie` : chaque citation doit se trouver dans le texte, à la page ou au paragraphe annoncés.

## Installation

Dans Claude Code :

    /plugin marketplace add Datashs/lectures-historiennes
    /plugin install analyse-textes-shs@lecture-historienne
    /plugin install preuve-historienne@lecture-historienne

En local, depuis une copie du dépôt : `claude --plugin-dir plugins/analyse-textes-shs --plugin-dir plugins/preuve-historienne`.

Dans Claude (web, bureau) : produire les fichiers `.plugin` avec `scripts/build.sh` et les importer.

Les skills suivent le format ouvert des *Agent Skills* (un dossier, un fichier `SKILL.md`) ; elles peuvent être reprises par d'autres environnements qui le lisent.

## Statut

Version 1.0.0, en français. Les deux cartes ont été essayées sur une vingtaine de textes d'historiens, de juristes et d'essayistes, le régime de preuve sur vingt-sept textes d'historiens. Les premiers essais de stabilité sont encourageants, mais nullement décisifs ; la comparaison avec des lecteurs experts reste à faire. Cette version ne livre aucune métrique. Les limites sont détaillées dans la [note de présentation](docs/presentation.md).

Une version ultérieure ajoutera des gestes herméneutiques pour les textes anciens (référent, attestation, usage d'une source, débat, dépendances interprétatives), aujourd'hui à l'état de prototype hors du dépôt.

## Licence et citation

CC BY 4.0. Pour citer la version 1.0.0 :

> Philippe Rygiel, *Lectures historiennes et critique computationnelle : argumentation et administration de la preuve*, version 1.0.0, Zenodo, 29 décembre 2026, <https://doi.org/10.5281/zenodo.25748724>.

Voir aussi `CITATION.cff`.
