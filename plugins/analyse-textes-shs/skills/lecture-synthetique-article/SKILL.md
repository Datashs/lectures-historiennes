---
name: "lecture-synthetique-article"
description: "Balayer un article de sciences humaines avant de le cartographier : note de lecture (thèse, actants, architecture argumentative, schèmes, modèles, matériaux, chronologie) et proposition de sectionnement selon les fonctions de l'argumentation."
---

# Lecture synthétique d'un article

Travailler en français. Appliquer toujours la même grille, dans le même ordre, pour que les notes soient comparables entre articles. La note est une lecture analytique : elle ne remplace ni l'interprétation historienne ni la vérification des sources citées, et elle le dit en tête.

Lire le texte intégral avant d'écrire. Travailler à partir du texte fourni seulement ; ne rien ajouter de mémoire sur l'auteur ou le sujet. Paraphraser ; citer seulement quand la formulation exacte compte, en citation courte.

## 0. En-tête
- Titre : « Analyse structurale et argumentative ».
- Référence complète de l'article (auteur, titre, revue, année/numéro, pages, DOI si présent dans le PDF).
- Corpus analysé (texte intégral, extrait, version).
- Avertissement d'une phrase sur le statut de la note.

## 1. Thèse reconstruite
- Un paragraphe : ce que l'article soutient, y compris sa tension ou son paradoxe s'il en a un.
- **Formule condensée** : la chaîne centrale en une ligne fléchée (A → B → C → …), suivie d'une phrase sur ce qui la conteste ou la limite dans l'article.

## 2. Question de recherche et réponse
- **Question** : formulée en une phrase interrogative.
- **Réponse** : en deux ou trois phrases, la réponse que l'article apporte.

## 3. Système d'actants
Tableau à trois colonnes : **Actant | Fonction | Relations décisives**.
- Inclure les acteurs humains (individus, groupes), les institutions, les actants non humains (catégories, instruments, documents, dispositifs) et les finalités normatives quand elles agissent dans le récit.
- Nommer les personnes citées quand elles portent une relation.

Puis **Rapports et tensions** : un paragraphe qui ramène le réseau à quelques relations types (au plus cinq ou six verbes : produire, standardiser, légitimer, rivaliser, prescrire…) et formule l'enjeu qui les traverse sous forme de question.

## 4. Architecture argumentative
Tableau : **Séquence | Opération argumentative | Résultat**.
- Une ligne par grand mouvement de l'article (en général 4 à 6), nommé d'un mot (Généalogie, Réorientation, Politisation, Conflit, Bilan…).
- Le résultat dit ce que la séquence établit pour la suite.

**Sectionnement proposé.** Tableau : **Section | Étendue (paragraphes ou pages) | Longueur approximative | Fonction dans l'argument | Grille conseillée**.
- Découper selon les opérations de l'argumentation, même quand elles ne suivent pas les intertitres de l'auteur ; signaler les écarts. Si le texte n'a pas d'intertitres, le dire.
- Couvrir tout le texte, sans chevauchement. Viser des sections de 5 000 mots au plus. Rattacher une section de moins de 1 000 mots à sa voisine, sauf si elle remplit une fonction propre (ouverture, conclusion).
- Choisir la grille conseillée parmi les grilles installées ; écrire « aucune » quand une carte n'apporterait rien.
- Dire comment la longueur est obtenue (comptée ou estimée d'après la pagination).
- Signaler les limites discutables : les paragraphes qui pourraient passer dans la section voisine, et pourquoi.
- Indiquer les deux ou trois sections à cartographier en premier, et pourquoi.
- Ce découpage est une proposition : l'utilisateur le corrige avant de lancer les cartes.

## 5. Schèmes de dérivation
Tableau : **Schème | Rôle dans l'article | Formulation analytique**.
Relever les schèmes qui font passer d'un énoncé à un autre, en commençant par le dominant. Répertoire de départ (à compléter si besoin) :
- moyen / fin ;
- cause / effet ;
- dissociation (couples notionnels : apparence/réalité, technique/politique…) ;
- opposition ;
- inclusion / extension ;
- analogie (noter la forme A : B :: C : D) ;
- autorité, exemple, généalogie.

## 6. Modèles théoriques mobilisés
Liste de 3 à 6 entrées : **Nom du modèle** : ce qu'il apporte à l'argument, en une phrase. Distinguer les cadres revendiqués par l'auteur de ceux que la note reconstruit (le signaler).

## 7. Matériaux et méthode historique
Un paragraphe :
- types de sources (archives, publications institutionnelles, presse, entretiens, données…) et leur provenance ;
- méthode (relationnelle, sérielle, prosopographique, comparée, quantitative…), et ce qu'elle reconstitue.

## 8. Chronologie minimale
Tableau : **Date | Événement et fonction analytique**. Pour chaque date, dire non seulement ce qui se passe mais à quoi elle sert dans l'argument (antécédent, institutionnalisation, conflit, consolidation…). Dix lignes au plus.

## 9. Bilan de lecture
Quelques phrases :
- ce que la grille fait bien voir de ce texte, et ce qu'elle manque (une seule couche ne suffit-elle pas ? laquelle ?) ;
- points à vérifier ou fragilités repérées (affirmations peu étayées, glissements de modalisation, sources non discutées) ;
- pour les comparaisons entre articles, rappeler le format commun : actants + relations + matériaux + chaîne argumentative + schèmes de dérivation + temporalités + modèles théoriques.

## 10. Référence du corpus
Répéter la référence complète en fin de note.

## Forme et longueur
- Deux à trois pages ; tableaux pour les sections 3, 4 (séquences et sectionnement), 5 et 8, prose ailleurs.
- Livrer la note comme document (doc partageable par défaut ; PDF ou Word si l'utilisateur le demande), avec en pied de page : « Note de synthèse générée à partir du PDF fourni ».
- Pour une série d'articles, garder strictement les mêmes intitulés et le même ordre, et proposer en fin de série un tableau comparatif par rubrique.

## Articulation avec les autres skills
Cette skill donne la vue d'ensemble de l'article et propose les sections à cartographier. Une fois le sectionnement corrigé par l'utilisateur, utiliser `carte-argumentative` pour l'argumentation d'une section et `carte-rhetorique-perelman` pour sa dimension rhétorique (auditoire, accords préalables). Elle prépare ces lectures et n'est pas croisée avec elles.

## Sortie commune (contrat de grille)
En plus des sorties ci-dessus, écrire `export/lecture-synthetique-article-<texte>.json` au format commun défini dans `docs/CONTRAT-GRILLE.md` du plugin (copie dans la skill `verifier-sortie`, `references/contrat.md`) : un objet par thèse, résultat de séquence, actant ou matériau relevé, avec son type local, son type pivot (voir `grille.yaml`, à côté de cette consigne), une citation littérale courte et son ancrage ; une relation par lien, avec son type local et son type pivot. Ce fichier peut être contrôlé par `verifier-sortie`. Il n'entre pas dans la confrontation.
