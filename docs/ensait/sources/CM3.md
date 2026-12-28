# CM3 · Regrouper des étoffes, prévoir des ventes, vérifier une alerte

Durée en classe : 60 minutes. Lire une donnée 8 min, regrouper les étoffes 12 min, prévoir les ventes 15 min, juger les alertes 15 min, exercices et mise en commun 10 min. Manuel de Kim Phuc Tran, chapitres 9 à 11.

Une acheteuse prépare un portant d'échantillons. Le magasin souhaite prévoir les ventes de tee-shirts. Le contrôle qualité dispose de deux créneaux d'inspection. Avant de choisir une méthode, précisons ce que chaque personne cherche : une famille d'étoffes, un nombre de pièces la semaine prochaine ou l'ordre dans lequel vérifier des lots. Ces trois sorties ont des sens différents.

## Un tableau commence par une phrase

Imaginez deux personnes qui lisent « 18 ». La première compte 18 tee-shirts vendus pendant la semaine ; la seconde croit qu’il reste 18 pièces en réserve le vendredi. Les deux utilisent une unité « pièce », mais l’une mesure une quantité écoulée pendant une durée et l’autre un stock à un instant donné. Si l’on additionne les ventes des semaines 1 et 2, on obtient des ventes sur deux semaines. Additionner les stocks relevés deux vendredis de suite peut compter deux fois la même pièce.

Le symbole g signifie gramme. Le ² dans cm² se lit « carré » et indique une surface. g/m² se lit « grammes par mètre carré ». Pour une mesure de matériaux, « 18 g » peut désigner la masse d’une seule éprouvette, la somme de trois éprouvettes ou une masse après conditionnement. Écrivez au-dessus de chaque tableau la phrase « Une ligne représente …, observée à …, en … ». Pour une grandeur calculée, indiquez aussi les opérations. Un échantillon de 20 cm sur 25 cm présente une surface de 500 cm². Un mètre carré contient 10 000 cm² : notre surface vaut 0,05 m². Si sa masse vaut 6 g, son grammage est 6 / 0,05 = 120 g/m². Une seconde éprouvette de 12 g sur 0,10 m² a le même grammage. Comparer les masses seules conduirait à les séparer sur un effet de taille.

Représentez la sortie attendue avant de choisir la méthode. « Regrouper des observations voisines » produit un ensemble de groupes. « Prévoir les ventes » produit un nombre pour une date qu’on n’a pas encore observée. « Signaler des lots » produit des identifiants à présenter au contrôle. Changer la sortie change aussi la manière de juger l’algorithme.

## Une ligne de données, à quel moment ?

Le **grammage** est la masse par unité de surface, exprimée ici en grammes par mètre carré. Une ligne de notre nuancier représente un échantillon identifié et une mesure prise sur celui-ci. Une ligne du jeu de ventes représente une référence, dans un magasin, pendant une semaine clôturée. Dans le contrôle qualité, elle représente un lot présenté à l'inspection.

Un **contrat de données** fixe l'unité d'observation, les unités de mesure, les dates de disponibilité et le traitement des valeurs absentes. Une masse de « 180 » sans unité ne suffit pas. Une semaine vide peut désigner zéro vente, une fermeture ou une absence de saisie. Dans la suite, les semaines sont complètes, le magasin est ouvert et le stock a suffi. En période de rupture, les ventes observées peuvent sous-estimer la demande.

## Trouver deux groupes sans étiquettes

Quand on recherche des ressemblances sans disposer à l'avance de la bonne famille pour chaque étoffe, on parle d'**apprentissage non supervisé**. Les cartes GRA-01, GRA-02, GRA-03 et GRA-04 portent les quatre grammages 120, 140, 220 et 240 g/m², dans cet ordre. Le préfixe GRA permet de retrouver une carte de grammage. On décide de former deux groupes. Avec une seule mesure, la distance entre deux valeurs est leur écart en valeur absolue. La méthode des **k moyennes** reçoit le nombre de groupes, ici k = 2.

