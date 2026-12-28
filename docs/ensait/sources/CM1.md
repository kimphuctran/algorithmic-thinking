# CM1 · Combien de mètres puis-je promettre à la coupe ?

Durée en classe : 60 minutes. Mise en situation 5 min, lecture d'un journal 15 min, traduction en Python 15 min, choix des structures 10 min, exercices et mise en commun 15 min. Manuel de Kim Phuc Tran, chapitres 1 à 3.

Dans ce premier cours magistral, h signifie heure et min minute. R17 est le nom du rouleau que le magasin suit tout au long de la séance.

À 9 h, la coupe demande 15 mètres du rouleau R17 pour une série de vestes. Le magasin en compte 24. Faut-il accepter ? Douze de ces mètres attendent le résultat d'un contrôle. Pour répondre, il faut savoir ce que le nombre 24 désigne. À la fin de la séance, vous saurez écrire une règle, la suivre sur papier et construire un essai qui distingue deux interprétations du stock.

## Décomposer la phrase « on en compte 24 »

Prenez deux coupelles vides et une poignée de jetons. Un jeton représente un mètre. Inscrivez « admis » sur la première, « en attente » sur la seconde. Pour simuler une coupe, retirez les jetons de la première coupelle. À la fin du calcul, il sera possible de verser les deux coupelles dans une boîte pour compter tout ce qui reste dans la salle. Si vous les mélangez avant d’avoir répondu à la coupe, vous perdez l’information qui vous intéresse.

Une question de laboratoire possède la même structure. Six échantillons arrivent et deux ont déjà leur fiche de mesure validée. « Combien sont arrivés ? » et « Combien le service peut-il employer aujourd’hui ? » appellent deux décomptes. Commencez par écrire une phrase contenant le verbe de l’action à entreprendre. Ici, le verbe est *promettre*. Une entrée représente un mouvement de matière, et la sortie qui guidera la promesse doit distinguer ce que le magasin peut utiliser.

On peut découper le travail en trois opérations : **lire** un mouvement, **mettre à jour** les deux quantités, **décider** si la demande peut être servie. Chacune peut être vérifiée isolément. Si la réponse finale est inattendue, reprendre d’abord la première ligne où la trace diffère de vos jetons. Ce point vous indique quel calcul examiner.

## Du besoin à la règle

Le **stock physique** comprend tout le tissu présent. Le **stock disponible** comprend le tissu déjà admis que l'on peut affecter à la coupe. Dans cet exercice, aucune longueur n'est réservée à l'avance. Nous travaillons sur un seul rouleau et sur des mètres entiers. La décision appartient au magasinier. Le calcul lui donne la quantité qu'il peut engager.

Un **algorithme** décrit les opérations à effectuer dans un ordre précis. Un **contrat** indique ce qu'il reçoit, ce qu'il promet et ce qu'il fait si une entrée est impossible. Pour lire notre journal, fixons trois règles.

1. Chaque ligne contient un mouvement et une quantité entière strictement positive. Les lignes arrivent dans l'ordre où les mouvements se sont produits.
2. « Admis » fait entrer du tissu directement disponible. « Attente » fait entrer du tissu à contrôler. « Coupe » prélève du tissu disponible.
3. On part de zéro. Un prélèvement trop grand ou un mouvement inconnu interrompt le calcul. Un journal vide donne deux zéros.

Ces choix déterminent le résultat. Un magasin qui réserve déjà du tissu aux commandes aurait besoin d'une colonne supplémentaire. Un atelier qui suit les centimètres pourrait stocker des centimètres entiers puis convertir à l'affichage.

## Le calcul sur papier

L'**état** est l'information gardée d'une ligne à la suivante. Ici, deux nombres suffisent. Cachez la dernière colonne et remplissez-la au crayon. Additionnez ensuite les deux colonnes de stock pour retrouver le stock physique.

| Étape | Mouvement sur R17 | Disponible (m) | En attente (m) |
|---|---|---:|---:|
| Départ | Aucun | 0 | 0 |
| 1 | Admis, 24 m | 24 | 0 |
| 2 | Coupe, 7 m | 17 | 0 |
| 3 | Attente, 12 m | 17 | 12 |
| 4 | Coupe, 5 m | 12 | 12 |

