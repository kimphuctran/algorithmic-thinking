# CM2 · Trouver une laize et choisir les pièces d'une capsule

**Durée : 60 min.** Recherche sur papier 12 min, programme et coût 13 min, trajets 8 min, choix de pièces 17 min, exercices et mise en commun 10 min. Manuel de Kim Phuc Tran, chapitres 4 et 5.

Un patron exige une **laize**, c'est-à-dire une largeur utilisable, d'au moins 145 cm. Le magasin propose 90, 110, 130, 140, 150, 160 et 180 cm. On veut la plus petite largeur qui convienne. Un deuxième problème se posera à la styliste : avec une longueur limitée de tissu, quelles pièces retenir pour présenter sa capsule ? Ces deux décisions demandent chacune une justification différente.

## Lire dans l'ordre ou couper en deux

Avec un **parcours séquentiel**, on essaie les largeurs une à une. Il faut ici cinq comparaisons de largeur pour atteindre 150. Si la liste est classée par ordre croissant, on peut tester la largeur centrale. Quand celle-ci est trop petite, toutes les valeurs à sa gauche le sont aussi. C'est l'idée de la **recherche dichotomique**, mot qui signifie « couper en deux ».

En Python, les indices commencent à 0. On garde deux bornes, `g` incluse et `d` exclue. Les indices avant `g` sont connus pour être trop petits. Ceux à partir de `d` sont connus pour convenir. Au départ, `d` peut valoir la taille de la liste, même si aucun élément ne porte cet indice.

| Étape | g | d | Indice testé | Largeur lue | Nouvelles bornes |
|---|---:|---:|---:|---:|---|
| 1 | 0 | 7 | 3 | 140 cm | 4 et 7 |
| 2 | 4 | 7 | 5 | 160 cm | 4 et 5 |
| 3 | 4 | 5 | 4 | 150 cm | 4 et 4 |

La zone à explorer est vide. L'indice 4 est la frontière entre les valeurs trop petites et celles qui conviennent. La réponse est 150 cm. Notez le détail de la deuxième étape : 160 convient, mais il reste peut-être une largeur plus proche de 145 à sa gauche.

```python
def premiere_laize(largeurs, minimum):
    """Indice de la première largeur suffisante, ou None."""
    g, d = 0, len(largeurs)
    while g < d:
        milieu = (g + d) // 2
        if largeurs[milieu] < minimum:
            g = milieu + 1
        else:
            d = milieu
    return g if g < len(largeurs) else None

rayon = [90, 110, 130, 140, 150, 160, 180]
assert premiere_laize(rayon, 145) == 4
assert premiere_laize(rayon, 181) is None
```

Pourquoi s'arrête-t-on ? La distance `d - g` diminue à chaque tour, et elle ne peut pas devenir négative. Pourquoi le résultat est-il correct ? Le test préserve les deux affirmations sur les indices avant `g` et à partir de `d`. À la fin ces bornes se rejoignent. Le contrat suppose la liste déjà triée. Avec une liste vide, la fonction rend `None`, qui marque l'absence de réponse.

## Compter avant de chronométrer

Appelons **n** le nombre de largeurs. Un parcours séquentiel peut en examiner n. On dit que son coût dans le pire cas est en **O(n)**. La dichotomie réduit environ de moitié le nombre de valeurs restantes à chaque tour. Son coût est en **O(log n)** comparaisons pour n assez grand. Doubler une très grande liste ajoute au plus un tour au pire cas. Sur 1 024 valeurs, le programme ci-dessus peut aller jusqu'à 11 comparaisons.

Si le catalogue est livré en désordre chaque matin, il faut compter le prix du tri ou celui du contrôle de l'ordre. Pour une seule recherche, parcourir toutes les largeurs en gardant la meilleure largeur suffisante peut convenir. Pour de nombreuses recherches sur le même catalogue, trier une fois peut être rentable. Dans le TP, notez séparément le nombre de comparaisons, le temps de préparation et celui des recherches. Répétez les mesures avec les mêmes entrées. Le temps affiché dépend aussi de la machine.

## Le bon chemin dépend de ce qu'on mesure

Un **graphe** représente des lieux par des points, les **sommets**, et les déplacements permis par des flèches, les **arcs**. De la réception au contrôle, un trajet direct prend 8 minutes. La réception rejoint aussi la réserve en 2 minutes, puis la réserve rejoint le contrôle en 3 minutes.

