# TP1 · Retrouver un article dans le nuancier

Ce travail pratique (TP1, séance 1 des TP) est individuel. Il dure 180 minutes, soit 3 heures. Un styliste demande le satin qui porte la référence 147. Le catalogue est trié par numéro. Vous devez dire si la référence existe, rendre le nom de l’article et expliquer combien de fiches vous avez consultées. Matériel dans le dossier du laboratoire : `data/references.csv`, le carnet étudiant TP1 et l’onglet « Nuancier » du laboratoire.

Le fichier `data/references.csv` est un tableau CSV (*comma-separated values*) : une ligne par observation, avec un séparateur entre les colonnes. Le carnet Python contient des cellules que l’on peut exécuter une à une.

## Les gestes de départ

Asseyez-vous devant huit cartes posées face cachée. Chaque carte porte au verso le code et le nom d'une matière. Une personne connaît le code recherché ; une autre ne retourne que les cartes que votre procédure lui indique. Décider dans quel ordre les retourner, puis dans quel cas s'arrêter, forme déjà un algorithme. Le programme Python arrive quand vous pouvez expliquer ces gestes sans montrer l'écran.

Les numéros du nuancier (104, 108, …) sont des références. Un indice est une position, comptée à partir de zéro. Dans cette recherche exacte, on teste les deux extrémités de l’intervalle [g, d] ; g signifie gauche et d droite. Si g = d, il reste encore une carte à tester. Cela se distingue de la recherche d’une longueur dans le TD, où la borne droite était exclue.

Une lecture correspond à une carte retournée. Le journal des lectures permet à une autre personne de vérifier non seulement la réponse mais aussi le chemin suivi. Par exemple, sur quatre cartes 4, 9, 13 et 20, chercher 9 de gauche à droite retourne les cartes 4 puis 9. On rend la position 1 et une trace de deux lectures. Le code 9, la position 1 et le nombre 2 ne se substituent pas les uns aux autres.

## Avant de programmer · 25 min

Une référence est un identifiant. Deux tissus de teintes proches peuvent avoir des références éloignées. Les huit fiches, dans l’ordre du fichier, sont les suivantes.

| Référence | 104 | 108 | 115 | 126 | 133 | 147 | 152 | 168 |
|---|---|---|---|---|---|---|---|---|
| Article | Voile écru | Popeline sauge | Jersey corail | Twill ardoise | Molleton sable | Satin prune | Denim indigo | Lin naturel |

1. Sur papier, numérotez les positions de 0 à 7. Repérez la position de 147. Quelle réponse donneriez-vous pour 146 ?
2. Écrivez le contrat de votre fonction. Identifiez l’entrée, les deux sorties et le sens d’une sortie vide. Distinguez la position d’une fiche et la référence écrite dessus.
3. Fixez la règle de mesure. Chaque lecture d’une fiche compte pour une consultation, même si plusieurs comparaisons utilisent ensuite la valeur lue.

## Parcourir le catalogue · 40 min

Écrivez `recherche_lineaire(references, cible)`. Commencez avec une trace vide. Lisez les références de gauche à droite. Ajoutez la référence lue à la trace. Arrêtez dès que la référence est égale à la cible. Si la liste finit avant de la trouver, rendez `None` et la trace. Utilisez `enumerate` pour lire ensemble la position et la valeur. Faites une première exécution avec 147, puis une avec 146. Consultez le nom de l’article dans la seconde colonne uniquement si la réponse contient une position.

## Réduire la zone de recherche · 45 min

Écrivez `recherche_dichotomique(references, cible)`. Appelez « gauche » et « droite » les deux positions encore possibles aux extrémités, bornes incluses. Tant que gauche est inférieur ou égal à droite, lisez la fiche du milieu. En Python, `(gauche + droite) // 2` donne un milieu entier, arrondi vers le bas. Si la valeur est trop petite, quelle position devient la première candidate ? Que faire si elle est trop grande ? Pourquoi la boucle finit-elle, même lorsque la cible est absente ? Complétez cette trace avant de lancer le programme.

| Cible | Gauche au départ | Droite au départ | Première référence consultée | Suite à calculer |
|---|---|---|---|---|
| 147 | 0 | 7 | 126 | Positions restantes et résultat |
| 146 | 0 | 7 | 126 | Positions restantes et résultat |

## Tester et mesurer · 45 min

Créez cinq tests vérifiant la position rendue par les deux fonctions : liste vide, premier article, dernier article, référence absente entre deux fiches, liste à une fiche contenant la cible. Dans le laboratoire, essayez 104, 147, 168 et 146. Notez le nombre de consultations de chaque méthode. Faites une prédiction pour 999 avant d’afficher la trace. Que pouvez-vous dire d’un catalogue de 1 024 références ? Comptez des fiches, pas des secondes.

