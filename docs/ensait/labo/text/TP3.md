# TP3 · Des ventes à la commande de T-shirts

Ce travail pratique (TP3, séance 3 des TP) est individuel. Il dure 180 minutes, soit 3 heures. Une boutique prépare la commande d’un T-shirt en taille M pour la semaine 9. Vous disposez de huit semaines de ventes, d’un stock de 10 pièces, d’une réserve souhaitée de 2 pièces et de colis indivisibles de 6. Le fournisseur livre avant la prochaine semaine. Matériel dans le dossier du laboratoire : `data/ventes.csv`, le carnet étudiant TP3 et l’onglet « Commande » du laboratoire.

Le fichier `data/ventes.csv` est un tableau CSV (*comma-separated values*) : une ligne par observation, avec un séparateur entre les colonnes. Le carnet Python contient des cellules que l’on peut exécuter une à une.

## Avant les huit semaines : un essai à trois nombres

S1 à S9 numérotent les semaines. Dans « T-shirt taille M », la lettre M est un code de taille du vêtement. La fenêtre k est le nombre de semaines antérieures utilisées par la moyenne mobile. Pour k = 3, prévoir S5 demande S2, S3 et S4.

Un magasin a vendu 4 puis 8 pièces. À la fin de la deuxième semaine, la dernière vente connue est 8 ; la moyenne des deux semaines est (4 + 8) / 2 = 6. Écrivez ces deux nombres sur une fiche datée. Ce n'est qu'ensuite que l'on révèle la troisième vente, 7 pièces. Les deux prévisions sont éloignées de la réalité d'une pièce. Les mêmes ventes peuvent donc mener à deux méthodes différentes qui obtiennent la même erreur sur une date. Pour prendre une décision, il faut annoncer à l'avance comment on départagera les méthodes.

Une semaine à 8 ventes signifie huit pièces vendues pendant l'intervalle. Elle ne dit pas combien de clients auraient acheté si le rayon avait été mieux approvisionné. Les huit semaines du TP sont des données fictives de taille M, dans une seule boutique. Cela fixe le sens de chaque ligne avant le premier calcul.

## Préparer une comparaison honnête · 30 min

| Semaine | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Pièces vendues | 18 | 20 | 22 | 24 | 23 | 25 | 27 | 26 |

Méthode 1 : reprendre la dernière vente connue. Méthode 2 : prendre la moyenne des trois dernières ventes connues. Cachez la colonne 5 et toutes celles qui la suivent. Quelles observations a-t-on le droit d’utiliser pour prévoir la semaine 5 ? Calculez les deux prévisions. Expliquez pourquoi utiliser la vente de la semaine 5 pour prévoir cette même semaine rend le test trompeur.

## Avancer d’une semaine à la fois · 50 min

Écrivez une boucle qui commence à la cinquième observation et finit à la huitième. À chaque étape, transmettez uniquement les observations antérieures aux fonctions de prévision. Affichez la semaine, la vente observée et les deux estimations. Calculez pour chaque estimation l’écart absolu, la grandeur de la différence entre prévision et vente, égale à zéro lorsque la prévision est exacte. Pourquoi utiliser sa valeur absolue ? Faites la moyenne de ces écarts pour chaque méthode sur les quatre mêmes semaines. Cette moyenne des erreurs absolues se note MAE (*mean absolute error*). Pour des écarts de −1 et +3 pièces, MAE = (1 + 3) / 2 = 2 pièces. Retenez la méthode de plus petite erreur moyenne. À égalité, prenez la dernière vente connue.

## Transformer la prévision en commande · 40 min

Avec la méthode retenue et les huit semaines d’historique, prévoyez la semaine 9. Pour obtenir le besoin, additionnez la prévision et la réserve, soustrayez le stock disponible et remplacez un résultat négatif par zéro. Calculez le plus petit nombre entier de colis suffisant. Distinguez la prévision (pièces), le besoin net (pièces), le nombre de colis et la commande (pièces). Vérifiez manuellement avec un stock de 9, puis de 40 pièces.

## Explorer deux décisions · 35 min

