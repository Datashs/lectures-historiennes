---
title: "Lectures historiennes et critique computationnelle"
subtitle: "Argumentation et administration de la preuve. Note de présentation (version 1.0.0)"
author: "Philippe Rygiel (ENS de Lyon, LARHRA)"
date: "décembre 2026"
lang: fr-FR
---

# Une intuition formalisée

*verum esse ipsum factum*, Vico

Ce dépôt réunit des outils de lecture, et ne prétend pas établir une théorie du texte argumentatif ou du texte historien.

Il formalise et rend exécutables une intuition d'historien, des habitudes de lecture. L'argumentation d'un auteur, la construction de son texte, l'échafaudage des preuves peuvent se visualiser, et ce changement de registre offre des gains heuristiques. Si l'on veut une justification savante à cette conviction, il faut la chercher dans la notion de technologie de l'intellect chez Goody, montrant que la spatialisation de l'énoncé enrichit le pensable, chez un didacticien aussi, Raymond Duval, considérant que la circulation du même objet de connaissance entre plusieurs registres de représentation nourrit la compréhension. Se superpose ici à la multiplicité des registres celle des grilles de lecture, souvenir lointain peut-être des multiples codes de lecture appliqués par le Barthes de *S/Z*. L'outil porte une attention particulière aux segments sur lesquels les grilles divergent, ce qui est possiblement la marque d'une formation historienne, qui apprend à s'arrêter là, précisément, où les témoignages divergent et où les signaux se brouillent.

Le projet a plusieurs racines, prises dans un milieu, et un contexte qui en déterminent en partie les formes. Pour les premières, un maniement fréquent des textes argumentatifs, né pour partie d'une fréquentation assidue des textes produits par des juristes, traités comme des sources, un intérêt ancien pour l'historiographie et l'histoire des pratiques historiennes, comme pour une tradition que l'on pourrait nommer logiciste, à la manière dont Gardin l'était, s'appliquant à formaliser des objets et des auteurs particulièrement rétifs à cela.

L'immersion, ces dernières années, dans les débats et travaux d'équipes Inria, en particulier l'équipe Semis, l'Institut des systèmes complexes rhônalpin, formidable incubateur d'idées, ou les activités de l'institut Intelligence artificielle Rhône-Alpes, menait à reprendre des dossiers depuis longtemps en jachère dans le contexte d'une mutation rapide des dispositifs informatiques. Les grands modèles de langue permettent en effet de remettre au travail diverses formalisations parfois anciennes, celles ici de Toulmin ou de Perelman et d'examiner leurs apports possibles.

Dans le contexte de leur élaboration, elles étaient d'usage coûteux, parce qu'obligeant à une annotation manuelle minutieuse, pièce à pièce, et mettaient l'analyste aux prises avec le constat de divergences fréquentes entre annotateurs. Cela cantonnait de fait leur usage à l'examen de textes courts et peu nombreux. Ces formalisations ont la forme d'une connaissance explicite et catégorielle, proche de celle des systèmes experts, soit de dispositifs d'intelligence artificielle symbolique. Le modèle stochastique ne supprime pas la divergence des annotateurs, ni le besoin de sa supervision, mais rend la variation observable, indice possible de ce que le texte laisse ouvert et non simplement faiblesse de la méthode. Il permet aussi de passer à l'échelle et de travailler sur des textes entiers, voire des corpus, mais c'est, en ce dernier cas, un horizon, non ce que permet déjà l'outil.

Déterminé ainsi en ses formes, l'outil me paraît nécessaire, utile à construire, pour d'autres raisons, qui tiennent au contexte de son élaboration. Le commencement, l'*archê* dirait Polybe, en est la rédaction d'un article commandé par *Le Mouvement social*, invitant à réfléchir ce que l'intelligence artificielle fait aux historiens et à l'écriture de l'histoire, et un penchant personnel à considérer qu'on ne comprend que ce que l'on fait ou a fait, donc ce que font les LLM qu'à condition de fabriquer quelque chose en en usant.

La cause en est la nécessité d'instrumenter et d'armer la critique. Nous faisons face à un déferlement de récits, de textes et de discours, produits ou démultipliés par les machines, alors même que la science et l'exercice de la critique sont dévalorisés, voire dénoncés, les énoncés qu'ils produisent ramenés au rang d'opinions parmi d'autres. Or sans accord sur ce qui vaut argument, ce qu'est la critique, il n'est plus de débat possible et pas plus d'horizon scientifique que démocratique, même si les formes de l'argumentation ont une histoire et s'il existe sans doute, pour prolonger là encore Toulmin, une écologie de l'argumentation.

Il faut offrir donc à la critique des moyens à la mesure de ce qu'elle doit examiner, mais d'une manière qui préserve autant que possible l'autonomie du sujet. Les modèles de langue entrent dans les chaînes de production du savoir souvent sous la forme de boîtes noires, de services fermés dont quelques entreprises privées, liées à des impérialismes voraces, pourraient devenir les détentrices monopolistiques, accaparant ainsi les moyens de production d'un savoir efficace. L'horizon consistant à conseiller à nos étudiants et au citoyen d'envoyer des textes à un LLM commercial, s'il est assez fortuné pour en payer l'usage, pour en obtenir une critique pertinente, n'est guère acceptable. D'où certains des choix d'architecture de ce dépôt, prototypé à l'aide d'un modèle commercial (Opus 5.6), et testé avec celui-ci mais qui s'appuie sur un format ouvert, afin de ne pas dépendre d'un fournisseur unique, qui de plus permet d'encoder en langage naturel des grilles analytiques explicites, que l'on peut lire, discuter, contester et modifier, et qui produit des sorties vérifiables, rapportées à une citation et à un paragraphe du texte.

Cela ouvre, à un terme que nous espérons court, et qui fait l'objet d'expérimentations en cours, la possibilité de les exécuter sur des modèles ouverts installés localement.