## Expérience facultative · Chronométrer la recherche

Sur des catalogues triés de 32, 128 puis 1 024 références paires, cherchez une référence impaire supérieure à la plus grande fiche. Prévoyez le nombre de lectures de chaque méthode. Dans le carnet, exécutez la cellule « Expérience facultative », ou lancez `python python/tp1_chrono.py` depuis le laboratoire. Le programme construit chaque catalogue avant la mesure. Pour chaque méthode, il chronomètre cinq séries de 200 appels sur le même catalogue. Relevez les temps en microsecondes par appel. Le symbole µs signifie microseconde. Un million de microsecondes font une seconde. La méthode qui lit le moins de fiches est-elle toujours la plus rapide dans vos mesures ?

## Restituer · 25 min

Remettez votre carnet exécuté, votre tableau de traces pour 147 et 146 et vos cinq tests. Expliquez en trois phrases pourquoi le tri est indispensable à la seconde méthode. Proposez un contrôle simple à faire lorsque le magasin importe un nouveau catalogue. Indiquez une limite de la mesure choisie.

### Aides pour écrire le premier programme

Recopiez les instructions ci-dessous en phrases avant de les traduire. Pour la recherche de gauche à droite, la fiche à lire est toujours celle qui suit. Pour la recherche au milieu, c'est la valeur que vous venez de lire qui détermine la prochaine position. Dans les deux cas, ajoutez la valeur à la trace *juste après sa lecture*, même si elle est la bonne.

```text
RECHERCHE DE GAUCHE À DROITE
    DÉMARRER avec une feuille de trace vide
    POUR chaque fiche dans l'ordre
        COPIER la référence lue sur la feuille
        SI elle correspond à la demande
            RENDRE sa position et la feuille, puis terminer
    RENDRE « absente » et la feuille
```

Écrivez ensuite votre propre jeu d'instructions pour la recherche au milieu. Pour trouver le nombre entier entre deux bornes, additionnez les bornes, divisez par deux et gardez la partie entière. Sur les indices 1 à 4, cela donne 2. Quand la cible est plus grande que la valeur lue, elle ne peut être ni sur cette fiche, ni avant celle-ci. Écrivez la nouvelle borne d'un seul côté. Une fois la feuille remplie pour 147, recommencez avec une cible qui manque pour vérifier que vous savez également vous arrêter sans résultat.

### Se repérer dans le carnet

Une cellule de texte explique ou pose une question. Une cellule de code accepte des instructions. Pour partir des mêmes données que votre voisin, exécutez les cellules dans leur ordre d'apparition. La cellule contenant les huit références est déjà prête. La fonction est définie par `def`, puis son nom. L'instruction `return` arrête cette fonction et transmet sa réponse à la cellule qui l'a appelée. Si vous modifiez une fonction, exécutez de nouveau sa cellule avant de rejouer le test.

| Expression à prédire sur papier | Question à se poser |
|---|---|
| `references[0]` | Quelle valeur porte la première fiche ? |
| `references[5]` | La position 5 est-elle la cinquième ou la sixième fiche ? |
| `len([126, 147])` | Combien de valeurs a-t-on enregistrées ? |
| `(4 + 7) // 2` | Quelle position sera lue dans cet intervalle ? |
| `None` | Comment représenter une absence sans la confondre avec la première position ? |

Pour dépanner votre code, affichez `gauche`, `droite` et `milieu` avant chaque lecture sur huit fiches. Si la même ligne se répète, vérifiez que le milieu vient de sortir de la zone à examiner. Évitez d'afficher toute la trace à l'intérieur de l'expérience de chronométrage : vous mesureriez aussi le temps d'écriture sur l'écran.

## Défi de parcours · Wearable · retrouver le bon capteur d'un vêtement connecté

En prolongement, après le travail commun.

Un prototype possède quatre capteurs cousus. Les codes imprimés sur leurs étiquettes sont `"S02"`, `"S07"`, `"S11"`, `"S20"`, triés dans cet ordre. On cherche la fiche de S11 pour rattacher une mesure d'étirement à sa position sur la manche. Quelles fiches lire par dichotomie avec deux bornes incluses ? Que répondre si la fiche est trouvée et que le champ « emplacement cousu » est vide ? Essayez ensuite un deuxième catalogue contenant deux S11, l'un au coude et l'autre au poignet. Décrivez le contrôle que le magasin devrait déclencher.

### Pour relire le manuel

Le § 4.1 du manuel de K. P. Tran (2026) aide à justifier le pas de dichotomie. Les §§ 5.2 et 5.8 éclairent deux choix de ce TP : compter les consultations d’une fiche, puis décider si le coût de préparation du catalogue doit entrer dans une comparaison.

