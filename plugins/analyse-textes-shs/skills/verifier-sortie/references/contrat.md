# Contrat de grille (version 1)

Pour confronter deux lectures d'un même texte, par exemple sa carte argumentative et son régime de preuve, il faut pouvoir dire qu'elles parlent du même passage et comparer ce qu'elles en disent. Le contrat fixe donc ce que toute grille doit rendre : chaque constat est rattaché à une citation exacte et à son lieu dans le texte, sous une forme commune. C'est l'ancrage dans une topographie commune, et une forme commune des constats, qui permettent de confronter les lectures, de garder la possibilité aussi d'ajouter une nouvelle couche, propre à une discipline ou à un type de texte, qui s'articule avec les autres sans qu'on ait à les modifier.

Ce contrat permet de brancher sur le noyau `analyse-textes-shs` une grille de lecture définie ailleurs, par exemple dans une collection propre à un type de texte. Il fixe ce qui doit être commun à toutes les grilles, et seulement cela : **des ontologies locales, une infrastructure commune.**


Une grille garde ses propres objets, ses propres relations et ses propres critères de validité. Elle s'engage seulement sur quatre points :

1. déclarer son domaine de validité ;
2. ancrer chaque objet dans le texte, avec une citation littérale vérifiable ;
3. rendre une sortie au format commun ;
4. traduire ses types vers le vocabulaire pivot du noyau.

Le contrat n'impose ni une méthode de lecture, ni une forme de visualisation, ni un plan de note.

## 1. La déclaration : `grille.yaml`

Chaque skill qui se présente comme grille place un fichier `grille.yaml` à côté de son `SKILL.md` :

```yaml
contrat: 1
grille: regime-de-preuve            # nom de la skill
collection: preuve-historienne      # nom du plugin
version: 1.0.0
question: "Sur quelles traces repose ce que le texte tient pour établi ?"
domaine:
  valide_pour: ["articles d'histoire fondés sur des sources"]
  pauvre_pour: ["entretiens", "essais", "synthèses sans appareil de notes"]
  non_valide_pour: ["textes de fiction"]
portee: texte_entier                # ou : passages
objets:                             # type local -> type pivot
  affirmation_factuelle: enonce/fait
  trace: trace
relations:                          # relation locale -> relation pivot
  atteste: appuie                   # la trace (de) atteste le fait (vers)
  derive_de: derive_de
non_projetable:                     # ce que la grille relève sans équivalent pivot
  - "modalisation et son adéquation (gardée en attribut)"
visualisation: export/Regime-de-preuve-<texte>.html
```

La rubrique `non_projetable` est obligatoire, même vide. Elle dit honnêtement ce que la traduction vers le pivot fait perdre. La confrontation n'utilise que la partie projetable ; le reste reste consultable dans la sortie de la grille.

## 2. Le vocabulaire pivot

Le pivot est volontairement pauvre : il sert à comparer, pas à décrire. Chaque grille se traduit vers lui une fois pour toutes, ce qui fait une table par grille au lieu d'une table par paire de grilles.

### Types d'objets

| Pivot | Sous-types possibles | Exemples locaux |
|---|---|---|
| `enonce` | `these`, `these_intermediaire`, `donnee`, `accord_prealable`, `fait`, `interpretation`, `objection` | thèse (lecture synthétique), énoncé (carte argumentative), accord préalable (Perelman), affirmation factuelle (régime de preuve), conclusion (cartographie des dépendances) |
| `trace` | `archive`, `imprime`, `serie`, `temoignage`, `objet`, `donnee_auteur`, `secondaire` | trace (régime de preuve), pièce (gestes historiens) |
| `decision` | `lecture`, `application`, `restitution`, `choix_conceptuel`, `regle_de_passage` | décision de lecture (cartographie des dépendances) |
| `acteur` | — | actant (lecture synthétique) |

Un objet garde toujours son type local à côté de son type pivot.

### Relations

