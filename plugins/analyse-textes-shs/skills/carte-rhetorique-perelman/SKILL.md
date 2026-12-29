---
name: "carte-rhetorique-perelman"
description: "Cartographier la dimension rhétorique d'un texte selon Perelman (auditoire, accords préalables, liaisons, dissociations) en carte interactive avec diagnostic."
---

# Carte rhétorique selon Perelman

Complément de la carte argumentative (Toulmin) : celle-ci teste la solidité des appuis, la carte rhétorique montre comment le texte cherche l'adhésion d'un auditoire. Référence : Ch. Perelman et L. Olbrechts-Tyteca, *Traité de l'argumentation. La nouvelle rhétorique*, 1958. La grille unifie et simplifie le cadre hérité de la nouvelle rhétorique afin d'en faciliter la portabilité dans une architecture contemporaine et la lisibilité.

## Étapes
1. **Auditoire** : identifier l'auditoire visé (lectorat de la revue, relecteurs, communauté disciplinaire) et ce qu'il est supposé admettre.
2. **Accords préalables** : relever ce que le texte pose comme admis, classé en faits, vérités, présomptions, valeurs, hiérarchies de valeurs, lieux (quantité, qualité, ordre, existant).
3. **Techniques argumentatives**, une couleur chacune :
   - liaison quasi logique (définition, comparaison, transitivité, incompatibilité) ;
   - liaison fondée sur la structure du réel (causalité, moyen-fin, autorité, personne-acte) ;
   - liaison qui fonde le réel (exemple, illustration, modèle, analogie) ;
   - dissociation de notions (couple apparence/réalité, terme I/terme II).
4. **Présence et ordre** : ce que le texte met en avant, répète ou tait ; effet de l'ordre des énoncés (ouverture, clôture).
5. **Diagnostic** : accords non partagés par l'auditoire, analogies non explicitées terme à terme, dissociations qui portent implicitement la thèse, absence d'exemples, ethos de l'orateur (modestie, autorité), points où un relecteur peut refuser l'adhésion.

## Rendu
Page HTML interactive : énoncés en boîtes typées (accord / technique / thèse), flèches colorées par technique, clic sur un énoncé pour voir ce qui s'y appuie ; panneau de diagnostic. Archiver aussi la liste énoncés-relations avec une justification par relation, la version de cette consigne et le modèle utilisé (traçabilité proportionnée).

**Affichage (obligatoire).** La page doit rester lisible dans une fenêtre étroite ou un panneau d'aperçu, pas seulement sur un grand écran :
- à l'ouverture, ajuster la carte à la largeur disponible (zoom calculé, jamais supérieur à 100 %) ; la recalculer au redimensionnement ;
- barre fixe en haut de la carte avec « Ajuster à la largeur », « − », « + » et « Taille réelle », et le pourcentage de zoom affiché ;
- calculer les positions des nœuds et des flèches en coordonnées internes (offsetLeft/offsetTop ou viewBox SVG), pour que le zoom ne décale pas les flèches ;
- sous 1 000 px de large environ, placer les panneaux (légende, détail, diagnostic) sous la carte plutôt qu'à côté ;
- ne jamais laisser une partie de la carte hors de vue sans barre de défilement visible ;
- avant de livrer, si un navigateur sans interface est disponible, ouvrir la page à deux largeurs (environ 1 400 px et 720 px), vérifier l'absence d'erreur JavaScript et que tous les nœuds sont dans la zone visible ou atteignables par défilement.

## Règles
- Citer les passages du texte, ne pas reformuler librement.
- Signaler que le choix des relations est une interprétation ; l'auteur tranche.
- Comparer, si une carte Toulmin existe, ce que chaque lecture fait voir.

## Sortie commune (contrat de grille)
En plus des sorties ci-dessus, écrire `export/carte-rhetorique-perelman-<texte>.json` au format commun défini dans `docs/CONTRAT-GRILLE.md` du plugin (copie dans la skill `verifier-sortie`, `references/contrat.md`) : un objet par énoncé, avec son type local, son type pivot (voir `grille.yaml`, à côté de cette consigne), une citation littérale courte et son ancrage ; une relation par lien, avec son type local et son type pivot. Ce fichier sert à la confrontation ; il est vérifié par `verifier-sortie` avant usage.