Dans le laboratoire, comparez des fenêtres de 2, 3 et 4 semaines pour la moyenne. Gardez les semaines 5 à 8 comme période de comparaison. Pour chaque taille de fenêtre, relevez l’erreur des deux méthodes, la prévision retenue et la commande si le stock est 10. Expliquez le saut de commande si la prévision passe de 26 à 26,5 pièces. On vous annonce une promotion en semaine 9. Quelle information complémentaire demanderiez-vous avant de transmettre le bon de commande ?

## Restituer · 25 min

Remettez le carnet exécuté, le tableau des quatre semaines et un bon de commande de trois lignes. Ajoutez votre hypothèse sur le délai de livraison. Précisez l’effet possible d’une rupture de stock passée sur les données. Nommez une vérification concrète à faire la semaine suivante.

### Préparer une feuille de calcul lisible

Avant de remplir une case, écrivez en haut de la colonne ce qu'elle mesure. Une vente est une observation. Une prévision est la valeur que l'on aurait pu écrire avant d'ouvrir la boutique. Une commande est le nombre entier de pièces que le fournisseur doit effectivement livrer. Pour éviter de regarder le futur, placez une feuille opaque sur la semaine visée et sur toutes les suivantes. Écrivez les deux prévisions, puis déplacez la feuille d'une colonne pour découvrir la vente réelle.

| Semaine visée | Dernière semaine visible | Prévision par dernière vente | Moyenne sur 3 semaines | Vente à révéler | Écart absolu de chaque méthode |
|---|---|---|---|---|---|
| 5 | 4 | | | | |
| 6 | 5 | | | | |
| 7 | 6 | | | | |
| 8 | 7 | | | | |

Pour la vente hebdomadaire, une fenêtre de trois signifie les **trois dernières valeurs disponibles** dans l'ordre des dates. Elle se décale d'une case après chaque prévision : c'est l'origine de l'expression « moyenne mobile ». Pour calculer une moyenne à la main, additionnez les trois valeurs, vérifiez que le total a toujours l'unité « pièces », puis divisez par le nombre de semaines. Pour vérifier le résultat, il doit se trouver entre la plus petite et la plus grande des trois valeurs.

### Dicter le programme avant de le saisir

```text
CHOISIR les semaines historiques à rejouer
POUR chaque semaine visée, dans l'ordre
    CACHER la vente de cette semaine et toutes celles qui suivent
    CALCULER les deux prévisions à partir du passé
    DÉCOUVRIR la vente observée et noter les deux écarts absolus
POUR chaque méthode, faire la moyenne de ses écarts
RETENIR la méthode de plus petite erreur ; appliquer la règle d'égalité
CALCULER sa prévision pour la semaine suivante
DÉDUIRE le besoin net et arrondir en nombre de colis entiers
```

Dans la cellule Python de validation, commencez par afficher uniquement le numéro de la semaine et sa dernière semaine visible. Ce test simple doit donner 5 puis 4 pour la première ligne. Ajoutez ensuite les prévisions. L'erreur n'est calculée qu'après la lecture de la vente réelle. La calculatrice et la feuille suffisent pour vérifier le premier tour avant d'écrire la boucle entière.

### Pour la restitution

Sur une ligne du bon, donnez la référence et la période. Sur la deuxième, séparez la prévision, le stock et la réserve. Sur la troisième, donnez le nombre de colis et le nombre de pièces. Une courte phrase explique ensuite pourquoi le bon pourrait être revu, par exemple si une promotion est avancée ou qu'un stock compté la veille a été réservé entre-temps. Une copie du tableau de validation permet au responsable de comprendre comment la prévision a été choisie.

## Défi de parcours · Supply chain management · réserver les tailles et tenir le délai

En prolongement, après le travail commun.

Une boutique prépare un réassort de deux tailles du même modèle. S et M ne sont pas substituables. Le stock libre exclut les unités déjà réservées à des clientes. Le fournisseur livre avant la prochaine semaine, par colis de 6 **d'une seule taille**.

