# TD1 · Du bon de coupe à un programme testable

Une commande de chemises arrive à Roubaix. Le patron demande une seule longueur continue. Deux chutes de 1,50 m, même de la bonne couleur, ne fournissent pas une pièce de 3 m sans couture. Toute la séance tient dans ce détail. Travail sur papier, puis vérification en Python. Durée 60 minutes.

## Avant de toucher au clavier

Posez deux bandes de papier de 15 cm sur la table. À l'échelle 1 pour 10, chacune représente une chute de 1,50 m. Placer les bandes bout à bout aide à voir la couture que le patron exclut. Sur chaque fiche, soulignez la quantité, entourez l'unité et encadrez le code de l'objet. La réponse attendue est le code d'un objet précis. Un nombre seul ne permettra pas de le retrouver.

Pour traduire les mots « teinte indigo, rouleau admis et assez long », posez trois questions indépendantes. Une réponse « non » à l'une des trois suffit à passer à la fiche suivante. Une fiche qui passe n'est encore qu'une possibilité ; il en reste peut-être une plus courte dans le tableau. Vous utilisez ici la même façon de travailler que pour choisir un récipient portant la bonne référence, disponible et de capacité suffisante.

## Le bon de coupe

Pour chaque rouleau, le magasin conserve sa référence, sa teinte, sa longueur libre en centimètres et son statut de contrôle. Les références sont uniques. Les longueurs sont des entiers positifs ou nuls. Un rouleau admis porte le statut « OK ». La demande porte sur 300 cm d'indigo. Le magasin souhaite réserver le rouleau admissible le plus court. À égalité, il prend la plus petite référence dans l'ordre alphabétique.

| Référence | Teinte | Longueur libre (cm) | Statut |
|:---|:---|---:|:---|
| R04 | indigo | 320 | OK |
| R02 | indigo | 300 | attente |
| R06 | écru | 300 | OK |
| R03 | indigo | 320 | OK |
| R07 | indigo | 290 | OK |

## Exercice 1 · Définir la demande (10 min)

1. Écrivez le résultat attendu sur le bon de coupe. Annotez chaque ligne écartée avec une raison.
2. Choisissez entre une liste, un ensemble de longueurs et un dictionnaire indexé par teinte pour conserver les cinq lignes. Dites ce que vous risquez de perdre avec un mauvais choix.
3. Écrivez le contrat de la fonction en trois phrases. Prévoyez le résultat quand aucune pièce ne convient.

## Exercice 2 · Suivre la mémoire du programme (15 min)

Un premier programme retient la première pièce admissible, puis remplace ce choix seulement s'il rencontre une pièce admissible strictement plus courte. Il filtre correctement la teinte et le statut. Tracez la meilleure référence après chacune des cinq lignes. Quelle ligne suffit à révéler son erreur ? Proposez un critère qui respecte simultanément longueur et départage. Expliquez le sens de « meilleur jusqu'ici » avant de passer à la ligne suivante.

## Exercice 3 · Écrire, puis mettre à l'épreuve (20 min)

Les lignes Python ont la forme `(reference, teinte, longueur, statut)`. Écrivez `choisir(lignes, teinte, besoin)`. Le besoin doit être un nombre entier strictement positif. Un appel avec zéro doit lever `ValueError`. Testez une longueur exactement égale au besoin, deux rouleaux à égalité dans l'ordre inverse, un stock vide et deux chutes trop courtes. Justifiez un test qui échouerait avec le programme de l'exercice 2.

## Exercice 4 · Choisir une recherche (15 min)

Pour une autre commande, le magasin fournit une liste déjà triée de longueurs de rouleaux admis, de la teinte demandée. Les références ne figurent pas dans cette liste. Les valeurs sont 290, 300, 320, 320 et 360 cm. Cherchez à la main la première valeur au moins égale à 315 cm. Utilisez deux bornes, `g=0` et `d=5`, et excluez toujours la borne de droite. À chaque tour, examinez l'indice entier `(g+d)//2`. Expliquez ce que donne la recherche pour 370 cm. Que faut-il conserver dans l'index pour retrouver le bon rouleau ?

### Feuille de trace à compléter

Un technicien peut tenir cette feuille avec un crayon pendant qu'un autre lit les fiches à voix haute. Le mot « avant » décrit la mémoire au début du tour. Le mot « après » décrit la mémoire transmise au tour suivant. Copier toute la fiche dans chaque case obscurcirait le calcul ; une référence suivie d'une longueur suffit.

| Fiche lue | Bonne teinte ? | Admise ? | Assez longue ? | Meilleur candidat avant | Après |
|---|---|---|---|---|---|
| R04 | oui | oui | oui | aucun | à compléter |
| R02 | | | | | |
| R06 | | | | | |
| R03 | | | | | |
| R07 | | | | | |

Pour rédiger votre réponse, inscrivez le rouleau, les centimètres restants et l'information qui ferait changer le choix. Un énoncé comme « le programme marche » peut être remplacé par deux lignes vérifiables : une entrée précise et la référence que vous attendiez *avant* le calcul. En séance, gardez dix minutes sur les vingt de l'exercice 3 pour exécuter vos tests. Pour revoir seul, refaites le problème en changeant uniquement le statut de R02.