## Corrigé détaillé

### Contrat et parcours

L’entrée est une liste de références entières et une cible. Une recherche rend la position ou `None`, puis la liste ordonnée des fiches réellement consultées. Une trace vide signifie qu’aucune fiche n’a été lue. La position 0 est valide, d’où le test `indice is not None`. Le 147 est à la position 5, qui désigne la sixième fiche, « Satin prune ». La référence 146 est absente.

```python
def recherche_lineaire(references, cible):
    trace = []
    for indice, reference in enumerate(references):
        trace.append(reference)
        if reference == cible:
            return indice, trace
    return None, trace
```

Le retour d’échec vient après la boucle. S’il était placé dans la boucle après le premier essai, toute cible autre que 104 serait déclarée absente.

### Découpage et mesures

Pour 147, le milieu de [0, 7] est 3 et porte 126. On garde [4, 7] ; le milieu 5 porte 147. Pour 146, on garde d’abord [4, 7], puis [4, 4], car 147 est trop grand. La fiche 4 porte 133. Les nouvelles bornes [5, 4] ne laissent aucune fiche. À chaque échec le milieu sort de la zone. Il reste strictement moins de fiches.

```python
def recherche_dichotomique(references, cible):
    gauche, droite = 0, len(references) - 1
    trace = []
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        valeur = references[milieu]
        trace.append(valeur)
        if valeur == cible:
            return milieu, trace
        if valeur < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return None, trace
```

| Cible | Position | Lectures linéaires | Trace dichotomique | Nombre |
|---|---|---|---|---|
| 104 | 0 | 1 | 126 → 108 → 104 | 3 |
| 147 | 5 | 6 | 126 → 147 | 2 |
| 168 | 7 | 8 | 126 → 147 → 152 → 168 | 4 |
| 146 | absente | 8 | 126 → 147 → 133 | 3 |
| 999 | absente | 8 | 126 → 147 → 152 → 168 | 4 |

La recherche linéaire lit au plus 1 024 fiches sur 1 024, contre 11 pour cette recherche dichotomique. Le premier article favorise ici le parcours linéaire. Sur une liste triée, une comparaison exclut toutes les valeurs situées du mauvais côté du milieu. Si des fiches changent de place, une référence présente peut alors être écartée. À l’import, on peut vérifier `references == sorted(set(references))` pour ce catalogue aux identifiants uniques. Le coût de ce contrôle et la lecture du fichier s’ajoutent au temps réel.

### Tests reproductibles

```python
for chercher in [recherche_lineaire, recherche_dichotomique]:
    assert chercher([], 147) == (None, [])
    assert chercher([104, 147, 168], 104)[0] == 0
    assert chercher([104, 147, 168], 168)[0] == 2
    assert chercher([104, 147, 168], 146)[0] is None
    assert chercher([147], 147) == (0, [147])
```

Une assertion compare le résultat du programme avec une valeur attendue établie avant l’exécution. Le compteur `len(trace)` mesure le nombre de consultations. Enregistrer toute la trace occupe de la mémoire. En exploitation, un simple compteur suffit si l’on souhaite seulement le nombre.


### Interpréter le chronométrage facultatif

La cible est plus grande que toute référence du catalogue. Le parcours linéaire lit donc 32, 128 et 1 024 fiches. Avec le milieu entier arrondi vers le bas et les bornes incluses, la dichotomie en lit respectivement 6, 8 et 11. Le script prend la médiane des cinq durées, divise par 200 pour obtenir des secondes par appel, puis multiplie par un million pour obtenir des microsecondes. Le chronomètre inclut les comparaisons, les boucles et la construction de la trace. La création du catalogue et l’affichage sont effectués hors mesure. Les durées dépendent de la machine, de la version de Python et de la charge en cours. Un nombre de lectures fixé ne détermine pas une durée universelle.

### Quand le coût de préparation devient-il intéressant ?

Une boutique change son catalogue chaque matin. Sur un modèle de coût pédagogique, préparer un index demande 9 000 opérations, lire une référence sans index en demande 500 en moyenne et chercher dans l’index en demande 10. Les trois nombres sont exprimés dans **la même unité de travail**. Ils illustrent un calcul de seuil et ne sont pas des durées observées sur nos huit articles.

Avec 15 demandes, le parcours coûte 15 × 500 = 7 500 opérations. Le choix indexé coûte 9 000 + 15 × 10 = 9 150. Avec 30 demandes, le parcours coûte 15 000 opérations et le choix indexé 9 300. Chaque demande fait économiser 490 opérations une fois la préparation payée. Il faut donc plus de 9 000 / 490, soit **au moins 19 demandes**, pour que l’index coûte moins cher dans ce modèle. À 18 demandes, les coûts sont 9 000 contre 9 180. À 19, ils sont 9 500 contre 9 190.