L'outil, tel qu'il est aujourd'hui déposé, est conçu comme une étape, un commencement. Nous le mettons à disposition en partie parce que ses premiers utilisateurs, ses cobayes (que soient ici remerciés Jean-Luc Pinol, Stéphane Grumbach et Éric Guichard), ont considéré qu'outre son intérêt *per se*, il était particulièrement utile dans la phase de préparation et d'écriture d'un texte, lorsque l'on veut mettre à l'épreuve son raisonnement et son écriture.

Que l'outil soit jugé utile par ses premiers utilisateurs ne doit cependant pas masquer que les hypothèses qui guident sa construction n'ont pas été validées. Ni la valeur heuristique des divergences, ni la fidélité des grilles à leurs théories de référence n'ont encore été mises systématiquement à l'épreuve. La stabilité des lectures, d'une exécution à l'autre et d'un modèle à l'autre, fait l'objet de premiers essais, dont les résultats sont encourageants mais nullement décisifs. Ces questions forment un programme de recherche distinct. L'usage de l'outil ne nécessite pas leur résolution, parce qu'il offre à son utilisateur des questions et des pistes, non des résultats à enregistrer.

# Architecture et fonctionnalités

## Un noyau, des ontologies locales

Les grilles du **noyau** valent pour tout texte argumentatif, qu'il relève de l'histoire, des sciences sociales, du droit ou de l'essai :

| Grille | Ce qu'elle cherche | Sortie |
|:--------------------|:---------------------------------------------|:--------------------|
| Carte argumentative | Énoncés, relations, garanties (au sens de Toulmin), thèses, diagnostic de solidité | Graphe interactif |
| Carte rhétorique (Perelman) | Auditoire, accords préalables, liaisons, dissociations | Carte interactive |
| Lecture synthétique | Thèse, question, actants, architecture argumentative, schèmes, modèles, matériaux, chronologie | Note de lecture |

La lecture synthétique est un outil de lecture et d'aide à l'écriture. Elle n'entre pas dans les confrontations formalisées mais peut être utilisée afin de segmenter le texte étudié. Elle parcourt le texte entier, en dégage les grands mouvements et propose un découpage selon les fonctions de l'argumentation, ce qui est particulièrement utile lorsqu'un texte ne propose pas d'intertitres. Le lecteur peut alors corriger ce découpage, puis choisir les sections à cartographier. Cette étape est surtout utile au-delà de 5 000 mots.

La **carte argumentative** propose un cheminement au travers des énoncés du texte. Elle découpe celui-ci, distingue ce qui est posé (un fait sourcé, une donnée, une citation), ce qui relève d'un choix ou d'un cadre d'interprétation, et les thèses vers lesquelles le texte converge, puis relie ces énoncés selon une typologie de liens : l'un présuppose l'autre, le soutient, le précise, le nuance ou l'illustre. Pour chaque lien de soutien, elle formule la garantie, au sens de Toulmin (1958), c'est-à-dire la règle qui autorise à passer de l'appui à la conclusion (causalité, analogie, autorité, généralisation à partir d'un cas). Quand elle est implicite, cas le plus fréquent, la carte indique qu'elle l'a reconstruite. Le diagnostic signale les énoncés centraux que rien n'étaye, les thèses qui ne tiennent qu'à un seul appui, les annonces restées sans suite.

La **carte rhétorique** demande à qui le texte s'adresse et comment il cherche à obtenir l'adhésion. Elle suit le *Traité de l'argumentation* de Perelman et Olbrechts-Tyteca (1958). Elle identifie l'auditoire visé, puis les accords préalables, ce que le texte tient pour admis sans le démontrer : faits, vérités, présomptions, valeurs, hiérarchies, lieux communs. Elle relève ensuite les techniques employées : les liaisons, qui rapprochent des éléments pour transférer l'adhésion de l'un à l'autre (la comparaison, l'exemple, l'autorité), et les dissociations, qui scindent une notion en deux pour en hiérarchiser les termes, comme l'apparence et la réalité. Le diagnostic signale les points où un lecteur pourrait refuser son accord.

Les deux cartes se complètent : un argument peut être solide et ne pas convaincre son auditoire, ou emporter l'adhésion alors que ses appuis sont fragiles. C'est l'un des écarts que la confrontation cherche à faire apparaître.

Ces deux grilles ont été essayées sur une vingtaine de textes, d'historiens, de juristes et d'essayistes. Pour savoir si une même grille, appliquée deux fois au même texte, donne la même carte, nous avons répété l'opération : sur douze textes pour la carte argumentative, sur deux seulement pour la carte rhétorique, dont la stabilité reste donc à éprouver. D'une lecture à l'autre, le détail des liens change sensiblement. Les cartes valent donc comme propositions de lecture, à discuter texte en main, et non comme des relevés.

Les grilles propres à un domaine s'ajoutent au noyau sans le modifier. Pour l'histoire, la collection *preuve-historienne* apporte le **régime de preuve**. Cette grille voit l'histoire comme technique de production réglée de faits. Pour chaque affirmation de fait, elle suit la chaîne qui la relie aux traces : naissance de la trace, survie, documentation (édition, traduction, numérisation, décisions éditoriales comme l'émendation), mobilisation par l'historien. Elle note le mode d'inférence, la critique exercée et la modalisation, trace les dépendances entre sources et signale les fausses convergences possibles, c'est-à-dire les recoupements entre traces qui ne sont pas indépendantes. Cette grille a été éprouvée sur vingt-sept textes d'historiens, lus au moins deux fois chacun par un modèle commercial (Claude), et sur huit d'entre eux par un modèle ouvert exécuté localement (Gemma 4). La répartition des affirmations selon leur appui (pièce, littérature secondaire, absence de trace indiquée) est stable d'une lecture à l'autre, et les deux modèles ordonnent les textes de manière proche. La qualification des raisonnements, elle, varie davantage.

