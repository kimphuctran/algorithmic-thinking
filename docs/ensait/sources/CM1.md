# CM1 · Combien de mètres puis-je promettre à la coupe ?

**Durée : 60 min.** Mise en situation 5 min, lecture d'un journal 15 min, traduction en Python 15 min, choix des structures 10 min, exercices et mise en commun 15 min. Manuel de Kim Phuc Tran, chapitres 1 à 3.

À 9 h, la coupe demande 15 mètres du rouleau R17 pour une série de vestes. Le magasin en compte 24. Faut-il accepter ? Douze de ces mètres attendent le résultat d'un contrôle. Pour répondre, il faut savoir ce que le nombre 24 désigne. À la fin de la séance, vous saurez écrire une règle, la suivre sur papier et construire un essai qui distingue deux interprétations du stock.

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

## Exercices

1. **Un échantillon de plus.** À la suite du journal de R17, on ajoute une coupe de 12 m. Donnez les deux soldes, puis prédisez ce qui se passerait avec 13 m. Écrivez un test qui détecterait le remplacement de `<=` par `<`.
2. **Contrôle terminé.** Le laboratoire libère 5 m qui étaient en attente après l'étape 4. Proposez un mouvement « libéré ». Précisez le contrôle à effectuer et la modification des deux soldes. Peut-on maintenant accepter les 15 m si l'ordre est signé ?
3. **Un mauvais raccourci.** Une collègue remplace la condition `longueur_ok and ordre_signe` par `longueur_ok or ordre_signe`. Trouvez un exemple concret qui ferait couper à tort. Puis dites quelle structure garder pour reconstituer cet incident.

## Corrigé des exercices

1. Après l'étape 4 il reste 12 m disponibles. En couper 12 donne 0 disponible et laisse 12 en attente. Couper 13 à partir de l'étape 4 ferait devenir le disponible négatif. La fonction s'arrête avec une erreur, avant la soustraction. L'essai de frontière est `assert stock(journal + [("coupe", 12)]) == (0, 12)`. Avec `<`, la condition `12 < 12` est fausse et l'essai échoue. Une coupe de 5 m ne permettrait pas de distinguer les deux programmes.
2. Repartir de (12, 12). Vérifier que 5 est positif et inférieur ou égal aux 12 m en attente. Retirer 5 de l'attente, ajouter 5 au disponible : on lit (17, 7). La somme reste 24, car aucun tissu n'est entré dans l'atelier. Les 15 m et la signature réunissent les deux conditions. Après une coupe de 15 m, on lirait (2, 7).
3. Reprendre les 12 m disponibles et la demande de 15 m. L'ordre est signé. L'expression fautive évalue `False or True`, donc autorise le prélèvement. La règle voulue évalue `False and True`, donc le bloque. Pour expliquer l'incident, garder une liste des événements datés, avec la référence, la demande, le stock au moment de décider et la signature. Un ensemble des seules références ne permettrait pas de refaire ce calcul.