1. Fixez deux centres de départ, 120 et 240.
2. Affectez chaque échantillon au centre le plus proche. Pour 140, les distances sont 20 et 100 ; il rejoint le premier centre. Pour 220, elles sont 100 et 20 ; il rejoint le second.
3. Recalculez la moyenne dans chaque groupe. On obtient (120 + 140) / 2 = 130 et (220 + 240) / 2 = 230.
4. Refaites les affectations avec 130 et 230. Aucun échantillon ne change de groupe. On peut s'arrêter.

Le critère habituel des k moyennes additionne les carrés des distances de chaque point à son centre. Élever une distance au carré revient à la multiplier par elle-même. La distance 10 g/m² donne ainsi 100 (g/m²)². Avec les nouveaux centres, cela donne quatre fois 10², soit 400 (g/m²)². Avec les centres initiaux, on avait 0² + 20² + 20² + 0² = 800. Cette baisse décrit une meilleure représentation de ces quatre grammages. Elle ne permet pas de déduire la fibre, le toucher ou la qualité d'un vêtement. Si l'on ajoute un prix en euros ou une largeur en millimètres, il faudra choisir une échelle pour éviter qu'une simple conversion d'unité ne change les groupes.

### Faire le premier tour avec des cartes

Marquez les quatre grammages sur une règle graduée. Posez une pastille sur 120 et une autre sur 240. Pour 140, le trajet jusqu’à 120 fait 20 graduations. Celui jusqu’à 240 en fait 100. On classe la carte sans se demander si sa couleur est claire, son fil synthétique ou son origine connue. Ces informations ne figurent pas dans l’entrée. Pour 220, le trajet le plus court mène à 240. Les quatre cartes forment deux paires. Lorsque la pastille du premier groupe passe de 120 à 130, les deux membres 120 et 140 se retrouvent à la même distance, 10. C’est la moyenne de ces deux extrémités.

La distance sur une règle s’écrit `abs(valeur - centre)`. Le mot `abs` demande la valeur absolue, c’est-à-dire la grandeur de l’écart. À 140 par rapport à 240, la soustraction donne −100. La distance parcourue reste 100. Pour remplir un programme, on a encore besoin d’une règle en cas d’égalité et d’une règle si un groupe ne reçoit aucune carte. Convenons de choisir le premier centre en cas d’égalité et de garder le centre précédent si le groupe est vide. Ces choix rendent le calcul reproductible sur des cas autres que les quatre cartes.

```text
Recevoir les mesures et deux centres.
Préparer deux groupes vides.
POUR chaque mesure
    calculer sa distance à chacun des deux centres
    la placer dans le groupe du centre le plus proche
POUR chaque groupe non vide
    remplacer son centre par la moyenne de ses membres
Refaire les affectations jusqu'à stabilité.
```

En Python, commençons par une fonction qui réalise **un tour**. On peut ainsi vérifier un geste avant de confier la répétition à une boucle. La première liste dans `groupes` reçoit le numéro 0, la seconde le numéro 1. La méthode `append` ajoute une valeur à la fin de la liste choisie.

```python
def un_tour(mesures, centres):
    groupes = [[], []]
    for mesure in mesures:
        d0 = abs(mesure - centres[0])
        d1 = abs(mesure - centres[1])
        numero = 0 if d0 <= d1 else 1
        groupes[numero].append(mesure)
    nouveaux = list(centres)
    for numero, groupe in enumerate(groupes):
        if len(groupe) > 0:
            nouveaux[numero] = sum(groupe) / len(groupe)
    return groupes, nouveaux

mesures = [120, 140, 220, 240]
groupes, centres = un_tour(mesures, [120, 240])
assert groupes == [[120, 140], [220, 240]]
assert centres == [130, 230]
assert un_tour(mesures, centres) == (groupes, centres)
```

### Comparer deux colonnes

Pour le TP2, un lot est décrit par deux nombres : l’eau consommée par kg de produit et la quantité de polyester vierge pour 100 kg. Une simple conversion des litres en millilitres multiplie par 1 000 les écarts de la première colonne. Si l’on additionne alors directement les carrés des écarts bruts, la seule écriture de l’unité peut faire basculer le groupe attribué. Pour le jeu de six procédés du TP, on replace chaque grandeur sur une échelle commune de 0 à 1.