Une seconde grille, non livrée dans cette version et encore expérimentale, repère la stratigraphie de la critique. Celle-ci part des affirmations relevées par le régime de preuve et range les actes critiques que l'historien exerce sur ses traces en couches datées, de la critique d'authenticité aux médiations techniques. Elle montre aussi les couches auxquelles ses traces restent exposées sans être critiquées. Elle vise à faire du texte d'historien lui-même une source, la trace de gestes de métier, ou du moins de leur monstration : ce qu'elle saisit n'est pas tout le travail critique accompli, mais ce que l'auteur en donne à voir.

Les premiers tests, sur plus de vingt textes lus au moins deux fois par Claude, ont donné des résultats stables pour les couches les plus fréquentes. Cependant un modèle ouvert, essayé sur quelques-uns de ces textes, ne les retrouve pas de manière satisfaisante. La grille n'est donc pas stabilisée. Une couche (l'archive comme institution) n'a encore jamais été rencontrée. L'échec de ces grilles sur des textes ne relevant pas du genre visé soutient à ce stade l'intuition de l'utilité de grilles locales comme de leur pertinence.

Un texte juridique se lit avec le noyau seul : la preuve y passe par l'autorité, les traités et les précédents, ce que la carte argumentative et la carte Perelman saisissent déjà.

## Un contrat commun

Toutes les grilles rendent leurs résultats sous la même forme : chaque constat est accompagné d'une citation exacte du texte ou, lorsqu'il s'agit d'un élément reconstruit par l'analyse et signalé comme tel, d'un renvoi au passage concerné. Chacune déclare sa question et son domaine de validité, et traduit ses types vers un vocabulaire pivot volontairement pauvre (énoncé, trace, décision, acteur ; appuie, conteste, précise, neutralise, dérive de). Chaque grille garde ainsi son ontologie, les couches ne communiquant que par l'ancrage dans le texte et par le pivot. Chacune doit aussi déclarer ce que cette traduction laisse échapper. Avant toute confrontation, et à la demande pour une grille isolée, un script vérifie que les citations se trouvent dans le texte, à la page ou au paragraphe annoncés. Il contrôle l'ancrage des lectures, non leur justesse. Le format est décrit dans le [contrat de grille](../plugins/analyse-textes-shs/docs/CONTRAT-GRILLE.md).

Dans cette version, l'ancrage se fait à la page quand le texte est paginé, au paragraphe sinon. Des scripts fournis à part permettent, pour un ancrage plus fin, de découper au préalable le texte en paragraphes numérotés, de manière déterministe.

## La confrontation, pas à pas

Appliquer plusieurs grilles à un même texte n'a d'intérêt que si l'on peut comparer ce qu'elles y voient. C'est l'objet de la confrontation, qui procède en trois temps.

**Choisir.** L'outil survole le texte (titre, résumé, intertitres, conclusion), puis demande au lecteur, en une fois, quelles grilles appliquer, à quels passages, quelles sorties produire et selon quel mode. Quand le texte est long, une lecture synthétique préalable peut aider à choisir les passages à examiner.

**Lire séparément.** Lorsque l'environnement le permet, chaque grille est confiée à un agent distinct, qui ignore ce que les autres ont lu, et l'on peut varier les modèles d'une grille à l'autre. L'ensemble forme alors un petit dispositif multi-agents. À défaut, les grilles sont appliquées l'une après l'autre dans la même conversation. Les lectures ne sont alors plus indépendantes, et la note le signale.

**Comparer.** Les lectures sont rapprochées passage par passage. Cinq cas se présentent :

- **accord** : plusieurs grilles qualifient le passage de la même manière ;
- **divergence de vocabulaire** : elles disent la même chose avec des mots différents ; elle est signalée, sans plus ;
- **tension** : elles lisent réellement le passage autrement ; elle est soumise au lecteur, sous forme de question ;
- **zone peu couverte** : une seule grille a quelque chose à en dire ;
- **absence** : on attend un élément que le texte ne donne pas, par exemple la réponse à une objection qu'il soulève.

