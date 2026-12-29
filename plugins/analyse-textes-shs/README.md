# analyse-textes-shs — v1.0.0

Plugin Claude d'analyse de textes savants en sciences humaines et sociales, par Philippe Rygiel (ENS de Lyon, LARHRA). Les grilles sont encore en cours de mise au point : les retours sont bienvenus.

**Architecture.** Ce plugin est le **noyau** : des grilles génériques, valables pour la plupart des textes argumentés (SHS, droit, essais), la confrontation des lectures et l'infrastructure commune. Les grilles propres à un type de texte ou à un régime de preuve vivent dans des **collections** distinctes, qui se branchent sur le noyau en respectant un contrat (`docs/CONTRAT-GRILLE.md`) : des ontologies locales, une infrastructure commune. Première collection : `preuve-historienne` (régime de preuve). Voir `docs/CATALOGUE.md`.

**Statut.** Un outil métier en version alpha, pas une théorie du texte. Il codifie une pratique de lecture : appliquer plusieurs grilles d'analyse à un même texte et diriger l'attention vers là où elles divergent. Le statut, le positionnement, la formalisation (le texte comme réseau multicouche), les limites et certains prolongements possibles sont exposés dans la note de présentation du dépôt : `docs/presentation.md`.

## Utilisation en une phrase

Joindre un article (PDF ou Word) et écrire :

> **Confronte les lectures de cet article.**