Prenons 44 L/kg dans une série dont les valeurs vont de 42 à 76. La position relative vaut (44 − 42) / (76 − 42), soit 2/34 ≈ 0,059. Le signe ≈ se lit « à peu près égal à » : on a arrondi le quotient à trois décimales. En millilitres par kg, on obtiendrait (44 000 − 42 000) / (76 000 − 42 000) = 2 000/34 000, exactement la même fraction. La plus petite valeur devient 0 et la plus grande 1. Si toutes les valeurs sont identiques, le dénominateur vaut zéro ; cette colonne ne distingue aucune paire de lots dans l’échantillon. Au TP, on fixe alors toutes ses coordonnées à zéro. Une échelle commune ne résout pas la question de l’importance métier de chaque variable. Deux études qui affectent des poids différents à l’eau et à la matière peuvent former des groupes différents.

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

### À quelle date ai-je le droit d’utiliser la mesure ?

Dessinez une ligne verticale juste avant S5 dans le tableau. À gauche, les ventes de S3 et S4 sont connues : 10 et 14. Leur moyenne vaut 12. À droite, pliez la feuille pour cacher S5 et S6. La prévision de S5 peut être calculée sans déplier la feuille. Ouvrez ensuite la case S5 : 9 pièces ont réellement été vendues, soit 3 pièces d’écart. Pour S6, la ligne verticale avance d’une colonne. La fenêtre contient maintenant 14 et 9 ; sa moyenne vaut 11,5. Le même geste sur une date qui change s’appelle une **fenêtre glissante**.

Distinguez le moment où l’on élabore les règles candidates, celui où l’on en choisit une et celui où on l’évalue. Utiliser une période pour choisir entre un modèle A et un modèle B exploite déjà ses résultats. Si l’on annonce ensuite le meilleur score de cette période comme une mesure indépendante, on oublie ce choix. Le petit exemple conserve S5 et S6 au-delà de la date de choix. Les exercices reprennent cette idée en demandant d’écrire explicitement quelles lignes sont visibles le jour de la décision.

Une règle peut aussi être apprise avec des exemples étiquetés. Supposons que des opérateurs aient associé à des éprouvettes le résultat d’un contrôle « conforme » ou « à revoir », effectué après leur mesure. Ajuster sur des anciennes éprouvettes un seuil qui sépare ces réponses constitue un apprentissage **supervisé**. Le résultat du contrôle joue le rôle d’étiquette. Pour vérifier le seuil sur d’autres éprouvettes, leurs étiquettes doivent venir d’une observation indépendante de sa prédiction. Si l’opérateur ne contrôle que les éprouvettes déjà signalées, les défauts des autres restent inconnus. Une analyse du journal des seules alertes sous-estimerait alors les cas manqués.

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

### Lire les quatre cases d’un tableau d’évaluation

Pour faire les calculs sans formule préalable, dessinez une ligne pour « signalé » et une pour « non signalé ». Dessinez ensuite une colonne pour « défaut effectivement présent » et une pour « défaut absent ». Placez les quatre étiquettes L1 à L4 dans ces cases. On compte deux vrais positifs (L1, L3), un faux positif (L2), zéro faux négatif et un vrai négatif (L4). Le mot « positif » indique que la règle a déclenché. Le mot « vrai » indique l’accord avec le contrôle réalisé ensuite.

Pour la précision, partez de la ligne des lots signalés. Sur trois alertes, deux correspondent à des défauts. Pour le rappel, partez de la colonne des lots défectueux. Sur les deux défauts, les deux ont été signalés. Faites maintenant le même dessin en remplaçant « signalé » par « inspecté avant le départ ». L3 change de ligne, car l’équipe n’a pas eu le temps de l’ouvrir. Le nombre de défauts dans le lot complet ne change pas. C’est le service effectivement rendu qui change.

Que devient la précision si l’équipe ne peut ouvrir aucun colis ? La division demandée serait zéro sur zéro : on la mentionne comme non calculable pour cette période. En revanche, si l’on sait par ailleurs que deux défauts étaient présents, le rappel des inspections reste calculable : zéro défaut inspecté sur deux. Un tableau bien tenu conserve numérateur et dénominateur en plus du taux affiché.

## Essai sur mannequin · Relire un capteur textile