Le régime de preuve fait apparaître une tension particulière, entre la solidité d'un argument et celle des preuves qui le portent. Ainsi, chez Lavisse, l'une des thèses les mieux argumentées de la conclusion est aussi la moins appuyée sur des traces (voir l'exemple plus bas). L'outil ne tranche pas : il indique au lecteur où regarder.

# Ce que l'outil change par rapport à une lecture naïve

Une pratique courante, que nous avons tous observée, consiste à demander à un modèle de langue ce qu'il pense d'un texte, quels points lui semblent pertinents ou mériter une critique. On obtient une prose fluide et plausible, qui, le plus souvent, ne dit ni d'où vient chaque jugement, ni selon quels critères il a été porté. On peut certes demander au modèle de s'en expliquer, mais le commentaire qu'il donne de ses propres réponses est lui-même peu fiable (Chen et al., 2025). Le verdict rendu est donc celui d'un oracle. On peut le croire ou l'écarter, non le discuter.

L'outil ne rend pas le modèle plus fiable et n'en gomme pas le caractère stochastique. Il change la forme de ce qui est produit, pour que chaque interprétation puisse être discutée, pièces en main, et que l'ensemble puisse être visualisé.

Le pari est que les modèles de langue, nouveaux dispositifs d'écriture et de lecture, peuvent servir à produire des traces d'un type nouveau, et donc des questions ou des modes d'interrogation inédits.

| | Demander « ce qu'il en pense » | Les grilles |
|:-------------|:---------------------------|:------------------------------------------|
| Forme | Un avis en prose | Un réseau d'énoncés et de relations, visualisable |
| Ancrage | Jugements non localisés | Chaque élément renvoie à sa page ou à son paragraphe, avec citation |
| Critères | Implicites : la grille par défaut du modèle | Déclarés : des grilles nommées |
| Incertitude | Fondue dans un verdict unique | Visible : liens incertains, garanties reconstruites, divergences |
| Contestation | Globale | Locale : une relation, une qualification, un ancrage |
| Comparaison entre textes | Impossible | Plans fixes, format commun |
| Jugement humain | Après coup, sur l'ensemble | Requis à des points désignés |

Le résultat est donc **visualisable**, **auditable** et **contestable**. Il produit plusieurs lectures rompant avec l'illusion anthropomorphique d'une voix unique, et présente leur désaccord comme un résultat, ce qui atténue l'effet d'oracle.

**Découverte et justification.** Le modèle ne dit pas comment il est arrivé à son texte, du fait d'un choix de conception. Interrogé sur ses étapes, un modèle produit un second texte plausible, reconstruit après coup, dont le lien au processus qui l'a produit est incertain. Une étude a mesuré que des modèles de raisonnement ne mentionnent les indices qu'ils ont réellement utilisés que dans une minorité de cas, souvent moins d'un sur cinq (Chen et al., 2025). Cette opacité ne tient donc pas au caractère commercial des modèles : le même constat s'applique à un modèle ouvert, dont on possède les poids.

Le dispositif ne prétend pas ouvrir la boîte noire. Les justifications de ses cartes sont elles aussi du texte généré. Il déplace l'exigence, selon la distinction de Reichenbach, du contexte de découverte vers le contexte de justification. Ce qu'il impose n'est pas le récit du chemin parcouru, mais le lien à une justification externe, publique, ancrée dans le texte, que chacun peut vérifier et contester sans rien savoir de la manière dont elle a été produite. C'est la situation ordinaire de l'historien lisant le texte d'un collègue. Personne n'a accès au chemin mental qui l'a mené à sa thèse, n'a pu observer chacun de ses gestes. Nul n'en a cure. On exige de lui un appareil critique. Dès lors, que la justification soit reconstruite importe peu, puisqu'elle est tenue face au texte.

Ce gain a un prix. Sur un texte d'environ 5 000 mots, trois lectures ont consommé environ 420 000 tokens. La sobriété comme la portabilité d'outils de ce type constituent un enjeu et un horizon des travaux à venir. L'auditabilité de plus ne garantit rien : elle rend les jugements contestables, détectables, mais le travail reste à faire par l'utilisateur.

# Un exemple : Lavisse, « Bouvines » (1888)

Ernest Lavisse écrit ce texte à la demande du comité qui prépare la commémoration de Bouvines. Il explicite sa méthode dès l'ouverture : « J'ai donc relu les vieux auteurs contemporains et témoins de l'action de Bouvines », puis « le savant livre de M. Henri Delpech » (§3). Trois grilles ont été appliquées séparément, puis alignées par paragraphe. Les cartes générées et les fichiers JSON sont disponibles dans le dossier exemple du dépôt.

**La carte argumentative** relève 64 énoncés et 67 relations, qui conduisent à cinq thèses : l'enjeu de la bataille (§21), l'explication de la victoire (§52), une thèse négative (« La fusion des trois ordres, consommée en juin 1789, n'a pas commencé en juillet 1214 », §84), l'unité de la nation dans le roi (§86) et la conclusion : « cette gloire sacra la vraie France » (§88). Prise seule, la carte est solide : chaque thèse a ses chemins.

**Le régime de preuve** montre que presque tout repose sur un témoin, Guillaume le Breton, chapelain de Philippe Auguste. Le poète et le chroniqueur en langue vulgaire cités par Lavisse peuvent remonter à lui. Nous entendons trois voix, mais peut-être un seul témoin. Lavisse annonce ses sources en bloc, au seuil du texte (§3), puis raconte la bataille sans presque y renvoyer. Le lecteur doit donc deviner ce qui vient du chapelain et ce qui vient d'ailleurs. L'explication tactique de la victoire doit ainsi, selon toute vraisemblance, beaucoup à Delpech, nommé au §3 et jamais cité aux passages qu'il nourrit.

**La carte rhétorique** relève l'auditoire de 1888, tel qu'il est défini et visé par Lavisse, et les valeurs et convictions qui le définissent, dont certaines sont contredites par le texte même. L'auteur pose une règle, dénonçant l'anachronisme, appelant à ne pas introduire « trop tôt dans l'histoire » les haines entre peuples. Il la viole aussitôt : la Lorraine est un pays « vraiment français » (§13), d'où un chevalier vient « tout exprès pour combattre les Allemands » (§37), la coalition est payée par « l'or de la perfide Albion » (§28), car on voulait annexer la France « à la Belgique » (§29). Concluant, Lavisse procède à ce que Perelman nomme une dissociation. Bouvines est une bataille lointaine mais aussi un souvenir ayant sa place dans le roman national. Cela place une affirmation centrale hors de portée de la preuve. Bouvines doit rester dans « son jour indécis, loin de la netteté crue des faits modernes » (§89), parce que son souvenir est utile au roman national, dont l'importance ne se discute pas.

**Le croisement.** Aucune grille ne dit seule ce qui ressort de leur superposition. La thèse négative du §84 est l'une des plus soigneusement argumentées, et la carte rhétorique y relève un ton de prudence (« n'allons pas si vite », §83) ; cependant le régime de preuve montre qu'aucune trace ne la soutient. À l'inverse, la conclusion sur la « vraie France » n'appelle plus de preuve : la carte argumentative la compte parmi les thèses, la carte rhétorique montre comment elle s'y soustrait.

Le relevé conclusif pose deux questions à l'historien. Une thèse sur le sentiment collectif peut-elle reposer sur le chapelain du roi ? La règle du §13 est-elle affirmation de méthode ou formule vide ?

**Limites.** Une passe par grille et un seul modèle. La dépendance des trois voix envers Guillaume le Breton et le rattachement des passages tactiques à Delpech sont des reconstructions de l'analyste. Le relevé décrit ce que le texte dit de ses sources mais ne consulte pas les chroniques.

# Usages

L'outil a d'abord servi à **écrire**. Appliquées à son propre manuscrit, les grilles montrent les thèses affirmées plus fort qu'elles ne sont prouvées, les annonces restées sans suite, les objections laissées sans réponse. Il peut aussi servir à **former** : un étudiant fait lui-même le relevé d'un texte classique, puis le confronte à celui de la machine et discute les écarts. Il peut enfin aider à **lire des sources**, quand le texte argumentatif, traité de juriste ou article d'historien, est lui-même l'objet de l'enquête.

Seul le premier de ces usages a été éprouvé, par quelques collègues, et aucun n'a été évalué méthodiquement. L'installation et le mode d'emploi sont décrits dans le [README](../README.md) du dépôt.

# État de l'art et positionnement

Aucune des pièces du dispositif n'est neuve. La pratique a conduit à hybrider des formalisations provenant de champs divers, que l'outil n'entend pas amender, contester ou améliorer. Ce qui lui est propre tient à l'assemblage, en un même dispositif, par le biais d'un formalisme heuristique, d'éléments hétérogènes destinés à produire un outil métier.

## Voisinages

- **Graphes argumentatifs.** Le texte vu comme un graphe d'énoncés et de relations est l'objet de l'*argument mining*, transformé depuis peu par les grands modèles de langue (Li et al., 2025). Les accords entre annotateurs y sont souvent médiocres sur les catégories de Toulmin (Habernal et Gurevych, 2017).
- **Schématiser le raisonnement savant.** L'analyse logiciste de Gardin fait d'une publication une chaîne de propositions, allant des données aux conclusions (Gardin, 1979, 1991). Le régime de preuve en retrouve l'intuition, mais confie le relevé à une grille exécutable, appliquée à des textes entiers.
- **Plusieurs théories sur un même texte.** Appliquer plusieurs cadres aux mêmes données relève de ce que Denzin (1970) nomme la triangulation théorique. En linguistique, Stede et ses collègues ont annoté 112 microtextes, déjà pourvus d'une structure argumentative, selon deux théories du discours (RST et SDRT), en harmonisant la segmentation (Stede et al., 2016) ; Musi et al. (2018) y ont ajouté les schèmes argumentatifs. Ces travaux cherchent des corrélations entre couches, mais ne s'interrogent pas sur la signification possible de leurs divergences.
- **Le désaccord comme signal.** Le perspectivisme traite le désaccord entre annotateurs comme une information et non comme du bruit (Xu et Jurgens, 2026). Najera et al. (2026) voient dans la divergence entre plusieurs modèles un diagnostic de complexité interprétative. Ils comparent cependant la même tâche confiée à plusieurs modèles, et non des cadres théoriques différents.
- **Herméneutique computationnelle.** L'expression a été mise en avant par Mohr, Wagner-Pacifici et Breiger (2015). Leur projet porte sur des corpus et cherche à faire capter par la fouille de textes les questions d'une lecture rapprochée. Ici, l'unité de travail est le texte, et la machine ne fait que préparer le jugement.

De manière plus large et diffuse le projet rencontre plusieurs traditions épistémologiques et herméneutiques auxquelles il emprunte assez librement des notions ou des mécanismes.

## Ce qui est propre à l'outil

1. La divergence est relevée entre des grilles théoriques hétérogènes, appliquées séparément et alignées par ancrage. Elle est ensuite filtrée. On ne garde que ce qui résiste à la traduction d'une grille dans l'autre. Les divergences servent à orienter le jugement d'un lecteur expert, pas à entraîner un modèle.
2. **Un noyau et des ontologies locales.** Les grilles sont fédérées par l'ancrage et par un vocabulaire pivot pauvre. De ce fait chaque domaine peut ajouter les siennes.
3. **Une couche de preuve** issue de la critique historique (traces, chaîne de transmission, indépendance, fausses convergences), que l'*argument mining* ignore à peu près.
4. La rhétorique de Perelman est opérationnalisée : auditoire, accords préalables, liaisons et dissociations. La dissociation reste peu étudiée, même en théorie de l'argumentation (van Rees, 2009), très peu prise en charge par l'analyse computationnelle.
5. **Des textes savants, lus aussi comme des sources.** L'*argument mining* travaille surtout sur des textes courts. Le genre visé ici est l'article de sciences humaines et sociales, avec ses actants et ses citations au statut ambigu. L'outil s'applique aussi au texte argumentatif pris comme source : un traité de droit international du XIXe siècle ou un article de la *Revue historique* servent l'histoire du droit ou celle des sciences humaines. C'est pourquoi les exemples du dépôt sont empruntés au domaine public. Au-delà de 5 000 mots environ, mieux vaut travailler section par section (supra).

# Enjeux

L'un des enjeux est d'éprouver jusqu'où l'on peut codifier, puis formaliser, des opérations de métier, au point de les détacher de leur porteur et de les faire circuler. Nous partons en effet de l'idée que l'IA est une forme d'industrialisation rapide de la production des connaissances. C'est la logique même de la taylorisation, qui sépare la conception de l'exécution, et nous cherchons à cerner ici jusqu'où elle s'applique à ce domaine. Une différence est que la séparation passe ici entre des humains qualifiés et des exécutants machiniques.  L'hypothèse, ou l'espoir, est que l'explicitation des grilles et la production de sorties auditables et manipulables laissent à l'humain la conduite du travail, et favorisent à la fois l'activité réflexive et la transmission des gestes et des normes du métier, enchâssés dans les valeurs scientifiques qui les accompagnent.

**Ce que le dispositif s'efforce de préserver.** *L'auditabilité* : chaque élément d'une lecture peut être vérifié dans le texte. *La contestabilité* va plus loin que l'auditabilité : il ne s'agit plus seulement de vérifier une lecture, mais de pouvoir la contredire. Une relation, une qualification ou un ancrage peuvent être discutés isolément, sans rejeter l'ensemble. La contestation porte sur une lecture donnée, enregistrée et citable, et non sur le texte lui-même. De même, une divergence entre deux grilles n'est d'abord qu'une question : seul le retour au texte permet d'y voir une tension qui lui soit propre. La confrontation se termine d'ailleurs par des questions adressées au lecteur. S'il répond, par exemple qu'une citation est un document et non un appui, l'outil corrige la lecture et indique ce que cette correction change aux accords et aux tensions relevés. La critique fait ainsi partie de la procédure, ce qui rejoint le scepticisme organisé de Merton. *La traçabilité de la preuve* : chaque énoncé renvoie à un passage, ce qui transpose l'exigence de la note en bas de page. *L'explicitation des présupposés* : les grilles sont déclarées, et non enfouies dans la grille par défaut d'un modèle. *Le pluralisme interprétatif et l'honnêteté sur l'incertitude* : plusieurs lectures plutôt qu'un oracle. *La comparabilité*, donc la possibilité d'une cumulativité : des plans fixes permettent de comparer les textes. *Le communalisme* (Merton) : les procédures sont publiées sous licence ouverte. *Une responsabilité attribuable* : le dispositif permet de distinguer ce qui vient de la procédure, ce qui vient du modèle et ce que le chercheur a tranché. *L'autonomie du chercheur*, qui conçoit les grilles, décide de ce qui compte comme divergence et garde le jugement là où les lectures se contredisent. Format et architecture permettent en effet très simplement à un chercheur visant particulièrement un type de texte de forger et d'ajouter ses propres grilles (ou skills).

**Ce qu'il ne préserve pas, ou menace.** *La reproductibilité* : tant que l'exécution dépend d'un modèle propriétaire dont les versions ne sont pas archivées, on ne fait que documenter une expérience qu'on ne pourra reproduire. Les essais sur modèles ouverts et locaux permettent d'explorer les conditions de possibilité de la reproductibilité. *L'indépendance* : le chercheur dépend d'un fournisseur, pour ses outils comme pour les textes qu'il lui confie. *La formation lente du jugement* : le jugement se forme en faisant soi-même, laborieusement, ce que l'outil fait immédiatement. L'outil peut dispenser de l'apprentissage des techniques critiques, comme le servir.

L'appropriation réflexive de ces outils par les chercheurs semble encore possible. Les formats sont simples et lisibles (des fichiers texte), des modèles ouverts existent, et les pratiques ne sont pas figées. Cette fenêtre peut se refermer si les usages se stabilisent autour d'outils fermés avant que les chercheurs n'aient construit les leurs, ce qui à notre sens justifie l'usage de modèles frontières pour prototyper ceux-ci.

# Statut de la formalisation

L'outil est, à ce stade, un bricolage expérimental au sens que Lévi-Strauss donne à ce terme. Sa fonction est de matérialiser une intuition pour en éprouver la pertinence sur un objet manipulable.

La formalisation qui suit ne décrit donc pas l'outil tel qu'il fonctionne dans cette version. Elle a la fonction d'un idéal-type (Weber, 1965 [1904]) et d'un langage. Le formalisme fournit ici une heuristique et un horizon guidant les développements autant que les échanges autour de l'objet. Le schéma donne la version minimale effectivement utilisée : plusieurs graphes typés, un substrat de pages ou de paragraphes et des ponts d'alignement.

![Schéma du graphe : chaque grille produit une couche d'objets typés ; toutes les couches s'ancrent dans les mêmes paragraphes ; elles ne communiquent que par ces ancrages et par un vocabulaire pivot. Le régime de preuve est une couche locale, propre aux textes d'historiens.](schema-graphe.png)

Dans la terminologie de Kivelä et al. (2014), le texte analysé est un **réseau multicouche non aligné, à couplage inter-couches non diagonal**.

**Segments.** Le texte est découpé en unités ancrées, pages ou paragraphes :
$$S = \{s_1, \dots, s_n\}$$

**Couches.** Chaque grille $g$ produit ses propres nœuds et des arêtes typées :
$$G_g = (V_g, E_g), \qquad E_g \subseteq V_g \times V_g \times T_g$$
Les ensembles de nœuds ne se recouvrent pas (énoncés de la carte argumentative, accords et dissociations de Perelman, traces et affirmations du régime de preuve) : c'est ce qui fait un réseau **non aligné**.

**Ancrage.** Chaque nœud renvoie aux segments qu'il couvre ; c'est, avec le vocabulaire pivot, la seule chose que les grilles ont en commun :
$$\alpha_g : V_g \to \mathcal{P}(S) \setminus \{\varnothing\}$$

**Couplage.** Deux nœuds de grilles différentes sont couplés quand leurs ancrages se recouvrent assez ($\theta$ étant un seuil) :
$$u \in V_g,\ v \in V_h,\ g \neq h : \quad u \sim v \iff \frac{|\alpha_g(u) \cap \alpha_h(v)|}{|\alpha_g(u) \cup \alpha_h(v)|} \geq \theta$$
Le couplage relie des nœuds **distincts** : il est **non diagonal**.

**Projection et pivot.** Comme les nœuds diffèrent, on compare ce que chaque grille dit d'une même paire de segments, en projetant chaque arête sur les segments que couvrent ses extrémités :
$$\pi_g(s, s') = \{\, t \in T_g \mid \exists\, (u, v, t) \in E_g,\ s \in \alpha_g(u),\ s' \in \alpha_g(v) \,\}$$
Chaque grille traduit ses types de relations vers le pivot par une application partielle $\rho_g : T_g \rightharpoonup P$, ce qui fait une table par grille au lieu d'une table par paire de grilles. Les types de nœuds sont traduits de la même manière. Deux étiquettes de grilles différentes sont équivalentes quand elles ont la même image dans $P$. Ce qui ne se traduit pas est déclaré « non projetable » par chaque grille et n'entre pas dans la comparaison.

**La couche de la preuve.** Ses nœuds sont des traces, des médiations et des affirmations. Soit $T(c)$ l'ensemble des traces qui portent l'affirmation $c$, et $t \rightsquigarrow o$ la relation « $t$ est $o$, ou en dérive, directement ou non ». L'affirmation $c$ est une fausse convergence possible quand deux de ses traces ont une origine commune :
$$\mathrm{FC}(c) \iff \exists\, t_i, t_j \in T(c),\ t_i \neq t_j,\ \exists\, o : \ t_i \rightsquigarrow o \ \text{et}\ t_j \rightsquigarrow o$$

**Classement.** Sur une paire de segments, cinq cas se présentent. Une seule grille la qualifie : zone peu couverte. Deux grilles la qualifient par le même type pivot, quels que soient leurs mots : accord. Leurs types pivot diffèrent, mais l'écart tient à la manière dont chaque théorie découpe son objet : divergence de grille, signalée sans plus. Leurs types pivot diffèrent et le passage autorise réellement les deux lectures : tension candidate, soumise au lecteur. Une relation attendue manque partout, comme une question sans réponse ou une annonce non reprise : absence. Constater un écart entre deux grilles pourrait se calculer. Dire s'il tient à leur vocabulaire ou au texte lui-même relève de l'interprétation. L'outil propose, le lecteur juge.

**État actuel.** En version 1, cet alignement n'est pas calculé : c'est le modèle qui orchestre la confrontation qui le fait, en lisant les sorties vérifiées des grilles.

# Limites de la version 1

- **Un seul modèle.** Les lectures sont cloisonnées, mais si elles proviennent du même modèle, les accords peuvent refléter un biais commun.
- **Une reproductibilité limitée.** Les versions du modèle changent sans être archivées. Une lecture ne peut pas être réexécutée à l'identique, et sa stabilité d'une exécution à l'autre reste à établir.
- **L'hypothèse centrale n'est pas validée.** Il faudra vérifier que les tensions candidates tombent là où des lecteurs experts, indépendamment, situent les difficultés du texte.
- **Le régime de preuve décrit, il ne vérifie pas.** Il relève ce que le texte dit de ses sources et ce qu'il en fait. Il ne consulte ni les archives ni les éditions. Les jugements sur l'indépendance des sources et sur l'adéquation de la modalisation sont des reconstructions par le biais d'inférences contestables.
- **Des listes fermées, forcément incomplètes.** Les listes fixes qui composent les skills rendent les lectures comparables, mais aucune ne couvre toutes les pratiques historiennes. La catégorie « autre » sert à le signaler, pas à le résoudre.
- **Les grilles et le préréglage orientent.** Proposer des grilles selon le genre du texte, c'est déjà décider de ce qu'on y cherchera, et une grille ne signale pas ce qu'elle ne sait pas voir. Celles-ci codifient une conception du métier d'historien, celle de leur auteur et des traditions dont il se réclame. Qu'il juge pertinent ce qu'elles relèvent ne suffit donc pas à les valider : il y faudra des lecteurs indépendants, et des grilles venues d'ailleurs.
- **La portabilité reste à éprouver.** Les skills suivent le format ouvert *Agent Skills* ; des agents libres peuvent les exécuter avec un modèle local, ce qui permettrait aussi de traiter des textes inédits sans les confier à un service tiers. La qualité du résultat sur un modèle à poids ouverts reste à établir.

# Horizons

**Stabilité.** Relu plusieurs fois avec la même grille, un même texte ne donne pas deux fois le même graphe. Certaines des informations que portent les graphes sont stables, les graphes complets ne le sont pas à ce stade. Le relevé de ce sur quoi repose une affirmation (une pièce, un travail de seconde main, aucune trace indiquée) revient d'une lecture à l'autre. Le nom donné au raisonnement (indice, déduction, recoupement) varie davantage, et le détail des liens entre énoncés plus encore.

Une carte n'est donc pas la description du texte, mais une lecture possible, offerte au travail et à la discussion. C'est la fonction même de l'outil, qui ne tient pas l'interprétation pour un résultat mais pour le produit d'un processus. Interpréter, c'est ici passer du texte à la carte et revenir de la carte au texte, et c'est dans cet aller et retour, plus que dans la carte elle-même, que quelque chose se comprend. Qu'il s'agisse de mettre à l'épreuve un texte en cours d'écriture ou de faire travailler des étudiants sur un texte classique, chaque lecture propose des prises, que le lecteur, texte en main, accepte, déplace ou refuse. Toute variation n'est pas pour autant une interprétation : une part tient au hasard de l'exécution, et c'est au lecteur, revenant au texte, de faire le partage. Le texte, les cartes et le commentaire qu'on en tire sont également faits de signes. Tout y est discutable, et tout y demande un travail.

**La question distincte des métriques.** Compter suppose un autre usage, et d'autres exigences. Il ne s'agit plus d'éclairer un texte pour un lecteur qui l'a en main, mais d'en comparer beaucoup, que personne ne relira tous d'aussi près, pour décrire par exemple des manières d'argumenter, d'administrer la preuve et leurs transformations. Ce serait un instrument de recherche, et non plus un outil métier. La stabilité, simplement souhaitable dans le premier cas, devient ici une condition, de même que l'usage d'un modèle que l'on puisse conserver et réexécuter.

Nos premiers essais, menés avec Claude, indiquent que la répartition des appuis de la preuve permet d'ordonner vingt-cinq textes d'historiens de manière stable. Un graphe simplifié, qui ne retient que les paragraphes et les liens d'appui entre eux, semble également conserver sa forme d'une lecture à l'autre : la longueur des chaînes d'appui, la distance entre les paragraphes liés, la manière de prouver avant ou après avoir énoncé sa thèse. Ce dernier résultat reste à confirmer sur des modèles ouverts. Une lecture qui se répète n'est pas pour autant une lecture juste, et une mesure ne donnera jamais qu'un signal, plus pauvre que la lecture fine, qui dit où regarder et non ce qu'il faut voir. Nous ne livrons donc aucune métrique dans cette version.

**Portabilité.** Les grilles ont été mises au point avec un modèle commercial. Nous en avons éprouvé certaines, par des scripts distincts des plugins, sur deux modèles ouverts, Gemma 4 (31 milliards de paramètres) et Qwen 3.8 (27 milliards), exécutés sur un ordinateur personnel. Sur huit textes, Gemma ordonne les appuis de la preuve à peu près comme Claude. D'autres catégories, plus fines, se perdent. Sur une grille expérimentale repérant douze gestes d'écriture, cinq seulement tiennent sur les deux modèles ouverts. L'exécution locale est donc possible, mais elle est lente, et ne produit pas de résultats équivalents à ce stade. Elle reste notre horizon : un modèle ouvert peut être conservé, ce qui rend l'expérience reproductible, et il permet de travailler sur des textes inédits sans les confier à un tiers.

**Articulation avec la lexicométrie.** Les mesures lexicométriques sont déterministes. Elles offrent ainsi un point de comparaison à des lectures qui, elles, varient. Un trait relevé par une grille et qui suit des marqueurs attendus (connecteurs adversatifs, modalisateurs, formules de réserve) gagne en solidité. Un trait sans corrélat lexical signale soit une structure que le lexique ne voit pas, soit du bruit. On peut aussi imaginer un partage du travail, où la lexicométrie désigne dans un vaste corpus les textes à lire, et où les grilles aident à comprendre ce que recouvrent les écarts. Rien de cela n'a encore été essayé.

**D'autres gestes.** Le dispositif est fait pour accueillir d'autres grilles. Deux chantiers sont ouverts. Le premier est la *stratigraphie de la critique*, présentée plus haut, qui n'est pas livrée parce qu'elle n'est pas assez stabilisée. Le second porte sur les gestes herméneutiques de l'histoire de l'Antiquité, là où les sources sont rares, fragmentaires et transmises par des intermédiaires : situer un témoignage, établir ce que désigne un terme, reconstituer l'usage qu'un historien fait d'une source, suivre ce qu'une décision de lecture entraîne dans les conclusions. Des prototypes existent, ils demandent à être éprouvés.

# Usages de l'IA

La première section de cette note a été écrite par l'auteur. Les sections suivantes ont été rédigées en partie à l'aide de Claude opus 5.5, à partir des échanges, des essais et des documents du projet, puis reprises et corrigées par l'auteur. Les lectures présentées en exemple ont été produites par les outils du dépôt, exécutés avec Claude Opus 5.5. L'auteur a retenu, modifié ou écarté chaque proposition, et répond seul du texte publié.
Les grilles ont été conçues par l'auteur ; leur mise en forme et les scripts ont été réalisés avec l'aide du même modèle.

# Références {-}

- Agent Skills, spécification ouverte : <https://agentskills.io/>
- Barthes, Roland. 1970. *S/Z*. Paris : Seuil.
- Chen, Yanda, et al. 2025. « Reasoning Models Don't Always Say What They Think ». arXiv. <https://arxiv.org/abs/2505.05410>
- Denzin, Norman K. 1970. *The Research Act*. Chicago : Aldine.
- Duval, Raymond. 1993. « Registres de représentation sémiotique et fonctionnement cognitif de la pensée ». *Annales de didactique et de sciences cognitives* 5 : 37-65.
- Gardin, Jean-Claude. 1979. *Une archéologie théorique*. Paris : Hachette.
- Gardin, Jean-Claude. 1991. *Le Calcul et la raison. Essais sur la formalisation du discours savant*. Paris : Éditions de l'EHESS.
- Goody, Jack. 1979 [1977]. *La Raison graphique. La domestication de la pensée sauvage*, Paris : Minuit.
- Habernal, Ivan, et Iryna Gurevych. 2017. « Argumentation Mining in User-Generated Web Discourse ». *Computational Linguistics* 43 (1) : 125-179. doi:10.1162/COLI_a_00276.
- Kivelä, Mikko, et al. 2014. « Multilayer networks ». *Journal of Complex Networks* 2 (3) : 203-271.
- Lavisse, Ernest. 1888. « La Bataille de Bouvines ». *Journal des débats*, 13 et 16 décembre.
- Lévi-Strauss, Claude. 1962. *La Pensée sauvage*. Paris : Plon.
- Li, Hao, et al. 2025. « Large Language Models in Argument Mining: A Survey ». arXiv. <https://arxiv.org/abs/2506.16383>
- Merton, Robert K. 1973 [1942]. « The Normative Structure of Science ». Dans *The Sociology of Science*. Chicago : University of Chicago Press.
- Mohr, John W., Robin Wagner-Pacifici et Ronald L. Breiger. 2015. « Toward a computational hermeneutics ». *Big Data & Society* 2 (2). doi:10.1177/2053951715613809.
- Musi, Elena, et al. 2018. « A Multi-layer Annotated Corpus of Argumentative Text ». *LREC 2018*. <https://aclanthology.org/L18-1258/>
- Najera, Aisha, et al. 2026. « When Models Disagree: Rethinking LLM Evaluation for Public Comment Analysis ». arXiv. <https://arxiv.org/abs/2605.29025>
- Perelman, Chaïm, et Lucie Olbrechts-Tyteca. 1958. *Traité de l'argumentation. La nouvelle rhétorique*. Paris : PUF.
- Reichenbach, Hans. 1938. *Experience and Prediction*. Chicago : University of Chicago Press.
- Stede, Manfred, et al. 2016. « Parallel Discourse Annotations on a Corpus of Short Texts ». *LREC 2016*. <https://aclanthology.org/L16-1167/>
- Toulmin, Stephen. 1958. *The Uses of Argument*. Cambridge : Cambridge University Press.
- Toulmin, Stephen. 1972. *Human Understanding*. Vol. 1, *The Collective Use and Evolution of Concepts*. Princeton : Princeton University Press.
- van Rees, M. Agnes. 2009. *Dissociation in Argumentative Discussions. A Pragma-Dialectical Perspective*. Berlin : Springer.
- Vico, Giambattista. 1993 [1710]. *De l'antique sagesse de l'Italie*. Traduit du latin par Jules Michelet, présentation et notes de Bruno Pinchard. Paris : Flammarion (GF).
- Weber, Max. 1965 [1904]. « L'objectivité de la connaissance dans les sciences et la politique sociales ». Dans *Essais sur la théorie de la science*. Traduit de l'allemand par Julien Freund. Paris : Plon.
- Xu, Yinuo, et David Jurgens. 2026. « Beyond Consensus: Perspectivist Modeling and Evaluation of Annotator Disagreement in NLP ». arXiv. <https://arxiv.org/abs/2601.09065>