Après chaque ligne valide, le disponible vaut le total admis moins le total coupé. L'attente vaut le total entré en attente. Voilà deux **invariants** : ils restent vrais à chaque étape. Ils sont vrais au départ. Chaque mouvement modifie exactement le total correspondant. Les deux invariants restent donc vrais à la fin. Physiquement, 24 m sont présents ; 12 m seulement peuvent aller à la coupe. La demande de 15 m doit attendre.

## Écrire les instructions avant de choisir un langage

En pseudo-code, la flèche vers la gauche signifie « remplacer la valeur qui porte ce nom par le résultat écrit à droite ». Ainsi, `disponible ← disponible − quantité` se lit en deux temps. On lit l’ancien disponible pour effectuer la soustraction. Ensuite, on écrit le résultat à la place de l’ancienne valeur. Sur la deuxième ligne du journal, on lit 24, on retire 7, on écrit 17.

```text
disponible ← 0
attente ← 0
POUR chaque ligne du journal, dans son ordre
    lire le type du mouvement et sa quantité
    SI la quantité est invalide, signaler une erreur et arrêter
    SI le mouvement est une admission, ajouter la quantité au disponible
    SINON SI le mouvement est une mise en attente, l'ajouter à l'attente
    SINON SI c'est une coupe et que le disponible suffit, la soustraire
    SINON signaler une erreur et arrêter
RENDRE les deux quantités
```

Pourquoi faut-il conserver l’ordre ? Inversez les deux premiers mouvements du tableau. La première instruction opérationnelle demanderait de couper 7 m dans un stock vide. Les totaux d’entrées et de sorties de fin de journée seraient identiques, mais le nouveau journal contiendrait une opération impossible. Contrôler chaque mouvement au moment où il se produit détecte cette incohérence. Le seul total de fin de journée la laisserait passer.

## Vérifier la boucle à une étape quelconque

Un compteur garde une information d’un tour à l’autre. On peut écrire le sens exact de ce qu’il garde dans une phrase à trou : « Après les … premières lignes, `disponible` vaut le total admis moins le total coupé sur ces mêmes lignes. » Ce sens vaut aussi quand on ne sait pas combien de lignes il y aura demain. Pour s’en convaincre, imaginons qu’il soit vrai juste avant la prochaine ligne.

Si cette ligne ajoute une admission de 4 m, le total admis augmente de 4 et notre variable augmente de 4. L’égalité annoncée reste vraie. Si la ligne est une coupe valide de 3 m, le côté « total admis moins total coupé » perd 3 et la variable perd 3. Avec une mise en attente, aucun des deux côtés ne change. Comme l’affirmation était vraie pour zéro ligne, elle se conserve de la première à la dernière. C’est le début d’un raisonnement de correction d’algorithme. L’argument concerne les journaux conformes au contrat, même ceux qu’on n’a pas testés. Pour un journal invalide, la promesse est différente : avertir l’appelant et interrompre le calcul.

## De la règle au Python

Une **variable** donne un nom à une valeur. Une **liste** garde plusieurs éléments dans leur ordre. Ici, chaque élément est une paire : un mot pour le mouvement, un nombre pour les mètres. Une **fonction** regroupe un calcul que l'on peut refaire avec un autre journal. L'indentation délimite les lignes exécutées ensemble.

```python
def stock(journal):
    disponible = 0
    attente = 0
    for mouvement, metres in journal:
        if type(metres) is not int or metres <= 0:
            raise ValueError("Longueur entière positive attendue")
        if mouvement == "admis":
            disponible += metres
        elif mouvement == "attente":
            attente += metres
        elif mouvement == "coupe" and metres <= disponible:
            disponible -= metres
        else:
            raise ValueError("Mouvement impossible")
    return disponible, attente

journal = [("admis", 24), ("coupe", 7),
           ("attente", 12), ("coupe", 5)]
assert stock(journal) == (12, 12)
assert stock([]) == (0, 0)
```

Lisez « pour chaque mouvement et sa longueur dans le journal ». Le signe `=` affecte une valeur. Le double signe `==` vérifie une égalité. `+=` ajoute à la valeur actuelle. `return` rend le résultat à la personne qui appelle la fonction. `assert` demande à Python de signaler un désaccord entre son calcul et notre prévision. Quant à `raise`, il permet de signaler une donnée qui enfreint le contrat.

### Relire une fonction comme un geste de laboratoire