Un prototype comporte une bande extensible dont on mesure la résistance pendant un essai mécanique sur mannequin. Le protocole fictif compare une position de repos et deux mises en tension. Le montage renvoie successivement 100, 110 et 120 ohms. Le changement relatif par rapport au repos se calcule en divisant l’écart par la valeur de repos. Pour 110 ohms, cela donne (110 − 100) / 100 = 0,10, soit 10 %. Pour 120 ohms, on obtient 20 %. Ces observations concernent le comportement du montage sur le banc. Elles n’indiquent rien sur la santé d’une personne.

Supposons que le laboratoire demande de revoir une zone du prototype dès que le changement atteint 15 %. Le premier relevé mis en tension reste sous ce seuil ; le deuxième déclenche une revue du contact et de la bande. Si la mesure manque, écrire « à remesurer » et garder la case vide. Une valeur de repos égale à zéro empêcherait de calculer le changement relatif. Si l’on resserre le connecteur avant le deuxième essai, le signal peut changer pour une raison indépendante du tricot. Refaire le même cycle avec la fixation contrôlée donne à l’équipe un moyen de départager ces explications. Le seuil de 15 % appartient au scénario d’apprentissage.

### Un fil pour analyser la sueur

Un projet de textile de santé pose une autre question. Sur un bandeau tissé, le fil sensible a-t-il reçu assez de liquide pour que le lecteur fournisse une donnée exploitable ? Au tableau, comparez deux lignes de banc : « témoin valide, fil humide, indice 0 » et « témoin valide, fil humide, lecture absente ». La première ligne conserve le zéro reçu. La seconde déclenche une nouvelle acquisition. Ce choix simple prépare la lecture du dossier *Du fil sensible à une décision vérifiable*, où le bandeau côtoie une électrode tricotée pour recueillir un électrocardiogramme (ECG). Le scénario du banc emploie de la sueur artificielle.

## Exercices de fin de séance

1. **Un échantillon à la frontière.** Un tissu de 180 g/m² arrive. Les centres, gardés fixes pour cette affectation, sont 130 et 230. Quel groupe choisir ? Quelle phrase faut-il ajouter au contrat pour que deux programmes donnent le même résultat ?
2. **Choisir une quantité.** Retrouvez l'erreur de la règle « dernière vente » sur S5 et S6. À la fin de S6, prévoyez S7 par la moyenne des deux dernières semaines. L'acheteuse a 4 pièces utilisables et reçoit des colis de 3. Combien de colis ajouter pour atteindre ou dépasser la prévision, sans autre réserve ?
3. **Moins de places.** Une seule personne peut désormais inspecter un lot. Gardez les scores et le seuil du tableau. Recalculez le rappel et la précision des inspections. Écrivez un message exact pour L3.

## Corrigé des exercices

1. Les distances valent 180 − 130 = 50 et 230 − 180 = 50. Les deux groupes conviennent autant au sens du critère. On peut décider « en cas d'égalité, prendre le centre de plus petit grammage ». La règle donne alors 130. Si l'on décidait ensuite de réentraîner les centres, ce serait une autre opération, à documenter.
2. La dernière vente prévoit 14 puis 9. On observe 9 puis 13. Les erreurs 5 et 4 donnent 4,5 pièces en moyenne sur le test. Pour S7, la moyenne de S5 et S6 est (9 + 13) / 2 = 11. Il manque 11 − 4 = 7 pièces. Deux colis apportent 6 et laissent le total à 10. Trois colis apportent 9 et portent le stock à 13. La réponse est 3 colis selon la règle donnée.
3. Avec un créneau, L1 seul est inspecté et son défaut est confirmé. La précision des inspections vaut 1/1 ; le rappel vaut 1/2. Les alertes continuent de signaler L1, L2 et L3. Message possible : « L3 a atteint le seuil de 0,70. Le seul créneau a été attribué à L1. L3 attend un contrôle. » Pour cette décision réelle, le défaut de L3 n'était pas encore connu.

### Pour relire le manuel

Pour prolonger les calculs, lire K. P. Tran (2026), §§ 9.1–9.2 sur le sens d’une ligne et la date d’une information. Reprendre ensuite les §§ 10.1 et 10.3 avec la file de la capsule Indigo. Changer uniquement le nombre de places et indiquer quelles quantités varient permet de distinguer la règle de signalement de la capacité réelle de l’équipe.
