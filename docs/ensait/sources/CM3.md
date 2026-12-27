# CM3 · Regrouper des étoffes, prévoir des ventes, vérifier une alerte

**Durée : 60 min.** Lire une donnée 8 min, regrouper les étoffes 12 min, prévoir les ventes 15 min, juger les alertes 15 min, exercices et mise en commun 10 min. Manuel de Kim Phuc Tran, chapitres 6 à 8.

Une acheteuse prépare un portant d'échantillons. Le magasin souhaite prévoir les ventes de tee-shirts. Le contrôle qualité dispose de deux créneaux d'inspection. Avant de choisir une méthode, précisons ce que chaque personne cherche : une famille d'étoffes, un nombre de pièces la semaine prochaine ou l'ordre dans lequel vérifier des lots. Ces trois sorties ont des sens différents.

## Une ligne de données, à quel moment ?

Le **grammage** est la masse par unité de surface, exprimée ici en grammes par mètre carré. Une ligne de notre nuancier représente un échantillon identifié et une mesure prise sur celui-ci. Une ligne du jeu de ventes représente une référence, dans un magasin, pendant une semaine clôturée. Dans le contrôle qualité, elle représente un lot présenté à l'inspection.

Un **contrat de données** fixe l'unité d'observation, les unités de mesure, les dates de disponibilité et le traitement des valeurs absentes. Une masse de « 180 » sans unité ne suffit pas. Une semaine vide peut désigner zéro vente, une fermeture ou une absence de saisie. Dans la suite, les semaines sont complètes, le magasin est ouvert et le stock a suffi. En période de rupture, les ventes observées peuvent sous-estimer la demande.

## Trouver deux groupes sans étiquettes

Quand on recherche des ressemblances sans disposer à l'avance de la bonne famille pour chaque étoffe, on parle d'**apprentissage non supervisé**. Voici quatre étoffes, de grammages 120, 140, 220 et 240 g/m². On décide de former deux groupes. Avec une seule mesure, la distance entre deux valeurs est leur écart en valeur absolue. La méthode des **k moyennes** reçoit le nombre de groupes, ici k = 2.

1. Fixez deux centres de départ, 120 et 240.
2. Affectez chaque échantillon au centre le plus proche. Pour 140, les distances sont 20 et 100 ; il rejoint le premier centre. Pour 220, elles sont 100 et 20 ; il rejoint le second.
3. Recalculez la moyenne dans chaque groupe. On obtient (120 + 140) / 2 = 130 et (220 + 240) / 2 = 230.
4. Refaites les affectations avec 130 et 230. Aucun échantillon ne change de groupe. On peut s'arrêter.

Le critère habituel des k moyennes additionne les carrés des distances de chaque point à son centre. Avec les nouveaux centres, cela donne quatre fois 10², soit 400 (g/m²)². Avec les centres initiaux, on avait 0² + 20² + 20² + 0² = 800. Cette baisse décrit une meilleure représentation de ces quatre grammages. Elle ne permet pas de déduire la fibre, le toucher ou la qualité d'un vêtement. Si l'on ajoute un prix en euros ou une largeur en millimètres, il faudra choisir une échelle pour éviter qu'une simple conversion d'unité ne change les groupes.

## Prévoir sans lire la semaine suivante

Pour une **prévision**, on connaît les ventes passées, puis on attend pour savoir combien a vendu le magasin. Voici les comptes de six semaines : 8, 12, 10, 14, 9 et 13 tee-shirts. À la fin de chaque semaine, on prépare la suivante. Comparons deux règles simples : reprendre la dernière vente ou calculer la moyenne des deux dernières semaines. Un **point de comparaison** aussi simple que la première règle donne un sens au résultat d'une méthode plus coûteuse.

| Semaine visée | Ventes réelles | Dernière semaine | Moyenne des deux dernières |
|---|---:|---:|---:|
| S3 | 10 | 12 | 10 |
| S4 | 14 | 10 | 11 |
| S5 | 9 | 14 | 12 |
| S6 | 13 | 9 | 11,5 |

À la fin de S4, on utilise S3 et S4 pour choisir entre les deux règles. L'**erreur absolue** est la distance entre prévision et résultat, sans tenir compte du signe. Les erreurs sont 2 et 4 pour la première règle, 0 et 3 pour la seconde. La moyenne de ces erreurs vaut 3 contre 1,5. On choisit la moyenne de deux semaines. Sur les semaines S5 et S6, gardées de côté pour le test, son erreur absolue moyenne vaut (3 + 1,5) / 2 = 2,25 pièces. Deux semaines de test donnent une illustration fragile : une promotion ou un changement de gamme peut modifier le résultat.

