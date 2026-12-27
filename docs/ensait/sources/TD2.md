# TD2 · Décider avant le départ des colis

À 14 h, une équipe peut ouvrir **deux** colis de vêtements avant le passage du transporteur. Le score de chaque colis est connu à 14 h. Le défaut réel est connu après une vérification indépendante des six colis. Vous allez comparer ce que l'algorithme signale à ce que l'équipe peut effectivement vérifier. Durée 60 minutes.

## Les six colis

Le score est compris entre 0 et 1. Une valeur élevée place un colis plus haut dans la liste. Pour cet exercice, le seuil est 0,60 inclus. Les scores égaux sont départagés par l'ordre du tableau. La colonne de droite sert uniquement à évaluer la règle après coup.

| Colis | Article | Score à 14 h | Défaut confirmé après contrôle |
|:---|:---|---:|:---|
| C1 | robe | 0,90 | oui |
| C2 | chemise | 0,80 | non |
| C3 | robe | 0,80 | oui |
| C4 | veste | 0,60 | oui |
| C5 | chemise | 0,40 | non |
| C6 | veste | 0,30 | oui |

## Exercice 1 · Séparer alerte et contrôle (15 min)

Écrivez les identifiants signalés, contrôlés avant le départ et signalés mais en attente. Sur les quatre défauts confirmés, combien sont signalés ? Combien se trouvent dans les deux colis ouverts ? Calculez la proportion de défauts parmi les colis ouverts. Si la consigne passe à trois ouvertures, indiquez exactement quels résultats changent.

## Exercice 2 · Vérifier une affirmation (10 min)

Une note de service annonce « Les articles ayant le score 0,80 sont défectueux dans 80 % des cas. » Vérifiez ce que les deux colis à 0,80 permettent de dire. Proposez un relevé qui aiderait à étudier cette affirmation sur plusieurs semaines, y compris pour les colis peu souvent ouverts.

## Exercice 3 · Le signe d'une fuite temporelle (15 min)

Quatre semaines consécutives ont donné 18, 22, 20 et 24 ventes de vestes. Un tableau annonce 22 comme prévision de la semaine 4 car son auteur a fait la moyenne de 20 et 24. Reconstruisez les prévisions des semaines 3 et 4 avec la moyenne des **deux semaines antérieures**, puis avec la dernière valeur connue. Calculez pour chaque règle la moyenne des écarts absolus sur ces deux semaines. Quel choix mérite un essai sur une autre période ? Citez une raison pour laquelle deux semaines suffisent mal à trancher.

## Exercice 4 · Examiner une recommandation de mise en rayon (20 min)

La fiche validée pour la jupe J8, coloris nuit, révision 2, fixe un lavage à 30 °C. Une ancienne révision 1 indique 40 °C. Une robe R8 porte également le nom commercial « Nuit ». Trois réponses sont proposées pour la jupe :

1. « 40 °C, car la fiche J8 de l'an dernier le dit. »
2. « 30 °C d'après J8, rév. 2, ligne lavage. Le séchage reste à confirmer. »
3. « 30 °C et sèche-linge autorisé, la robe Nuit a cette consigne. »

Choisissez les affirmations que la fiche courante permet d'afficher. Expliquez chaque rejet et précisez l'action humaine si la fiche J8 n'est plus accessible. Écrivez le plus petit jeu de tests capable de distinguer confusion d'article, confusion de date et ajout d'une consigne sans source.

## Corrigé détaillé du TD2

**1. Refaire la file au moment du choix.** C1, C2, C3 et C4 atteignent le seuil, C4 inclus car il vaut exactement 0,60. Les deux places vont à C1 et C2, puisque C2 précède C3 dans le tableau. La file d'attente contient C3 et C4. En ouvrant ensuite la colonne « défaut », on trouve quatre vrais défauts (C1, C3, C4, C6). Trois ont déclenché une alerte, soit 3/4 = 75 %. Un seul est contrôlé à temps, soit 1/4 = 25 %. Parmi les deux colis ouverts, la proportion qui présente un défaut est 1/2 = 50 %. Les dénominateurs répondent à deux questions différentes.

Avec trois places, on ouvre aussi C3. C4 reste en attente. Le seuil signale toujours trois vrais défauts sur quatre. Les contrôles couvrent désormais 2/4 des vrais défauts et 2/3 des colis ouverts ont un défaut. C6 est toujours sous le seuil. Remplacer l'ordre du tableau par un ordre décidé après avoir vu les défauts donnerait un avantage fictif.

**2. Lire « 0,80 ».** Sur les deux colis qui portent cette valeur, un seul a un défaut, soit 1/2. Le calcul est descriptif et l'effectif est deux. Pour examiner la calibration (accord entre un risque annoncé et une fréquence observée), conserver les scores *avant* inspection et constituer des groupes de scores voisins. Faire auditer des colis tirés au sort aussi sous le seuil, puis compter les défauts et les audits dans chaque groupe. Si le taux de sondage varie, en tenir compte dans les estimations. Distinguer une série très courte d'une tendance répétée et examiner les modèles d'articles séparément si leur composition change.

**3. Revenir au bon instant.** Quand on prépare la semaine 4, sa vente finale de 24 est encore inconnue. La valeur de 22 obtenue dans l'énoncé a donc utilisé le futur.

| Semaine visée | Ventes réelles | Moyenne des deux précédentes | Écart absolu | Dernière valeur | Écart absolu |
|:---|---:|---:|---:|---:|---:|
| 3 | 20 | (18 + 22)/2 = 20 | 0 | 22 | 2 |
| 4 | 24 | (22 + 20)/2 = 21 | 3 | 20 | 4 |

La moyenne sur deux semaines donne (0 + 3)/2 = 1,5 veste d'erreur absolue moyenne. La dernière valeur donne (2 + 4)/2 = 3 vestes. Sur ce petit essai, la moyenne mobile mérite une évaluation ultérieure. Deux points pourraient appartenir à la même promotion. Pour annoncer une performance, figer le choix puis évaluer sur des semaines ultérieures restées à part.

**4. Contrôler chaque consigne.** La réponse 2 cite la référence, la révision et le champ appropriés. On peut afficher le lavage à 30 °C. On garde le séchage à confirmer. Dans 1, la révision a expiré. Dans 3, le nom de coloris a servi à joindre deux articles différents et la source J8 ne dit rien du séchage. Si l'atelier a besoin d'une étiquette complète, garder celle-ci en attente et demander au responsable produit la fiche validée de J8. Un journal utile indique la référence, la révision consultée, le champ vérifié et la personne qui a validé.

| Test de régression | Une seule modification | Résultat attendu |
|:---|:---|:---|
| Article | Fournir seulement la fiche R8 de même coloris | Aucune consigne publiée pour J8 |
| Révision | Fournir les deux révisions J8 dans l'ordre inverse | Toujours 30 °C avec la révision 2 |
| Champ manquant | Fournir J8 rév. 2 sans champ « séchage » | Lavage confirmé, séchage en attente |

**Pour en discuter.** Si un colis ouvert contient une étiquette erronée, qui peut autoriser le remplacement ? Donnez le nom d'un rôle dans l'atelier et l'information dont cette personne a besoin. L'algorithme peut préparer une file et un dossier. L'autorisation demande une responsabilité identifiée.