La skill `confrontation-lectures` survole le texte, puis demande en une fois (cases à cocher quand l'environnement le permet, sinon en texte) :

- **quelles grilles** lancer, parmi celles du noyau et celles des collections installées, avec un préréglage selon le genre du texte ;
- **sur quels passages** appliquer les cartes ;
- **quelles sorties** produire (note seule, note et visualisations, ou tout avec les lectures complètes) ;
- **quel mode** (indépendant ou simulé, avec la possibilité de varier les modèles d'une grille à l'autre). Le mode indépendant garantit que les sous-agents (avec la famille Claude) ne "voient" pas les autres grilles avant la confrontation finale.

Elle applique ensuite les grilles retenues et rend une note courte : accords, divergences, absences, sous forme de *questions au texte* ancrées dans les pages ou paragraphes. Sans réponse, elle applique le préréglage et le signale en tête de la note.

## Originalité du dispositif

Demander directement à un LLM son avis sur un texte ou d'analyser un texte produit un avis en prose, sans ancrage ni critères déclarés. Ici, chaque élément renvoie à un passage, les grilles sont nommées, l'incertitude et les désaccords restent visibles : le résultat est visualisable, auditable et contestable relation par relation. Cela ne rend pas le modèle plus fiable, mais ses erreurs deviennent repérables, l'écriture des consignes en un format ouvert et transférable permet de ne pas dépendre d'instances d'une seule famille et offre une formalisation qui facilite la comparaison.

## Contenu

| Skill | Rôle |
|---|---|
| `lecture-synthetique-article` | Étape de repérage : note de lecture à grille fixe (thèse, question, actants, architecture argumentative, schèmes, modèles, matériaux, chronologie) et proposition de sectionnement, à corriger avant de lancer les cartes. |
| `carte-argumentative` | Graphe de dépendances (énoncés, relations, garanties de type Toulmin) et diagnostic de solidité, sur une section. |
| `carte-rhetorique-perelman` | Carte rhétorique selon Perelman : auditoire, accords préalables, liaisons, dissociations, diagnostic. |
| `confrontation-lectures` | Repère les grilles disponibles (noyau et collections), demande lesquelles lancer, vérifie leurs sorties, les aligne par ancrage et par type pivot, et rend accords, divergences et absences en questions au texte. |
| `verifier-sortie` | Contrôle qu'une sortie de grille respecte le contrat : format commun, types déclarés, citations présentes dans le texte, accord avec les ancrages (script Python, bibliothèque standard). |

Chaque grille reste utilisable seule (« fais une carte argumentative de l'introduction », etc.). Chacune déclare dans un `grille.yaml` sa question, son domaine de validité et sa traduction vers le vocabulaire pivot.

La skill `regime-de-preuve` vit dans la collection `preuve-historienne` : elle relève d'un régime de preuve propre à l'histoire. La lecture synthétique prépare les cartes ; elle n'entre pas dans la confrontation.

## Installation

**Claude Code** : installer le plugin depuis le dossier ou l'archive, selon la procédure habituelle des plugins (`/plugin`). Les skills apparaissent préfixées `analyse-textes-shs:`.

**Claude (web / bureau)** : importer le fichier `.plugin` si votre compte donne accès aux plugins ; sinon, importer chacun des dossiers de `skills/` comme skill (zipper le dossier lui-même), exécution de code activée.

## Portabilité (à éprouver)

Les skills suivent le standard ouvert [Agent Skills](https://agentskills.io/) : ce sont des dossiers contenant un `SKILL.md`. D'autres agents les lisent, par exemple OpenCode (libre), qui cherche aussi les skills dans `.claude/skills/` et gère les sous-agents, avec des modèles locaux servis par Ollama. Claude Code peut lui-même être branché sur un modèle local par l'API compatible d'Ollama. 

Rien dans l'architecture n'interdit donc un usage local avec un modèle à poids ouverts. **La qualité des lectures faites par ces plugins dans ces conditions n'a pas été établie** : la tâche demande un long contexte (plusieurs dizaines de milliers de tokens par lecture), un usage fiable des outils et une vraie culture argumentative. Retours bienvenus. Des essais sont en cours avec deux modèles ouverts, Gemma et Qwen, par des scripts distincts des plugins ; leurs premiers résultats sont résumés dans la note de présentation.

## Deux modes, à lire avant d'interpréter les résultats

- **Mode indépendant** : quand Claude peut lancer des sous-agents (Claude Code, outil Agent/Task), chaque grille est appliquée par un sous-agent distinct qui ne voit ni les autres grilles ni leurs sorties. C'est le mode à privilégier.
- **Mode simulé** : sinon, les grilles retenues sont appliquées successivement dans le même contexte. La note le signale. Les divergences peuvent alors être des effets de l'exercice plutôt que des tensions du texte.

Même en mode indépendant, les sous-agents partagent le même modèle : les accords peuvent refléter des biais communs. La confrontation propose de varier les modèles d'une grille à l'autre quand plusieurs sont disponibles : c'est le seul moyen d'obtenir une indépendance réelle mais l'accès à ce type d'architecture varie selon les utilisateurs.

La note indique toujours le mode, le modèle et la date. Une même grille ne produit pas la même sortie avec un autre modèle, ni avec le même modèle quelques mois plus tard. La mesure de cette variabilité demeure une question ouverte à ce stade. Pour toute exécution que l'on veut citer, archiver : identifiant du modèle, date, version des skills, sorties complètes.

## Sorties

- la note de confrontation (markdown, ou document partageable dans Claude) ;
- les lectures complètes, en texte (toujours produites, pour la confrontation ; jointes à la note si on le demande) ;
- pour chaque grille, une sortie commune au format JSON (`export/<grille>-<texte>.json`) et son rapport de vérification ;
- un fichier d'alignement de la confrontation (`export/alignement-<texte>.json`) ;
- sur demande, les visualisations HTML interactives des grilles (fichiers autonomes).

Hors de claude.ai, les skills qui prévoient un « document partageable » ou une page publiée écrivent des fichiers (markdown, HTML).

## Exemple

Voir l'exemple de référence du dépôt : Pirenne, « Mahomet et Charlemagne » (1922), `examples/pirenne-1922-mahomet-charlemagne/`. Six autres textes d'historiens figurent dans `examples/`.

## Ce que fait la confrontation, et ce qu'elle ne fait pas

Elle aligne les lectures par ancrage (le passage), pas par étiquette ; elle distingue les *tensions du texte* (le passage autorise deux lectures) des *divergences de grille* (deux vocabulaires découpent la même chose) ; elle a consigne de ne pas fabriquer de désaccords et de ne pas trancher. Elle indique où le jugement doit s'exercer ; elle ne l'exerce pas. La dernière étape invite le lecteur à répondre aux questions au texte, et met à jour la confrontation en conséquence.

L'alignement s'appuie sur des sorties au format commun, vérifiées par script (citations et ancrages), et sur la traduction de chaque grille vers un vocabulaire pivot. Chaque grille garde son vocabulaire propre, mais indique à quels termes communs très simples correspondent ses catégories (énoncé, trace, acteur ; appuie, conteste, précise). Ce petit lexique partagé, qu'on peut appeler vocabulaire pivot, est ce qui permet de rapprocher des lectures faites avec des grilles différentes. L'alignement reste fait par le modèle qui orchestre : il n'est pas encore calculé. La note de présentation décrit la formalisation qui sert d'horizon.

## Précautions

- Une lecture, pas un verdict : les relations, schèmes et garanties sont des interprétations, et les garanties reconstruites plus encore.
- Vérifier les références avant toute citation.
- Réfléchir avant de soumettre un texte non publié dont on n'est pas l'auteur, ne pas soumettre un texte sous droits.

## Licence

CC BY 4.0. Citer : Philippe Rygiel, Lectures historiennes et critique computationnelle : argumentation et administration de la preuve, version 1.0.0, 2026, https://github.com/Datashs/lectures-historiennes.