Si le catalogue reste utilisable plusieurs jours, additionner les demandes sur toute sa période de validité. S’il change après chaque coupe, le travail de mise à jour doit également être mesuré. Avant de recommander l’index à l’atelier, demander combien de recherches et de modifications il effectue réellement.

### Lire chaque position et vérifier la terminaison

Sur le catalogue fourni, les cinq expressions de la fiche de préparation donnent respectivement 104, 147 (sixième fiche), 2, 5 et la marque d'absence. Le code de la pièce et le numéro de sa case répondent à deux questions différentes. Le magasin peut ajouter une référence au début du catalogue : les positions changeront alors que les références cousues sur les articles resteront identiques.

| Cible 146 | Borne gauche | Borne droite incluse | Milieu | Valeur | Action |
|---|---:|---:|---:|---:|---|
| Tour 1 | 0 | 7 | 3 | 126 | 146 est plus grand ; commencer à 4 |
| Tour 2 | 4 | 7 | 5 | 147 | 146 est plus petit ; finir à 4 |
| Tour 3 | 4 | 4 | 4 | 133 | 146 est plus grand ; commencer à 5 |
| Fin | 5 | 4 | — | — | Plus de position possible ; rendre l'absence |

Le signe `<=` dans la condition de boucle garde le tour où les bornes valent toutes deux 4. Le remplacer par `<` ferait sauter cette dernière fiche. L'essai avec une seule fiche contenant la cible met immédiatement l'erreur en évidence. Dans le TD de la capsule Indigo, la borne de droite était au contraire *exclue* parce qu'on cherchait une position d'insertion. Les conventions changent ensemble : borne initiale, condition de boucle et règle de mise à jour. Mélanger deux conventions explique nombre de décalages d'une case.

### Une observation fausse qui aide à trouver une hypothèse

Supposons que l'on intervertisse deux cartons et que la suite devienne 104, 147, 115, 126, 133, 108, 152, 168. Une recherche de gauche à droite trouverait 147 à l'indice 1. La méthode du milieu lirait 126, 108, 152 puis s'arrêterait sans résultat. La première lecture de 126 a éliminé la moitié gauche, celle qui contenait pourtant 147. Le programme peut être bien transcrit tout en ayant reçu une entrée qui ne satisfait plus son contrat.

```python
catalogue_derange = [104, 147, 115, 126, 133, 108, 152, 168]
assert recherche_lineaire(catalogue_derange, 147)[0] == 1
assert recherche_dichotomique(catalogue_derange, 147)[0] is None
```

Ce deuxième résultat illustre l'effet du désordre. Après une importation, on peut refuser le catalogue tant qu'un contrôle d'ordre échoue. Si l'on décide de le trier, les numéros et les noms doivent suivre la **même** permutation. Trier seulement les numéros peut afficher le mauvais tissu à la bonne position.

### Transférer l'algorithme à une matériauthèque

Un laboratoire garde des éprouvettes marquées 204, 207, 212, 219 et 230. On demande si le numéro 212 est présent. La méthode de gauche à droite lit 204, 207, 212. La méthode du milieu lit 212 au premier tour. Les deux rendent la position 2. La valeur inscrite sur l'éprouvette est un identifiant. Si la prochaine question devient « quel matériau a la plus grande résistance ? », ce même ordre de numéros ne classe plus la grandeur demandée. Il faudrait une colonne de résistance mesurée et une règle pour les valeurs manquantes.

Un compte rendu précis peut tenir en trois phrases : « J'attendais 147 à la sixième ligne. Le parcours a lu six fiches et la dichotomie deux, sur ce catalogue déjà trié. Pour décider du temps de travail quotidien, il manque le coût d'actualisation du catalogue et la fréquence des recherches. » On peut alors répéter la mesure dans un autre atelier et comprendre quelle hypothèse vérifier.

### Solution du défi · Wearable · retrouver le bon capteur d'un vêtement connecté

Les indices disponibles vont de 0 à 3. Le premier milieu vaut 1, ce qui donne S07. La recherche continue entre 2 et 3 ; le milieu 2 donne S11. La fiche existe à l'indice 2. Un emplacement vide conduit à signaler « fiche trouvée, position à compléter ». Il est impossible d'attribuer automatiquement la mesure au coude ou au poignet. Deux S11 violent ici la règle d'unicité de l'identifiant. Faire vérifier l'étiquetage ou employer une clé composée documentée, par exemple vêtement et numéro de capteur si le numéro est unique **dans** chaque vêtement. Garder les codes comme chaînes conserve les zéros attribués par l'atelier. Si les numéros n'ont plus une longueur fixe, il faut annoncer et appliquer la même convention de tri lors de l'importation et de la recherche.