| Taille | Prévision S9 (pièces) | Stock physique | Déjà réservé | Réserve souhaitée |
|---|---:|---:|---:|---:|
| S | 10 | 9 | 3 | 2 |
| M | 26 | 10 | 0 | 2 |

Calculez une commande par taille. Comparez au calcul qui regroupe d'abord le stock libre et les besoins en pièces, puis arrondit une seule fois. Changez la prévision S en 11 et le stock physique M en 14 et comparez à nouveau. Si le fournisseur annonce un délai de deux semaines, quelle donnée manque pour reprendre cette règle ?

### Pour relire le manuel

Pour retrouver la justification des essais chronologiques, lire K. P. Tran (2026), §§ 9.2 et 14.4. Au moment où l’on prépare S9, écrivez sur une feuille les ventes déjà observées. Les deux méthodes de prévision doivent disposer de cette même feuille pour que la comparaison ait un sens.

## Corrigé détaillé

### Validation dans le temps

Pour la semaine 5, les ventes disponibles sont 18, 20, 22 et 24. La dernière vente vaut 24. La moyenne sur trois semaines vaut (20 + 22 + 24)/3 = 22. Après observation de 23 ventes, les deux erreurs absolues valent 1. On avance alors d’une ligne. La tranche Python `ventes[:i]` exclut la position `i` que l’on cherche à prévoir.

| Semaine | Vente | Dernière vente | Erreur | Moyenne sur 3 | Erreur |
|---|---|---|---|---|---|
| 5 | 23 | 24 | 1 | 22 | 1 |
| 6 | 25 | 23 | 2 | 23 | 2 |
| 7 | 27 | 25 | 2 | 24 | 3 |
| 8 | 26 | 27 | 1 | 25 | 1 |

La moyenne des erreurs de la première méthode vaut (1 + 2 + 2 + 1)/4 = 1,50 pièce. La seconde obtient (1 + 2 + 3 + 1)/4 = 1,75 pièce. Une erreur de −2 et une erreur de +2 ont la même ampleur. Les additionner avec leur signe les annulerait.

```python
from statistics import mean

ventes = [18, 20, 22, 24, 23, 25, 27, 26]
for i in range(4, len(ventes)):
    passe = ventes[:i]
    derniere = passe[-1]
    moyenne = mean(passe[-3:])
    print(i + 1, ventes[i], derniere, moyenne)
```

### Bon de commande

La dernière vente connue donne 26 pièces pour la semaine 9. Avec 10 en stock et une réserve de 2, le besoin vaut 26 + 2 − 10 = 18. Trois colis de 6 suffisent, soit 18 pièces commandées. Si le stock est 9, le besoin vaut 19 ; trois colis n’apportent que 18 pièces, donc quatre colis sont nécessaires. Avec 40 en stock, le besoin est ramené à zéro.

```python
from math import ceil

prevision, reserve, stock = 26, 2, 10
besoin = max(0, prevision + reserve - stock)
colis = ceil(besoin / 6)
pieces_commandees = 6 * colis
```

### Sensibilité et limites

| Fenêtre | Erreur dernière vente | Erreur moyenne mobile | Prévision retenue | Besoin net | Commande |
|---|---|---|---|---|---|
| 2 | 1,500 | 1,125 | 26,5 | 18,5 | 24 pièces |
| 3 | 1,500 | 1,750 | 26 | 18 | 18 pièces |
| 4 | 1,500 | 2,375 | 26 | 18 | 18 pièces |

À deux semaines, la moyenne de 27 et 26 donne 26,5. La fraction représente une estimation, que l’on conserve jusqu’au calcul des colis. Le besoin de 18,5 dépasse trois colis d’une demi-pièce, d’où la commande de quatre colis. Cette sensibilité est importante lorsque l’on choisit les paramètres à partir d’une courte série. Les quatre semaines ont servi à comparer les méthodes. Une nouvelle semaine mise de côté sert à vérifier le choix en situation réelle.

Bon de commande proposé avec la fenêtre prévue de trois semaines : « T-shirt, taille M, semaine 9. Commander 3 colis de 6, soit 18 pièces. Livraison avant l’ouverture de la semaine 9. » Avant une promotion, demander le calendrier, le prix prévu et des ventes d’événements comparables. Demander aussi si la taille M était disponible pendant les heures d’ouverture. Les ventes pendant une rupture sous-estiment la demande que l’on aurait pu servir.