La ligne `def stock(journal):` prépare la procédure. L’ordinateur ne connaît encore aucun mouvement. C’est l’appel `stock(journal)`, placé après la construction de la liste, qui introduit les observations. La boucle `for` prend un élément de la liste et en affecte les deux parties aux noms `mouvement` et `metres`. Au premier passage, ces noms valent respectivement `"admis"` et `24`. Au deuxième passage, ils deviennent `"coupe"` et `7`. Les valeurs de `disponible` et `attente` restent en mémoire entre les deux passages. L’initialisation se trouve avant la boucle pour cette raison.

Testez mentalement le retrait d’une ligne. Si `return` était placé à l’intérieur de la boucle, juste après la mise à jour, la fonction rendrait (24, 0) au premier mouvement. Elle n’atteindrait jamais les trois autres lignes. Un test limité à une seule admission de 24 m réussirait quand même. C’est une raison de conserver au moins un essai à plusieurs mouvements, accompagné d’un essai sur liste vide et d’un essai sur une valeur exactement à la limite du disponible.

La notation `type(metres) is not int` vérifie que la quantité reçue est un entier Python. La suite `metres <= 0` teste zéro et les valeurs négatives. Si l’un des tests est vrai, la quantité ne respecte pas le contrat. Les mots `if`, `elif` et `else` se lisent « si », « sinon si » et « sinon ». Dans cette chaîne, dès qu’une branche s’applique, on exécute son bloc puis on passe à la ligne suivante du journal. Un texte `"7"` fourni à la place du nombre `7` doit être traité lors de la lecture du fichier ou refusé. Ajouter entre elles deux étiquettes de texte n’aurait aucun sens en mètres.

## Prendre une décision avec deux questions

Pour ce modèle de magasin, la coupe peut commencer si la longueur est suffisante **et** si l'ordre de fabrication a été signé. En Python, la règle s'écrit `longueur_ok and ordre_signe`. Une valeur qui vaut vrai ou faux s'appelle un **booléen**. La table de vérité énumère tous les cas de deux questions fermées.

| Longueur suffisante | Ordre signé | Coupe autorisée |
|---|---|---|
| Faux | Faux | Faux |
| Faux | Vrai | Faux |
| Vrai | Faux | Faux |
| Vrai | Vrai | Vrai |

Avec `or`, il suffit qu'une des conditions soit vraie. Avec `not`, on inverse la réponse. Une alarme peut ainsi suivre une règle différente de l'autorisation : `not longueur_ok or not ordre_signe`. Si l'ordre est urgent, qui a le droit de lever l'une des exigences ? Le programme ne peut déduire ce droit du mot « urgent ».

## Choisir une façon de ranger les informations

| Besoin en atelier | Structure en Python | Ce qu'elle conserve |
|---|---|---|
| Rejouer toutes les coupes, y compris deux coupes identiques | Liste | L'ordre et les répétitions |
| Retrouver la longueur par code rouleau | Dictionnaire | L'association entre une clé et sa valeur |
| Compter les références distinctes scannées | Ensemble (`set`) | La présence de chaque valeur une seule fois |
| Servir dans l'ordre d'arrivée | File (`deque`) | Le premier arrivé est le premier retiré |

Par exemple, `len({"R17", "R17", "R25"})` donne 2 références distinctes. Si vous enquêtez sur une double saisie, conservez aussi le journal. Compter les références seules ferait disparaître le deuxième passage de R17. Si le prochain service doit dépendre d'une urgence, on peut utiliser une file de priorité avec une règle explicite pour les égalités.

## Passer du journal de la journée à une autre décision

Une commande d’atelier contient les identifiants `E4`, `A3` et `E4`. La responsable demande combien de fiches **différentes** elle doit sortir de l’armoire. On peut barrer à la main un identifiant dès qu’il a été rencontré. La règle en mots est « partir d’un registre vide ; pour chaque code, marquer ce code ; à la fin, compter les marques distinctes ». Avec deux fiches dans le registre, on économise un second déplacement vers E4. Pour savoir **combien de demandes** portaient sur E4, il faudrait conserver d’autres informations.

```python
codes = ["E4", "A3", "E4"]
deja_vus = set()
demandes = {}
for code in codes:
    deja_vus.add(code)
    demandes[code] = demandes.get(code, 0) + 1
assert len(deja_vus) == 2
assert demandes["E4"] == 2
```