## Défi de parcours · Design de matériaux · choisir une maille après relaxation

En prolongement, après le travail commun.

Une styliste doit couper un panneau de **300 cm utiles après relaxation**. L'atelier conserve pour chaque rouleau une mesure avant relaxation et le retrait observé dans le sens de coupe sur un échantillon de ce lot. Les trois lots sont admis, de même teinte, et le retrait est supposé uniforme pour ce calcul pédagogique.

| Référence de maille | Longueur avant relaxation (cm) | Retrait estimé |
|---|---:|---:|
| M01 | 310 | 4 % |
| M02 | 308 | 2 % |
| M03 | 300 | 0 % |

Quel critère de l'algorithme faut-il modifier ? Calculez la longueur utile et choisissez la plus courte pièce suffisante. À quel résultat arrive-t-on si l'on classe d'abord sur la longueur brute ? Si le retrait manque sur une quatrième fiche, écrivez ce que devrait faire votre programme. Pour travailler en groupe, une personne joue la styliste et l'autre propose un test qui lui ferait revoir le choix.

## Corrigé détaillé

### 1. De la phrase au contrat

R04 et R03 passent les trois filtres. R02 est encore en contrôle, R06 est écru, R07 manque de 10 cm. Il reste deux longueurs de 320 cm. R03 vient avant R04, on réserve donc R03 et 20 cm resteront après la coupe. Une liste de lignes convient, même si plusieurs longueurs sont égales. Un ensemble des seules longueurs perd l'identité, le statut et les répétitions. Un dictionnaire par teinte convient s'il conserve *une liste de rouleaux par teinte*. Affecter un seul rouleau à la clé « indigo » effacerait les précédents.

Le contrat fixe les données et le résultat. Entrée : des fiches valides et une longueur demandée entière strictement positive, exprimée en cm. Sortie : la référence de la plus courte pièce admise de la bonne teinte dont la longueur couvre le besoin, avec départage alphabétique. Retourner `None` si la recherche n'aboutit pas. Une demande non valide signale une erreur d'entrée distincte du manque de stock.

### 2. Trace et correction du critère

| Après la ligne | Programme initial | Avec départage | Explication |
|:---|:---|:---|:---|
| R04 | R04 | R04 | Premier candidat possible |
| R02 | R04 | R04 | Contrôle en attente |
| R06 | R04 | R04 | Teinte différente |
| R03 | R04 | R03 | Même longueur, référence plus petite |
| R07 | R04 | R03 | Pièce trop courte |

Associons à chaque candidat le couple `(longueur, reference)`. Python compare la première composante puis, en cas d'égalité, la seconde. Au départ, aucun rouleau n'a été lu. Si le nouveau rouleau échoue au filtre, l'ancien meilleur reste valide. S'il passe, la comparaison préserve le plus petit couple de toutes les lignes lues. Au terme du dernier tour, ces lignes constituent le stock entier. Voilà l'invariant de la boucle et la raison du résultat.

### 3. Implémentation de référence

Les données du magasin satisfont le contrat annoncé. La fonction contrôle la demande reçue.

```python
def choisir(lignes, teinte, besoin):
    if type(besoin) is not int or besoin <= 0:
        raise ValueError("Le besoin doit être un entier positif en cm.")
    meilleur = None
    for reference, couleur, libre, statut in lignes:
        if couleur == teinte and statut == "OK" and libre >= besoin:
            candidat = (libre, reference)
            if meilleur is None or candidat < meilleur:
                meilleur = candidat
    return None if meilleur is None else meilleur[1]
```

```python
def rouleau(ref, cm):
    return (ref, "indigo", cm, "OK")

assert choisir([rouleau("A", 300)], "indigo", 300) == "A"
assert choisir([rouleau("B", 320), rouleau("A", 320)],
               "indigo", 300) == "A"
assert choisir([], "indigo", 300) is None
assert choisir([rouleau("A", 150), rouleau("B", 150)],
               "indigo", 300) is None
try:
    choisir([], "indigo", 0)
except ValueError:
    pass
else:
    raise AssertionError("Une demande nulle aurait dû être refusée.")
```

Le deuxième test place volontairement B en premier. Un départage fondé sur l'ordre d'arrivée rendrait B. Le dernier cas de stock empêche une erreur de modélisation qui consisterait à additionner les chutes.

### 4. Recherche par dichotomie

Pour 315, le premier milieu est 2 (320). L'indice 2 peut être la réponse, donc on met `d=2`. Le milieu suivant est 1 (300). Il est trop petit, on met `g=2`. Les bornes se rejoignent à 2. C'est l'indice d'insertion et la valeur est 320. Pour 370, les milieux 2 puis 4 donnent chacun une valeur trop petite. L'indice final 5 désigne la fin de la liste. Il faut vérifier cette limite avant d'accéder à une valeur. Pour rendre une référence, indexer les couples (longueur, référence) par teinte parmi les rouleaux admis, et maintenir cet index à jour à chaque coupe ou changement de statut. Pour une seule petite commande, parcourir directement les cinq fiches évite ce travail préalable.