### Pourquoi on ne divise pas toujours par le même nombre

Pour prévoir S7 avec une fenêtre de trois, on lit S4, S5 et S6 : (24 + 23 + 25) / 3 donne 24 pièces. La vente en S7 sera de 27, d'où un écart absolu de 3. Pour évaluer une méthode sur S5 à S8, on dispose cette fois de **quatre** erreurs. La moyenne mobile de la prévision et la moyenne des erreurs ne portent pas sur le même groupe de nombres. La première résume des ventes passées, la seconde des écarts constatés après coup.

Le signe d'un écart reste précieux lorsqu'on prépare la commande : sous-estimer crée un risque de rupture ; surestimer peut immobiliser du stock. Pour la comparaison demandée, on calcule cependant la valeur absolue, la distance à zéro. Un écart de −2 et un écart de +2 ont tous deux une grandeur de 2 pièces. Leur moyenne signée serait nulle. Cela masquerait deux erreurs bien réelles.

### Une transcription Python qui peut être rejouée

Dans Python, `ventes[:i]` copie les éléments d'indices 0 jusqu'à `i-1` inclus. Le premier élément d'une liste porte l'indice 0. La vente de la semaine 5 porte donc l'indice 4. La notation `[-1]` lit le dernier élément d'une liste. L'expression `passe[-k:]` prend les `k` derniers éléments de l'historique déjà disponible.

```python
from math import ceil

ventes = [18, 20, 22, 24, 23, 25, 27, 26]

def estimer(passe, k):
    if k < 1 or len(passe) < k:
        raise ValueError("Il faut au moins k observations déjà disponibles.")
    fenetre = passe[-k:]
    moyenne = sum(fenetre) / len(fenetre)
    return passe[-1], moyenne

def comparer(ventes, k):
    if k not in (2, 3, 4) or len(ventes) < 5:
        raise ValueError("Fenêtre de 2 à 4 et au moins 5 semaines.")
    journal = []
    somme_derniere = 0
    somme_moyenne = 0
    for i in range(4, len(ventes)):
        derniere, moyenne = estimer(ventes[:i], k)
        reelle = ventes[i]
        ecart_derniere = abs(derniere - reelle)
        ecart_moyenne = abs(moyenne - reelle)
        somme_derniere += ecart_derniere
        somme_moyenne += ecart_moyenne
        journal.append((i + 1, reelle, derniere, moyenne, ecart_derniere, ecart_moyenne))
    n = len(journal)
    mae1 = somme_derniere / n
    mae2 = somme_moyenne / n
    d, m = estimer(ventes, k)
    suivante = d if mae1 <= mae2 else m
    return journal, mae1, mae2, suivante
```

La commande se calcule dans une deuxième fonction. On peut ainsi vérifier son arrondi avec une prévision donnée sans refaire l'apprentissage de la règle de prévision. `ceil` donne le plus petit entier supérieur ou égal à son argument. Ainsi `ceil(3)` vaut 3 et `ceil(3.01)` vaut 4. Dans le code, `max(0, besoin)` retient la plus grande des deux valeurs, ce qui empêche une commande négative. Le code retient l'arrondi après le calcul du besoin et après la division par la taille du colis.

```python
def bon_de_commande(prevision, stock, reserve=2, taille_colis=6):
    if type(taille_colis) is not int or taille_colis <= 0:
        raise ValueError("La taille du colis doit être un entier positif.")
    if min(prevision, stock, reserve) < 0:
        raise ValueError("Les quantités doivent être positives ou nulles.")
    besoin = max(0, prevision + reserve - stock)
    colis = ceil(besoin / taille_colis)
    return besoin, colis, taille_colis * colis

journal, mae_derniere, mae_moyenne, suivante = comparer(ventes, 3)
assert (mae_derniere, mae_moyenne, suivante) == (1.5, 1.75, 26)
assert bon_de_commande(suivante, 10) == (18, 3, 18)
assert bon_de_commande(suivante, 9) == (19, 4, 24)
assert bon_de_commande(suivante, 40) == (0, 0, 0)
```