Si l'on minimise le nombre d'arcs, le trajet direct gagne avec un seul arc. Une exploration par couches (parcours en largeur) convient quand chaque arc compte pour une unité. Si l'on minimise le temps, le passage par la réserve prend 5 minutes. Pour des durées non négatives, l'algorithme de Dijkstra développe d'abord le sommet dont le meilleur temps provisoire est le plus petit. Ici il développe la réserve à 2, puis améliore le temps du contrôle de 8 à 5. Pour ordonner les tâches d'une gamme, les arcs peuvent aussi signifier « doit précéder ». Une tâche peut commencer quand tous ses prédécesseurs sont terminés et que les ressources requises sont libres.

## Six mètres pour la présentation

La styliste dispose de 6 m d'une même étoffe. Chaque pièce est prise entière, une seule fois. L'équipe a attribué des **points de présentation** à chaque pièce. Dans ce modèle simplifié, les points et les mètres s'additionnent. Les chutes et les contraintes de placement sont déjà intégrées aux longueurs données.

| Pièce | Longueur | Points |
|---|---:|---:|
| A · veste | 4 m | 7 |
| B · jupe | 3 m | 5 |
| C · gilet | 3 m | 5 |

Une règle **gloutonne** choisit d'abord la pièce qui semble la meilleure à cet instant. Choisir le plus grand nombre de points prend A ; les 2 m restants ne permettent plus rien. Total : 7. Essayer toutes les paires fait apparaître B et C : 6 m et 10 points. Ce seul exemple suffit pour écarter la règle « toujours choisir la pièce ayant le plus de points » comme garantie de meilleur choix.

Pour plus de pièces, la **programmation dynamique** conserve les meilleures réponses aux petits problèmes. À chaque ligne du tableau, on autorise une pièce supplémentaire. Dans chaque colonne, on fixe une longueur maximale. Pour remplir une case, on compare « laisser la nouvelle pièce » et, si elle tient, « la prendre et ajouter le meilleur score déjà calculé avec les mètres restants ». On lit la ligne précédente pour ne jamais prendre deux fois la même pièce.

| Pièces permises / capacité en m | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Aucune | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 7 | 7 | 7 |
| A, B | 0 | 0 | 0 | 5 | 7 | 7 | 7 |
| A, B, C | 0 | 0 | 0 | 5 | 7 | 7 | 10 |

Dans la dernière case, laisser C donne 7. La prendre donne 5 plus le score de la ligne précédente pour 3 m, soit 5 + 5. Pour retrouver les pièces, remontez : la dernière ligne a amélioré le score, donc on a pris C ; il reste 3 m, sur lesquels B a apporté 5 points. Si les capacités vont de 0 à M mètres entiers, ce tableau a M + 1 colonnes. Passer du mètre au centimètre multiplie presque par cent le nombre de colonnes.

## Exercices

1. **Une égalité.** Sur `[120, 140, 140, 160]`, cherchez le premier indice d'une largeur d'au moins 140. Écrivez les trois indices visités puis expliquez l'erreur si l'on renvoyait le premier 140 rencontré.
2. **Confirmer un optimum.** Reprenez la capsule. Aucun article ne rapporte plus de 1,75 point par mètre. Utilisez cette information pour établir une limite supérieure avec 6 m. Pouvez-vous prouver que le choix B et C est optimal sans lister toutes les sélections ?
3. **Une carte modifiée.** La liaison réserve–contrôle ferme. Le nouveau trajet passe de la réserve à la finition en 2 minutes puis de la finition au contrôle en 5 minutes. Le trajet direct reste ouvert. Quel chemin choisir pour minimiser le temps ? Quel renseignement faut-il mettre à jour avant de refaire tourner le calcul ?

## Corrigé des exercices

1. Avec les bornes (0, 4), on lit l'indice 2, qui vaut 140. On garde la moitié gauche, avec `d = 2`. Puis on lit l'indice 1, également égal à 140, et l'on pose `d = 1`. À l'indice 0, 120 est insuffisant, donc `g = 1`. La réponse est 1. Renvoyer 2 au premier test respecterait la largeur demandée, mais manquerait la première occurrence promise par le contrat.
2. Pour toute sélection, le score total ne dépasse pas 1,75 multiplié par les mètres employés. Même avec 6 m, on ne dépasse donc pas 10,5 points. Comme tous les scores sont entiers, on peut gagner au plus 10 points. B et C tiennent et atteignent 10. La sélection réalisable et cette limite suffisent ensemble à établir l'optimum. Le résultat glouton, à 7, laisse ici 3 points sur la table.
3. En passant par la réserve puis la finition, on totalise 2 + 2 + 5 = 9 minutes. L'arc direct fait toujours 8 minutes. Il faut retirer l'arc fermé et enregistrer les nouveaux arcs et leurs durées. Un programme exact lancé sur l'ancienne carte continuerait à proposer les 5 minutes de l'ancien trajet.
