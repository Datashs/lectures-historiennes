---
name: "confrontation-lectures"
description: "Croiser deux à quatre lectures d'un texte de SHS, choisies par l'utilisateur parmi les grilles du noyau (carte argumentative, carte rhétorique Perelman) et celles des collections installées qui respectent le contrat de grille (par exemple régime de preuve), et rendre accords, divergences et absences en questions au texte."
---

# Confrontation des lectures

Travailler en français. Cette skill ne produit pas une analyse supplémentaire : elle confronte deux à quatre lectures d'un même texte, choisies par l'utilisateur, et rend ce que la confrontation fait apparaître. Le produit central est une courte liste de **questions au texte**, chacune ancrée dans les pages. Ne jamais lisser les désaccords en synthèse, ne jamais trancher à la place du lecteur.

Travailler à partir du texte fourni seulement ; ne rien ajouter de mémoire sur l'auteur ou le sujet. Paraphraser ; citer seulement quand la formulation exacte compte, en citation courte.

Principe : **des ontologies locales, une infrastructure commune.** Chaque grille garde ses objets et ses critères ; la confrontation ne compare que ce que les grilles projettent sur le vocabulaire pivot et sur les segments du texte (`docs/CONTRAT-GRILLE.md`).

## Avant tout : repérer les grilles et régler la confrontation

**Repérer les grilles disponibles.**
- Grilles du noyau : `carte-argumentative`, `carte-rhetorique-perelman`. La skill `lecture-synthetique-article` a un `grille.yaml`, mais elle sert au repérage : ne pas la proposer parmi les grilles à croiser.
- Grilles des collections installées : toute skill dont le dossier contient un fichier `grille.yaml` (contrat 1). Les chercher dans les dossiers des plugins installés (par exemple `find ~/.claude/plugins -name grille.yaml`), et à défaut d'accès aux fichiers, se fier aux noms de skills présents dans la session et au catalogue `docs/CATALOGUE.md`. Lire pour chacune `question`, `domaine` et `portee`.
- Une grille sans `grille.yaml` peut quand même être utilisée, en mode dégradé : le dire, et construire sa sortie commune à partir de sa version texte.

Si le texte dépasse 5 000 mots environ, proposer d'abord une lecture synthétique (`lecture-synthetique-article`), qui découpe le texte en sections fonctionnelles. Une fois ce découpage corrigé par l'utilisateur, s'en servir pour proposer les passages (question 2). S'il existe déjà une lecture synthétique du texte, la reprendre sans la refaire.

Faire un survol rapide (titre, résumé, intertitres, conclusion) pour repérer le genre et les passages porteurs. Puis poser à l'utilisateur, **en une seule fois**, les quatre questions suivantes. Utiliser un outil de questions à choix (cases cliquables, par exemple AskUserQuestion) s'il est disponible ; sinon, les poser en texte, numérotées, avec la valeur par défaut entre crochets. Ne pas poser d'autres questions ensuite, sauf blocage.

1. **Grilles** (choix multiple, au moins deux) : les grilles disponibles, chacune avec sa question en quelques mots. Signaler celles dont le `domaine` exclut le genre repéré ou le rend pauvre. Proposer un préréglage :
   - article d'histoire fondé sur des sources → argumentative, Perelman, et `regime-de-preuve` si la collection `preuve-historienne` est installée ;
   - essai, entretien, synthèse, texte théorique → argumentative et Perelman ;
   - texte juridique ou décision motivée → argumentative et Perelman ;
   - relecture rapide d'un manuscrit → argumentative, plus la grille de preuve propre au domaine si elle existe ; sinon, la carte argumentative seule, sans confrontation.
2. **Passages** pour les grilles dont la `portee` est `passages` : proposer les passages porteurs repérés (introduction, conclusion, sections où la thèse se joue), avec leurs ancrages ; l'utilisateur peut en retirer ou en indiquer d'autres. Les grilles de portée `texte_entier` portent sur tout le texte, sauf indication contraire.
3. **Sorties** : note de confrontation seule ; note et visualisations des grilles ; note, visualisations et lectures complètes en annexe.
4. **Mode** : indépendant (sous-agents, recommandé si disponible) ou simulé. Si plusieurs modèles sont disponibles, proposer de les varier d'une grille à l'autre.

Si personne ne répond (exécution planifiée, utilisateur absent), appliquer le préréglage du genre repéré, les passages proposés, la note avec visualisations et le mode indépendant s'il est disponible, et l'écrire en tête de la note.

Si l'utilisateur ne retient qu'une grille, ne pas confronter : lancer la skill correspondante seule et le dire.

## 0. Préparer
- Lire le texte intégral avant toute analyse.
- Fixer le système d'ancrage : pagination de la publication si elle figure dans le document, sinon numéros de paragraphes. Tous les éléments produits ensuite renvoient à ces ancrages. Si le texte vient d'un PDF, garder une version texte avec ses sauts de page pour la vérification.

## 1. Produire les lectures retenues
Charger chaque grille retenue avec l'outil de skills. Les skills de plugins apparaissent préfixées du nom du plugin (par exemple `analyse-textes-shs:carte-argumentative`, `preuve-historienne:regime-de-preuve`). Chaque lecture produit ses sorties propres **et** sa sortie commune `export/<grille>-<texte>.json`.