| Pivot | Sens | Attributs |
|---|---|---|
| `appuie` | A rend B plus acceptable | `groupe` : identifiant commun aux prémisses à admettre ensemble (arguments liés) ; des `appuie` sans groupe commun sont des raisons distinctes qui concourent |
| `conteste` | A rend B moins acceptable | — |
| `precise` | A restreint, qualifie ou spécifie B | — |
| `neutralise` | A désamorce B sans le réfuter (concession, dissociation) | `couple` pour une dissociation (apparence / réalité) |
| `derive_de` | A n'est pas indépendant de B (même source, même producteur, même édition) | — |

**Sens des relations.** Une relation va toujours de A vers B : `de` désigne A (ce qui appuie, conteste, précise, désamorce ou dépend), `vers` désigne B. Une trace qui atteste un fait s'écrit donc `"de": trace, "vers": fait`. Les types locaux portent un nom qui se lit dans ce sens (« T3 atteste F6 ») ; éviter les noms qui se lisent à rebours, comme « repose sur » (« F6 repose sur T3 » inverserait la flèche).

Toute relation peut porter un `scheme` local (cause/effet, analogie, autorité, e silentio…), qui n'est pas traduit.

### Attributs communs

| Attribut | Valeurs |
|---|---|
| `statut` | `explicite` (dit par le texte), `reconstruit` (par l'analyste), `attribue` (à un autre auteur que celui du texte) |
| `force` | `forte`, `faible`, `indeterminee` (facultatif) |
| `etat` | `retenu`, `suspendu`, `ecarte` (facultatif, pour les grilles qui révisent) |

## 3. La sortie commune

En plus de ses sorties propres (note, visualisation), chaque grille écrit un fichier `export/<grille>-<texte>.json` :

```json
{
  "contrat": 1,
  "grille": "regime-de-preuve",
  "collection": "preuve-historienne",
  "version_grille": "1.0.0",
  "texte": "Pirenne, Mahomet et Charlemagne (1922)",
  "ancrage": "paragraphe",
  "modele": "claude-opus-5-5",
  "date": "2026-12-07",
  "objets": [
    {
      "id": "F6",
      "type_local": "affirmation_factuelle",
      "type": "enonce/fait",
      "texte": "paraphrase courte de l'objet",
      "ancrage": "§12, n. 4",
      "citation": "mots exacts du texte, 25 mots au plus",
      "statut": "explicite"
    }
  ],
  "relations": [
    {
      "de": "T3", "vers": "F6",
      "type_local": "atteste", "type": "appuie",
      "statut": "explicite", "groupe": null, "scheme": "attestation directe"
    }
  ]
}
```

Règles :
- `id` est unique dans la sortie ; les relations ne renvoient qu'à des `id` présents.
- `ancrage` utilise le système déclaré en tête : `page` (« p. 12 », « p. 12, n. 3 ») ou `paragraphe` (« §14 »).
- `citation` reprend littéralement le texte analysé. Un objet `reconstruit` peut ne pas avoir de citation ; il doit alors avoir un ancrage.
- Une trace citée par le texte (une source) s'ancre à l'endroit où le texte la mentionne.
- Des champs supplémentaires sont permis ; ils ne sont pas comparés.

## 4. La vérification

Avant toute confrontation, la sortie passe par la skill `analyse-textes-shs:verifier-sortie`, qui contrôle :
- la conformité au format (champs obligatoires, types pivot connus, renvois des relations) ;
- la cohérence avec `grille.yaml` (types locaux déclarés) ;
- la présence de chaque citation dans le texte (exacte, approchée ou introuvable) ;
- l'accord entre l'endroit où la citation est trouvée et l'ancrage déclaré, quand le texte permet de le calculer.

Une citation introuvable n'invalide pas la grille : l'objet est signalé, et la confrontation ne l'utilise que comme objet non vérifié.

## 5. Ce que le contrat ne garantit pas

- Que la lecture soit juste. Il garantit seulement qu'elle est ancrée, comparable et contestable.
- Que la traduction vers le pivot soit neutre. Elle appauvrit toujours ; c'est pourquoi la rubrique `non_projetable` est obligatoire, et pourquoi la confrontation doit distinguer les tensions du texte des divergences de grille.
- Qu'une grille respecte le contrat parce qu'elle le déclare : seule la vérification le dit.

## 6. Versions

Le numéro de contrat ne change que si une grille conforme cesse de l'être. Ajouter un sous-type ou un attribut facultatif ne change pas la version.
