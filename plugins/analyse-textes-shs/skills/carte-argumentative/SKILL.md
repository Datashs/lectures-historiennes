---
name: "carte-argumentative"
description: "Cartographier l'argumentation d'un texte (section d'article, introduction) en graphe de dépendances interactif avec diagnostic de solidité."
---

# Carte argumentative d'un texte

Travailler en français. Appliquer la même procédure à chaque texte pour que les cartes soient comparables.

## 1. Découper
Découper le texte en énoncés numérotés (E1, E2…) : une proposition qui peut être vraie, fausse ou discutée. Garder la formulation de l'auteur, abrégée si besoin.

## 2. Typer les énoncés (forme de la boîte)
- **Posé** : fait sourcé, donnée, commande, citation. Il n'a pas besoin d'être justifié, mais il doit être sourçable.
- **Choix** : décision assumée de l'auteur (bornage, focale).
- **Cadre** : grille d'interprétation générale.
- **Thèse / fil rouge** : ce vers quoi le texte converge.
- **Limite / posture** : position et réserves de l'auteur.

## 3. Relier (6 relations au plus, une couleur chacune)
- **présuppose** : sans A, B ne tient pas.
- **soutient** : A rend B plus crédible.
- **précise / borne**
- **nuance**
- **illustre**
- **répond à une objection**

Ne relier que des relations explicites ou clairement impliquées par le texte. Signaler les relations incertaines.

## 3 bis. Relever les règles de dérivation (garanties)
Pour chaque relation **soutient**, formuler en une phrase la garantie : la règle qui autorise le passage de l'appui à la conclusion. Les relations **présuppose** sont des conditions, pas des inférences : ne pas leur attribuer de garantie, et le signaler.

Pour chaque garantie, noter :
- **type**, pris dans cette liste fixe (pour que les cartes restent comparables) : induction à partir d'exemples ; généralisation à partir d'un cas ; analogie / règle de justice ; causalité ; meilleure explication ; autorité ; définition / qualification ; a fortiori ; argument par les conséquences ; moyen-fin (nécessité pratique) ; critique du témoignage ; représentativité d'une série ; argument e silentio ; reprise / conjonction ;
- **statut** : explicite (le texte formule le passage) ou reconstruite ;
- **fondement** : pourquoi on accepterait la règle (source, norme) ; écrire « absent » s'il n'y en a pas ;
- **modalisation / réserve** : modalisateurs de l'auteur (« peut », « sans doute ») et réserves prévues.

## 4. Diagnostiquer
- **Énoncés centraux non étayés** : un énoncé qui n'est pas posé et dont aucun chemin ne remonte à des énoncés posés.
- **Énoncés qui ne portent rien** : leur fonction est à examiner (transition, illustration, précaution ou superflu).
- **Chemins vers la thèse** : combien il y en a, et ceux qui reposent sur un seul appui.
- **Promesses non tenues** : un élément annoncé (commande, plan) qui n'est repris nulle part.
- **Connecteurs sans antécédent** (« donc », « ainsi ») et **régression** : vérifier que chaque chaîne s'arrête sur du posé.
- **Règles de dérivation** :
  - répartition des garanties par type, et part des garanties reconstruites ;
  - garanties sans fondement qui portent un chemin vers la thèse ;
  - absence ou présence des règles propres au métier d'historien (témoignage, série, e silentio) ;
  - glissement des modalisations entre le corps du texte et la conclusion.

## 5. Rendre
Produire un fichier HTML autonome :
- graphe orienté ;
- légende des formes et des couleurs ;
- texte de l'énoncé au survol ;
- au clic, mise en évidence de l'amont (ce qui le porte) et de l'aval (ce qui en dépend), avec pour chaque relation sa justification et sa garantie (type, statut, fondement, modalisation) ; garanties reconstruites en italique ;
- filtre par type de règle de dérivation dans la légende ;
- diagnostic sous le graphe, terminé par un tableau de toutes les garanties classées par type.

**Affichage (obligatoire).** La page doit rester lisible dans une fenêtre étroite ou un panneau d'aperçu, pas seulement sur un grand écran :
- à l'ouverture, ajuster la carte à la largeur disponible (zoom calculé, jamais supérieur à 100 %) ; la recalculer au redimensionnement ;
- barre fixe en haut de la carte avec « Ajuster à la largeur », « − », « + » et « Taille réelle », et le pourcentage de zoom affiché ;
- calculer les positions des nœuds et des flèches en coordonnées internes (offsetLeft/offsetTop ou viewBox SVG), pour que le zoom ne décale pas les flèches ;
- sous 1 000 px de large environ, placer les panneaux (légende, détail, diagnostic) sous la carte plutôt qu'à côté ;
- ne jamais laisser une partie de la carte hors de vue sans barre de défilement visible ;
- avant de livrer, si un navigateur sans interface est disponible, ouvrir la page à deux largeurs (environ 1 400 px et 720 px), vérifier l'absence d'erreur JavaScript et que tous les nœuds sont dans la zone visible ou atteignables par défilement.

L'enregistrer dans export/Carte-argumentative-<section>.html.

## 6. Restituer
Résumer en quelques points : les chemins vers la thèse, les fragilités, et ce que révèle le relevé des règles de dérivation. Rappeler que le choix des relations relève de l'interprétation, que les garanties reconstruites le sont plus encore, et inviter l'auteur à contester.

## Sortie commune (contrat de grille)
En plus des sorties ci-dessus, écrire `export/carte-argumentative-<texte>.json` au format commun défini dans `docs/CONTRAT-GRILLE.md` du plugin (copie dans la skill `verifier-sortie`, `references/contrat.md`) : un objet par énoncé, avec son type local, son type pivot (voir `grille.yaml`, à côté de cette consigne), une citation littérale courte et son ancrage ; une relation par lien, avec son type local et son type pivot. Ce fichier sert à la confrontation ; il est vérifié par `verifier-sortie` avant usage.