```python
ventes = [8, 12, 10, 14, 9, 13]
erreurs = []
for i in [4, 5]:  # semaines S5 et S6
    prevision = (ventes[i - 2] + ventes[i - 1]) / 2
    erreurs.append(abs(prevision - ventes[i]))
assert sum(erreurs) / len(erreurs) == 2.25
```

Le test avance dans le temps. Pour prédire S6, la vente de S5 est désormais connue. En revanche, utiliser la vente de S5 pour prévoir S5 ferait entrer une information du futur : on parle de **fuite de données**. Le modèle a le droit de prévoir 11,5 pièces en moyenne. La commande finale, elle, est entière et dépend aussi du stock, des colis et du délai de livraison.

## Une alerte n'est pas encore une inspection

Le tableau donne quatre lots et un **score** de risque calculé avant contrôle. Pour l'exercice, une vérification indépendante a ensuite fourni le vrai état de chacun. Une valeur 1 signifie « défaut confirmé » et 0 signifie « lot conforme ». Le seuil est inclusif : on signale un lot dès que son score atteint 0,70. Si trop de lots sont signalés, on inspecte d'abord ceux dont le score est le plus élevé.

| Lot | Score avant contrôle | Défaut constaté ensuite | Signalé | Inspecté (2 places) |
|---|---:|---:|---|---|
| L1 | 0,90 | 1 | Oui | Oui |
| L2 | 0,80 | 0 | Oui | Oui |
| L3 | 0,70 | 1 | Oui | Non |
| L4 | 0,20 | 0 | Non | Non |

Trois lots sont signalés. Parmi eux, deux ont un défaut : la **précision** des alertes vaut 2/3. Les deux lots défectueux ont déclenché une alerte : le **rappel** des alertes vaut 2/2. En pratique, deux inspections ont lieu et seule L1 présente un défaut. La précision des inspections réalisées vaut 1/2 et leur rappel vaut 1/2. L3 reste à contrôler. Faire descendre le seuil ne crée aucune place sur le planning.

Si 0,80 prétend signifier « huit risques sur dix », il faut aussi examiner la **calibration**. Sur un grand ensemble comparable de lots ayant des scores proches de 0,80, observe-t-on un taux proche de 80 % ? Le fait que L2 soit conforme suffit-il à contredire cette interprétation ? Non : même avec une probabilité juste de 80 %, des lots restent conformes. Un très petit groupe renseigne peu.

Pour expliquer le tri à la responsable qualité, on peut dire : « L3 atteint le seuil ; deux lots de score supérieur occupent les deux créneaux. Le lot est enregistré comme restant à contrôler. » Elle peut alors repérer une texture absente des données, demander une seconde mesure ou décaler une inspection. La fiche de décision doit garder sa correction et le motif. Pour évaluer les lots oubliés, prévoir aussi des contrôles sur des lots non signalés.

## Exercices

1. **Un échantillon à la frontière.** Un tissu de 180 g/m² arrive. Les centres, gardés fixes pour cette affectation, sont 130 et 230. Quel groupe choisir ? Quelle phrase faut-il ajouter au contrat pour que deux programmes donnent le même résultat ?
2. **Choisir une quantité.** Retrouvez l'erreur de la règle « dernière vente » sur S5 et S6. À la fin de S6, prévoyez S7 par la moyenne des deux dernières semaines. L'acheteuse a 4 pièces utilisables et reçoit des colis de 3. Combien de colis ajouter pour atteindre ou dépasser la prévision, sans autre réserve ?
3. **Moins de places.** Une seule personne peut désormais inspecter un lot. Gardez les scores et le seuil du tableau. Recalculez le rappel et la précision des inspections. Écrivez un message exact pour L3.

## Corrigé des exercices

1. Les distances valent 180 − 130 = 50 et 230 − 180 = 50. Les deux groupes conviennent autant au sens du critère. On peut décider « en cas d'égalité, prendre le centre de plus petit grammage ». La règle donne alors 130. Si l'on décidait ensuite de réentraîner les centres, ce serait une autre opération, à documenter.
2. La dernière vente prévoit 14 puis 9. On observe 9 puis 13. Les erreurs 5 et 4 donnent 4,5 pièces en moyenne sur le test. Pour S7, la moyenne de S5 et S6 est (9 + 13) / 2 = 11. Il manque 11 − 4 = 7 pièces. Deux colis apportent 6 et laissent le total à 10. Trois colis apportent 9 et portent le stock à 13. La réponse est 3 colis selon la règle donnée.
3. Avec un créneau, L1 seul est inspecté et son défaut est confirmé. La précision des inspections vaut 1/1 ; le rappel vaut 1/2. Les alertes continuent de signaler L1, L2 et L3. Message possible : « L3 a atteint le seuil de 0,70. Le seul créneau a été attribué à L1. L3 attend un contrôle. » Pour cette décision réelle, le défaut de L3 n'était pas encore connu.
