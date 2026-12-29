---
name: "regime-de-preuve"
description: "Relever le régime de preuve d'un texte d'histoire : pour chaque affirmation factuelle, les traces invoquées, leur chaîne de transmission, le mode d'inférence et la critique, avec diagnostic."
---

# Régime de preuve d'un texte d'histoire

Travailler en français. Appliquer la même procédure à chaque texte pour que les relevés soient comparables.

Cette grille ne juge ni l'argumentation ni la rhétorique (voir, dans le noyau `analyse-textes-shs`, `carte-argumentative` et `carte-rhetorique-perelman`). Elle juge la preuve au sens de l'histoire comme technique de la preuve : ce qui permet d'écrire « ça a été ». Son domaine de validité est déclaré dans `grille.yaml`. Elle suit, pour chaque affirmation de fait, la chaîne qui la relie aux traces. Elle ne vérifie pas les sources elle-même : elle décrit ce que le texte en dit et en fait.

## 0. Préparer
- Lire le texte intégral, **notes comprises** : c'est souvent dans les notes que la preuve se joue.
- Fixer l'ancrage : pagination de la publication si elle figure dans le document, sinon numéros de paragraphes ; noter aussi les numéros de notes.
- Travailler sur l'article entier, ou sur une section désignée par le lecteur si le texte est long.

## 1. Relever les affirmations factuelles
Numéroter (F1, F2…) les affirmations qui posent qu'une chose a été (un événement, un état, une quantité, une parole, une intention attribuée). Laisser de côté les thèses interprétatives générales, sauf quand elles sont présentées comme constat. Garder la formulation de l'auteur, abrégée si besoin, avec son ancrage.

Si le texte rapporte une affirmation d'un acteur sans la reprendre à son compte, la noter comme **discours rapporté** : la preuve porte alors sur le fait que l'acteur l'a dit, pas sur son contenu.