### Du tableau aux instructions que l'on peut dicter

La décision se construit en deux temps. On décide d'abord si la ligne entre dans la comparaison. On décide ensuite si elle remplace le candidat mémorisé. Le premier essai échoue si une seule des conditions est fausse. Un rouleau refusé ne peut faire disparaître un candidat déjà retenu.

```text
MÉMORISER « aucun candidat »
POUR chaque rouleau, en suivant l'ordre des fiches
    SI la teinte convient ET le contrôle est OK ET la longueur suffit
        SI aucun candidat n'a encore été retenu
            MÉMORISER ce rouleau
        SINON SI il est plus court que le candidat
            MÉMORISER ce rouleau
        SINON SI leurs longueurs sont égales et son code vient avant
            MÉMORISER ce rouleau
RENDRE la référence mémorisée, ou « aucune » si la case est vide
```

Dans la fonction Python de l'exercice 3, `meilleur` garde deux éléments. À la fin du premier tour, il contient `(320, "R04")`. Après R02 il contient encore le même couple. À la lecture de R03, la longueur reste 320, puis la comparaison porte sur les lettres et les chiffres de la référence. R03 passe devant R04. L'expression `meilleur[1]` lit le deuxième élément du couple : le premier porte l'indice 0. Le tableau permet de suivre le raisonnement même en remplaçant Python par un autre langage.

### Refaire le calcul sur l'unité et sur la logique

Le besoin écrit en mètres se convertit avant la boucle. Un mètre vaut 100 cm. Un ordre de 3,00 m demande donc 300 cm, et 3,20 m laissent 0,20 m après la coupe. Le programme qui compare 320 à 3 accepterait aussi un reste de 4 cm pour une commande de 3 m. Le type Python de ces deux nombres ne suffit pas à déceler l'erreur d'unité. Écrire « cm » dans le contrat et convertir à l'entrée rend l'erreur testable.

Si R02 passe seule du statut « attente » au statut « OK », les trois conditions deviennent vraies pour une pièce de 300 cm. Elle est désormais la plus courte pièce suffisante. Le bon de coupe porte R02 et le reste vaut 0 cm. Une règle qui écrirait `libre > besoin` garderait R03 malgré la nouvelle fiche. Remplacer `and` par `or` ferait aussi entrer R06 uniquement parce que son statut convient. Ces deux changements produisent des erreurs différentes et demandent deux tests différents.

### Écrire la seconde méthode sans risque de sortie de liste

```python
def premiere_longueur(largeurs, minimum):
    gauche = 0
    droite = len(largeurs)
    while gauche < droite:
        milieu = (gauche + droite) // 2
        if largeurs[milieu] < minimum:
            gauche = milieu + 1
        else:
            droite = milieu
    if gauche == len(largeurs):
        return None
    return gauche

longueurs = [290, 300, 320, 320, 360]
assert premiere_longueur(longueurs, 315) == 2
assert premiere_longueur(longueurs, 320) == 2
assert premiere_longueur(longueurs, 370) is None
assert premiere_longueur([], 300) is None
```

La zone est `[gauche, droite[`, ce qui se lit « de gauche inclus à droite exclu ». Quand une valeur est suffisante, on garde sa position comme borne de droite car une réponse plus à gauche reste possible. L'invariant comporte deux parties. Tous les indices strictement avant `gauche` portent une valeur insuffisante. À partir de `droite`, les valeurs qui existent sont suffisantes. Ces phrases sont vraies au départ puisque personne ne se trouve en dehors de la liste. Une moitié est éliminée en préservant les deux phrases, grâce à l'ordre croissant. Quand les bornes se rencontrent, ces phrases désignent la première valeur suffisante ou la fin du catalogue.

Si un laboratoire de matériaux remplace les rouleaux par des éprouvettes dont les longueurs utiles sont 290, 300, 320, 320 et 360 mm, la même recherche rend l'indice 2 pour un besoin de 315 mm. La condition d'admissibilité doit cependant porter sur les éprouvettes valides pour l'essai envisagé. Le programme ne peut pas savoir seul qu'une éprouvette est déjà entaillée.

### Solution du défi · Design de matériaux · choisir une maille après relaxation

Pour un retrait de 4 %, 96 cm restent sur 100 cm initiaux. M01 donne 310 × 0,96 = 297,6 cm ; elle échoue. M02 donne 308 × 0,98 = 301,84 cm, M03 donne exactement 300 cm. M03 permet une coupe suffisante, avec le plus petit reliquat prévu. Classer directement sur les longueurs brutes suffisantes donne ici aussi M03 ; cette coïncidence ne valide pas la règle. Pour le montrer, retirez M03 de l'essai puis remplacez la longueur brute de M01 par 307 cm. Une règle fondée sur le brut choisirait M01 (307 < 308), alors qu'il ne reste que 294,72 cm utilisables sur M01 et 301,84 cm sur M02. Ce contre-exemple isole le rôle du retrait. Une fiche sans retrait mesuré peut être signalée pour vérification avant attribution. La marge de sécurité, si elle existe dans l'atelier, doit être annoncée et intégrée au besoin.