Deux modes, à indiquer en tête de la note :
- **Mode indépendant** (à préférer quand un outil de sous-agents est disponible) : confier chaque lecture à un sous-agent distinct qui reçoit le texte et une seule grille, sans voir les autres lectures. Lui demander d'écrire ses fichiers (sortie commune, version texte, visualisation HTML autonome si demandée) sans les publier ni créer de document partagé. Si possible, varier les modèles.
- **Mode simulé** (par défaut sinon) : appliquer les grilles retenues successivement dans le même contexte. Le dire explicitement : les lectures ne sont pas indépendantes, et les divergences peuvent être des effets de l'exercice.

Les sorties complètes sont un matériau de travail : ne pas les reproduire dans la note, sauf si l'utilisateur a choisi l'annexe. Ne produire les visualisations que si l'utilisateur les a demandées ; la comparaison se fait sur les sorties communes.

## 2. Vérifier
Passer chaque sortie commune par `analyse-textes-shs:verifier-sortie`, avec le `grille.yaml` de la grille. Corriger les erreurs de format. Garder les objets dont la citation est introuvable, marqués « non vérifié » : ils ne peuvent fonder ni un accord ni une divergence, seulement une remarque. Indiquer en tête de la note, pour chaque grille, la part des objets vérifiés.

## 3. Mettre en correspondance
Aligner les lectures **par ancrage, puis par type pivot**, jamais par étiquette :
- deux objets se correspondent s'ils sont ancrés dans les mêmes segments (même passage, ou citations qui se recouvrent) et ont des types pivot compatibles (`enonce` avec `enonce`, `trace` avec `trace`, une `decision` avec l'`enonce` qu'elle soutient) ;
- deux relations se correspondent si leurs extrémités se correspondent ; on compare alors leurs types pivot (`appuie`, `conteste`, `precise`, `neutralise`, `derive_de`) et, à titre d'indication, leurs schemes locaux ;
- ce qu'une grille déclare `non_projetable` n'entre pas dans le calcul ; le consulter seulement pour interpréter une divergence.

## 4. Classer
- **Accords** : même ancrage, même qualification pivot dans au moins deux lectures.
- **Divergences** : même ancrage, qualifications différentes (une relation lue `appuie` par l'une, `neutralise` par l'autre ; un énoncé tenu pour objection par l'une, pour thèse par l'autre).
- **Divergences entre couches** : une grille juge un énoncé solidement étayé alors qu'une autre le fait reposer sur un appui unique, non critiqué ou non indépendant (`derive_de`) ; ou un appui solide qu'aucune autre couche n'exploite. Les traiter comme des tensions candidates.
- **Absences** : relation attendue mais introuvable dans le texte. Chercher en particulier : question posée par l'auteur et non reprise en conclusion ; annonce non tenue ; objection concédée sans réponse ; critique déplacée plutôt que réfutée.
- **Zones peu couvertes** : passages qu'une seule lecture prend en charge.
- **Statut des citations** : signaler les sources d'acteurs dont le statut oscille entre document analysé et appui repris par l'auteur.

## 5. Garde-fous
- Chaque divergence doit pouvoir se vérifier dans le texte, aux pages indiquées. Pour chacune, dire si elle relève d'une **tension du texte** (le passage autorise réellement deux lectures) ou d'une **divergence de grille** (deux vocabulaires découpent autrement la même chose, sans enjeu interprétatif). Plus les ontologies des grilles sont éloignées, plus la seconde hypothèse est probable : consulter les rubriques `non_projetable` avant de conclure à une tension. Ne garder en questions au texte que les tensions ; mentionner les divergences de grille en une ligne.
- Ne pas fabriquer de désaccords pour remplir la rubrique. S'il y a peu de divergences réelles, le dire : c'est un résultat.
- Ne pas trancher. Indiquer seulement ce qui, dans le texte ou hors de lui, permettrait de trancher.

## 6. Rendre la note
Livrer une note courte, comme document partageable si l'environnement le permet, sinon en markdown. Plan fixe, pour comparer les notes entre articles :

1. **En-tête** : référence complète ; grilles retenues, avec leur collection et leur version (et préréglage appliqué, le cas échéant) ; mode ; modèle(s) par grille et date ; passages traités ; part des objets vérifiés par grille.
2. **Thèse en une ligne**, et le **squelette** : 3 à 6 points sur lesquels les lectures s'accordent, avec pages.
3. **Questions au texte** : 3 à 6 au plus, classées par importance. Pour chacune : la question ; les pages ; lecture A / lecture B en une phrase chacune, avec la grille d'origine ; ce qui permettrait de trancher.
4. **Absences** : relations attendues et non trouvées, avec pages.
5. **Zones peu couvertes et statut des citations**, en quelques lignes.
6. **Divergences de grille** écartées, en une ligne chacune.
7. **Annexe** (si l'utilisateur l'a choisie) : les lectures complètes, les rapports de vérification et le fichier d'alignement.

Si l'utilisateur les a demandées, livrer avec la note les visualisations HTML des grilles, et y renvoyer depuis les questions au texte quand une divergence se voit sur un graphe (nœud ou relation concernés).

Écrire aussi `export/alignement-<texte>.json` : les correspondances retenues (objets et relations, par grille), leur classement (accord, divergence, divergence entre couches) et, pour chaque divergence, le verdict tension du texte ou divergence de grille. Ce fichier permet de comparer les confrontations d'une série d'articles.

## 7. Après la note
Inviter le lecteur à répondre aux questions au texte. S'il répond (par exemple « ici la citation est un document, pas un appui »), mettre à jour les qualifications concernées et dire ce que cela change aux accords et aux divergences. Le jugement du lecteur fait partie de la procédure, il n'arrive pas après elle.