Chaque clé du dictionnaire `demandes` désigne une fiche. La méthode `get(code, 0)` rend son compteur, ou 0 si le code est rencontré pour la première fois. Au dernier tour, E4 possède déjà le compteur 1. On l’incrémente et on écrit 2. La liste initiale permet ensuite de retrouver quelle demande a précédé la dernière occurrence. Ces trois représentations du même événement répondent à trois questions. Écrire la question avant de choisir la représentation évite de jeter trop tôt des observations utiles.

## Choix de construction · Programmer une armure toile

Pour transmettre un dessin au métier, la designer dessine quatre fils de chaîne croisés par quatre rangées de trame. Numérotons lignes et colonnes de 0 à 3. Une case vaut C quand la chaîne est au-dessus et T quand la trame est au-dessus. À la ligne 0, on veut C, T, C, T. À la ligne 1, on inverse. La règle en mots est « placer C lorsque le numéro de ligne plus le numéro de colonne est pair, placer T sinon ». Un entier pair est divisible par 2 sans reste. En Python, `n % 2` rend le reste de cette division.

```python
def croisement(ligne, colonne):
    if (ligne + colonne) % 2 == 0:
        return "C"
    return "T"

for ligne in range(4):
    rang = [croisement(ligne, colonne) for colonne in range(4)]
    print(" ".join(rang))
assert croisement(1, 0) == "T"
assert croisement(1, 1) == "C"
```

En testant le seul croisement (0, 0), on manquerait une faute de décalage entre rangées. Vérifier deux cases voisines dans le sens chaîne, puis dans le sens trame, permet de voir ce qui alterne. Sur une maille tricotée, la question de construction est différente : un fil forme des boucles. Le modèle binaire « chaîne au-dessus ou trame au-dessus » décrit le tissu de cette activité. Pour coder une maille, il faudrait définir les opérations sur les boucles et leurs relations avec le rang précédent. La page du cours permet de comparer visuellement une toile et un sergé.

## Exercices de fin de séance

1. **Un échantillon de plus.** À la suite du journal de R17, on ajoute une coupe de 12 m. Donnez les deux soldes, puis prédisez ce qui se passerait avec 13 m. Écrivez un test qui détecterait le remplacement de `<=` par `<`.
2. **Contrôle terminé.** Le laboratoire libère 5 m qui étaient en attente après l'étape 4. Proposez un mouvement « libéré ». Précisez le contrôle à effectuer et la modification des deux soldes. Peut-on maintenant accepter les 15 m si l'ordre est signé ?
3. **Un mauvais raccourci.** Une collègue remplace la condition `longueur_ok and ordre_signe` par `longueur_ok or ordre_signe`. Trouvez un exemple concret qui ferait couper à tort. Puis dites quelle structure garder pour reconstituer cet incident.

## Corrigé des exercices

1. Après l'étape 4 il reste 12 m disponibles. En couper 12 donne 0 disponible et laisse 12 en attente. Couper 13 à partir de l'étape 4 ferait devenir le disponible négatif. La fonction s'arrête avec une erreur, avant la soustraction. L'essai de frontière est `assert stock(journal + [("coupe", 12)]) == (0, 12)`. Avec `<`, la condition `12 < 12` est fausse et l'essai échoue. Une coupe de 5 m ne permettrait pas de distinguer les deux programmes.
2. Repartir de (12, 12). Vérifier que 5 est positif et inférieur ou égal aux 12 m en attente. Retirer 5 de l'attente, ajouter 5 au disponible : on lit (17, 7). La somme reste 24, car aucun tissu n'est entré dans l'atelier. Les 15 m et la signature réunissent les deux conditions. Après une coupe de 15 m, on lirait (2, 7).
3. Reprendre les 12 m disponibles et la demande de 15 m. L'ordre est signé. L'expression fautive évalue `False or True`, donc autorise le prélèvement. La règle voulue évalue `False and True`, donc le bloque. Pour expliquer l'incident, garder une liste des événements datés, avec la référence, la demande, le stock au moment de décider et la signature. Un ensemble des seules références ne permettrait pas de refaire ce calcul.

### Pour relire le manuel

Dans le manuel de K. P. Tran (2026), § 3.6, une procédure se juge d’abord à ce qu’elle promet. Dans notre magasin, le mot *disponible* change le calcul à effectuer. Revenez au § 3.8 avec le journal du rouleau R17 et cherchez un essai à une seule ligne qui révélerait une confusion entre tissu admis et tissu en attente.