### Trois tests qui changent une seule chose

Le premier test de commande porte le besoin exactement au multiple de 6. Le deuxième réduit le stock d'une pièce. Les 3 colis qui suffisaient antérieurement deviennent trop petits, donc la commande augmente d'un colis. Avec 40 pièces en rayon, la règle ramène le besoin à zéro avant l'arrondi. On évite ainsi un résultat absurde comme « commander moins deux colis ». Le résultat `(19, 4, 24)` sépare la quantité à couvrir, le nombre de colis et le total effectivement acheté.

Dans les tests ci-dessous, `!=` se lit « est différent de » et `_` est le nom conventionnel d’un résultat que l’on ne va pas réutiliser. Pour isoler une fuite temporelle, remplacez **la vente de S8 seulement** par 260 pièces. La prévision de S8 a été établie avant d'observer ce nombre. Elle doit donc rester identique alors que l'erreur de cette semaine doit changer. Les deux tests suivants traduisent ces deux attentes. Les positions 2 et 3 de la ligne du journal contiennent les deux prévisions ; les positions 4 et 5 contiennent leurs erreurs.

```python
variante = ventes.copy()
variante[-1] = 260
autre_journal, _, _, _ = comparer(variante, 3)
assert journal[-1][2:4] == autre_journal[-1][2:4]
assert journal[-1][4:6] != autre_journal[-1][4:6]
```

Si le programme échoue au premier test, regardez la ligne qui extrait le passé. Utiliser `ventes[:i+1]` inclut la semaine cible. Utiliser `ventes[-3:]` dans toutes les lignes recycle toujours les dernières semaines du fichier, même quand on croit rejouer une date ancienne.

### Lire la recommandation dans un autre atelier

Un laboratoire pédagogique prépare ses boîtes d'éprouvettes pour la semaine suivante. Il prévoit d'en utiliser 21, veut en conserver 2 en réserve, et possède 8 éprouvettes. Chaque boîte contient 5 éprouvettes. Le besoin net vaut 21 + 2 − 8 = 15. Il faut trois boîtes, soit 15 pièces. Si le stock disponible passe à 7, le besoin vaut 16, ce qui conduit à quatre boîtes et 20 pièces. La formule est identique à celle du magasin. La taille des boîtes et le délai de livraison appartiennent au contrat de ce nouveau cas.

Dans le TP, quatre semaines passées servent à comparer les deux méthodes. Elles donnent un résultat de sélection. Une observation ultérieure, encore inconnue au moment de ce choix, permet ensuite de vérifier si la règle garde une erreur acceptable. Un relevé de ventes de 26 pendant une rupture ne signifie pas que seuls 26 clients ont demandé l'article. Écrire « ventes observées » dans la colonne de données et « demande anticipée » dans la décision finale rappelle cette différence.

### Solution du défi · Supply chain management · réserver les tailles et tenir le délai

Dans le premier scénario, le stock libre S vaut 9 − 3 = 6. Le besoin S vaut 10 + 2 − 6 = 6, soit un colis. Le besoin M vaut 26 + 2 − 10 = 18, soit trois colis. Le total est quatre colis. Le calcul groupé donne aussi 24 pièces ; il efface toutefois l'affectation 6 S et 18 M. Dans le second essai, le besoin S vaut 11 + 2 − 6 = 7, donc deux colis. Le besoin M vaut 26 + 2 − 14 = 14, donc trois colis. Il faut cinq colis lorsque les tailles sont séparées. La somme des besoins nets vaut 21 ; arrondir en une fois donnerait quatre colis. Avec quatre colis, aucune répartition ne couvre simultanément au moins 7 S et 14 M : S a besoin d'au moins deux colis et M d'au moins trois. Si le délai passe à deux semaines, une seule estimation pour S9 est insuffisante. Il faut décrire les besoins et réceptions attendus pendant le délai, les stocks disponibles avant livraison et la date à laquelle le stock doit couvrir la demande.