## 2. Pour chaque affirmation, remplir la fiche
- **Trace invoquée** : nature, prise dans cette liste fixe :
  - archive manuscrite ;
  - imprimé d'époque ;
  - série statistique ou registre ;
  - témoignage ou entretien (témoin direct, récit d'acteur, entretien oral) ;
  - texte littéraire transmis (œuvre connue par une tradition manuscrite : historien, philosophe, poète antique ou médiéval) ;
  - fragment transmis par citation (texte perdu connu seulement par un autre auteur : noter le citant) ;
  - notice lexicographique ou scholie ;
  - inscription ;
  - objet ou image ;
  - donnée produite par l'auteur ;
  - littérature secondaire ;
  - autre (à préciser) ;
  - aucune.

  Ajouter toujours une **précision** en une ligne (auteur, date, genre). Si aucune catégorie ne convient vraiment, choisir « autre », décrire la trace, et le signaler au diagnostic : la liste ne couvre pas toutes les pratiques historiennes, et ses manques sont un résultat. Localisation donnée par le texte (cote, édition, URL, version numérisée), ou « non précisée ».
- **Chaîne de transmission** : ce que le texte dit de chaque maillon, et « non dit » sinon :
  - *production* : qui a produit la trace, quand, dans quel but ;
  - *survie* : ce qui l'a conservée, ce qui a pu disparaître ; pour un texte transmis, la tradition manuscrite ; pour un fragment, l'auteur qui le cite et ce que le texte dit de l'exactitude de la citation ;
  - *documentation* : inventaire, édition, traduction, numérisation, transcription (y compris automatique, OCR ou HTR). Traiter comme un maillon à part entière les **décisions éditoriales** : émendation, restitution d'une lacune, choix d'une leçon des manuscrits, choix d'une traduction. Quand le fait affirmé dépend d'une telle décision, le dire ;
  - *mobilisation* : comment l'auteur l'a trouvée et sélectionnée (dépouillement, échantillon, recherche plein texte, corpus constitué).
- **Mode d'inférence**, pris dans cette liste fixe : attestation directe ; indice ; inférence sérielle ou quantitative ; argument e silentio ; analogie ; recoupement ; renvoi à l'historiographie ; fait réputé acquis ; affirmation nue.
  - *Fait réputé acquis* : affirmation factuelle présentée sans trace parce que l'auteur la tient pour un acquis de la discipline (chronologie, événements, règnes, institutions), et dont la contestation n'est pas l'enjeu du texte. La catégorie qualifie le geste de l'auteur, pas la vérité du fait.
  - *Affirmation nue* : affirmation sans trace qui porte l'argument, ou qu'un lecteur de la discipline, à la date du texte, ne tiendrait pas pour acquise.
  - En cas de doute, se demander si l'affirmation fait avancer la thèse : si oui, c'est une affirmation nue, même énoncée sur le ton de l'évidence. Signaler les cas limites au diagnostic.
- **Critique pratiquée** : externe (authenticité, datation, origine) ; interne (crédibilité, intérêt du producteur, cohérence) ; explicite, implicite ou absente. Ce champ reste sommaire.
- **Indépendance** : quand plusieurs traces sont invoquées, sont-elles indépendantes, ou dérivent-elles d'une origine commune (même producteur, même source reprise, même édition, même corpus numérisé) ? Écrire « indéterminable » si le texte ne permet pas de le dire.
- **Contre-indices** : signalés et discutés, signalés sans discussion, ou absents.
- **Modalisation** : la formule de l'auteur (« ça a été », « ça a pu être », « on a dit que ça a été », « il semble ») et son adéquation à ce que les traces permettent : proportionnée, trop forte, trop faible.

Ne remplir une case que d'après le texte. Signaler les cases reconstruites par l'analyste.

## 3. Diagnostiquer
- **Affirmations sans trace** : affirmations nues, en particulier celles qui portent la thèse. Les faits réputés acquis sont comptés à part ; signaler ceux que le texte fait travailler comme preuve (un « acquis » qui porte la thèse change de statut) et ceux dont le statut d'acquis paraît discutable à la date du texte.
- **Faits de seconde main** : affirmations qui ne reposent que sur la littérature secondaire, et celles qui sont centrales.
- **Fausses convergences** : recoupements entre traces qui ne sont pas indépendantes (effondrement de la consilience).
- **Maillons dans l'ombre** : en particulier les médiations de documentation (numérisation, transcription automatique, recherche plein texte), devenues des intermédiaires invisibles.
- **Écarts de modalisation** : formules plus fortes ou plus faibles que les traces ; glissements entre le corps du texte et la conclusion.
- **Usage de l'e silentio** : absences de traces interprétées comme absences de faits, et conditions de validité (la trace aurait-elle dû exister et survivre ?).
- **Faits produits par l'édition** : affirmations qui reposent sur une émendation, une restitution ou un choix de leçon.
- **Généralisations sans bornes** : pratiques attestées par un témoin tardif et énoncées sans dire pour quelle époque elles valent.
- **Chaînes d'hypothèses** : conclusions obtenues au bout de plusieurs inférences modalisées, et évaluation (ou non) de l'incertitude cumulée.
- **Répartition** : part de chaque type de trace et de chaque mode d'inférence ; part des affirmations sans critique explicite ; part des faits réputés acquis parmi les affirmations sans trace.
- **Adéquation de la grille** : types de trace rangés sous « autre » ou difficiles à classer, et ce que cela dit du texte ou de la grille.

## 4. Rendre
Produire un fichier HTML autonome en deux vues, avec un bouton pour passer de l'une à l'autre. Le diagnostic figure sous les deux vues.

**Vue « graphe de la preuve »** (vue d'ouverture), lue de gauche à droite en trois colonnes :
- à gauche, les **traces** : une boîte par source (auteur, œuvre, passage), colorée par type de trace ;
- au milieu, les **médiations** qui comptent : auteur citant d'un fragment, émendation ou restitution, choix de leçon, traduction discutée, outil de calcul ou de recherche. Une médiation refusée par l'auteur reste visible, en pointillé ;
- à droite, les **affirmations** (F1, F2…), colorées selon l'adéquation de la modalisation (proportionnée, trop forte, trop faible). Une affirmation nue apparaît isolée, bordée d'une couleur d'alerte ; un fait réputé acquis apparaît isolé, bordé d'un gris neutre ;
- les arêtes vont des traces aux affirmations, en passant par les médiations ; le mode d'inférence s'affiche au survol ;
- les **dépendances entre traces** (une source qui en reprend une autre, une tradition commune) sont tracées en arc à gauche des traces : trait plein quand le texte les dit, pointillé quand l'analyste les reconstruit ;
- une affirmation « recoupée » par deux traces reliées par un tel arc est marquée comme **fausse convergence possible** ;
- au clic sur une affirmation, mettre en évidence tout son amont ; au clic sur une trace, tout son aval ; afficher la fiche dans un panneau.

Ordonner les boîtes de chaque colonne pour limiter les croisements (par exemple, trier traces et médiations selon la position moyenne des affirmations qu'elles portent).

**Vue « tableau »** :
- un tableau des affirmations (une ligne par affirmation), triable et filtrable par type de trace, mode d'inférence et adéquation de la modalisation ;
- au clic sur une ligne, la chaîne de la trace à l'affirmation, maillon par maillon (production, survie, documentation, mobilisation), avec les maillons « non dits » visibles comme tels ;
- les ancrages (pages, notes) visibles dans chaque ligne.

**Affichage (obligatoire)** : comme pour les cartes, barre fixe au-dessus du graphe avec « Ajuster à la largeur », « − », « + », « Taille réelle » et le pourcentage de zoom ; ajustement à la largeur à l'ouverture et au redimensionnement ; positions calculées en coordonnées internes (viewBox SVG) ; tableau défilant horizontalement ; panneaux sous le graphe ou le tableau sous 1 000 px environ. Avant de livrer, si un navigateur sans interface est disponible, ouvrir la page à environ 1 400 px et 720 px de large, dans les deux vues, et vérifier l'absence d'erreur JavaScript.

L'enregistrer dans export/Regime-de-preuve-<texte>.html, et donner aussi une version texte (fiches, dépendances entre traces et diagnostic) pour une éventuelle confrontation avec d'autres lectures.

## 4 bis. Sortie commune (contrat de grille)
Écrire aussi `export/regime-de-preuve-<texte>.json` au format commun du contrat de grille (noyau `analyse-textes-shs`, `docs/CONTRAT-GRILLE.md`) : chaque affirmation comme `enonce/fait` et chaque trace comme `trace/<sous-type>`, avec une citation littérale courte et son ancrage ; chaque lien par lequel une trace soutient une affirmation comme relation locale `atteste` (pivot `appuie`), orientée de la trace (`de`) vers l'affirmation (`vers`) ; les contre-indices comme `conteste`, de la trace vers l'affirmation qu'elle fragilise ; les dépendances entre traces comme `derive_de`, de la trace dépendante vers celle dont elle dépend. Garder la fiche complète (chaîne de transmission, mode d'inférence dans `mode_inference`, critique, modalisation) en attributs supplémentaires : ils ne sont pas comparés, mais restent consultables. Les correspondances sont dans `grille.yaml`. Si le noyau est installé, vérifier ce fichier avec `analyse-textes-shs:verifier-sortie`.

## 5. Restituer
Résumer en quelques points : sur quoi repose ce que le texte tient pour établi, où la preuve est forte, où elle manque, et quels maillons de la chaîne restent invisibles. Rappeler que le relevé décrit ce que le texte dit de ses sources sans les vérifier, que les cases reconstruites relèvent de l'interprétation, et inviter l'auteur à contester.

Un texte pauvre en traces (entretien, essai, synthèse) donne un relevé presque vide : c'est un résultat, pas un échec de la grille.
