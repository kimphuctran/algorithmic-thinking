# TD · De la coupe au départ de la capsule Indigo

Ce travail dirigé (TD) de deux heures s’adresse aux **étudiants de première année de l’ENSAIT**. Vous travaillez en binôme sur papier. À Roubaix, l’atelier prépare la capsule Indigo d’une petite marque. Le matin, il faut réserver une longueur continue pour le prototype de chemise. À 14 h, les colis des séries déjà confectionnées attendent le transporteur. Avant le départ, une boutique demande de vérifier le texte d’une étiquette. Vous prenez le rôle du magasinier, puis celui de la responsable qualité. À la fin des deux heures, un autre binôme doit pouvoir reprendre votre dossier et expliquer chaque décision à partir de la bonne fiche.

Le prototype du matin et les articles déjà emballés appartiennent à la même collection. Les documents ne donnent aucune correspondance entre un rouleau et un colis précis. Si la réservation du prototype change, il faudra préciser quelles décisions de l’après-midi sont réellement touchées. Toutes les valeurs proposées sont fictives.

## Ce que vous allez remettre

Les lettres sur les documents servent à les retrouver tout au long du dossier. R03 repère un rouleau, C3 un colis, F2 une fiche documentaire et J8 une jupe. « min » signifie minutes depuis le début de la séance ; « 14 h » est l’heure à laquelle la file des colis doit être fixée. Une case contenant « … » attend votre prévision.

Préparez quatre feuilles ou quatre zones sur une même feuille. Intitulez-les **bon de coupe**, **file de contrôle**, **bilan après audit** et **visa d’étiquette**. Un membre du binôme lit les fiches dans leur ordre. L’autre garde la mémoire de l’algorithme et annonce le résultat. Échangez les rôles à la minute 50. Python peut servir à comparer les résultats après le travail sur papier.

| Temps depuis le début | Travail demandé | Trace à conserver |
|---|---|---|
| 0–10 min | Lire la demande et fixer les unités | Contrat de la coupe |
| 10–30 min | Filtrer les rouleaux et départager les ex æquo | Bon de coupe justifié |
| 30–50 min | Mettre la règle à l’épreuve et interroger un index | Tests et deux recherches tracées |
| 50–70 min | Ordonner les colis avec les informations disponibles à 14 h | File datée et signée |
| 70–90 min | Auditer la couverture et vérifier une prévision | Trois fractions et deux erreurs moyennes |
| 90–110 min | Examiner les preuves avant impression | Visa par champ et trois contre-épreuves |
| 110–120 min | Transmettre le dossier et rejouer deux changements indépendants | Réponse orale et billet de sortie |

Les calculs guidés et les feuilles à remplir constituent le travail en séance. Les quatre extraits du corrigé sont regroupés dans le fichier [td_capsule_indigo.py](https://kimphuctran.github.io/algorithmic-thinking/ensait/labo/python/td_capsule_indigo.py). Lancez-le après la séance pour retrouver le bon de coupe, la recherche de longueur et la file de contrôle. Les variantes de spécialité permettent de reprendre le dossier à votre rythme.

Une fois votre prévision tracée à la main, vous pouvez ouvrir l’[atelier Capsule Indigo](https://kimphuctran.github.io/algorithmic-thinking/ensait/labo/capsule-indigo.html). Dans le dossier téléchargé, la même page se trouve à `labo/capsule-indigo.html`. Entrez d’abord les données initiales. Comparez une seule ligne de votre trace à l’écran, puis changez une seule donnée. Cette vérification peut prendre place dans les dix dernières minutes ou être reprise après le TD.

Le manuel de référence est le manuscrit soumis par l’auteur. Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. University textbook, December 2026. Les numéros de section ci-dessous renvoient à ce manuscrit. La section 3.6 aide à rédiger le contrat, la section 3.8 à choisir des vérifications. Aucune lecture préalable n’est requise.

## 0–10 min · Comprendre la commande de coupe

Sur le bon manuscrit, on lit « **Chemise d’essai, indigo, une pièce de 3,00 m, sans raccord** ». Dans le magasin, toutes les longueurs sont écrites en centimètres. Un mètre vaut cent centimètres. Le statut « OK » signifie que le contrôle a autorisé l’emploi. Un rouleau marqué « attente » est physiquement là, mais reste indisponible pour cette coupe. La *longueur libre* est celle que le magasin peut encore réserver sur **ce** rouleau.

1. Dessinez une bande de 30 cm sur papier ou sur le tableau. À l’échelle 1 pour 10, quelle longueur réelle représente-t-elle ? Placez à côté deux bandes séparées de 15 cm. Entourez la disposition qui respecte le patron.
2. Traduisez la commande en trois questions dont la réponse est oui ou non. Complétez cette phrase : « Un rouleau est admissible si sa teinte …, son statut … et sa longueur libre … ». Le mot *et* impose de satisfaire les trois conditions sur la même ligne.
3. Décrivez le résultat attendu en trois lignes : ce que le magasin fournit, ce que vous rendez en cas de succès, et ce que vous rendez si tous les rouleaux échouent. Un besoin nul est une demande mal saisie. Convenez d’un moyen de le distinguer d’un stock valide où rien ne convient.

### Document magasin · Fiches dans l’ordre de lecture

| Référence | Teinte | Longueur libre (cm) | Statut |
|---|---|---:|---|
| R04 | indigo | 320 | OK |
| R02 | indigo | 300 | attente |
| R06 | écru | 300 | OK |
| R03 | indigo | 320 | OK |
| R07 | indigo | 290 | OK |

## 10–30 min · Choisir la pièce sans perdre son identité

Le magasin réserve le rouleau admissible **le plus court**, afin de garder les pièces plus longues pour d’autres patrons. Si deux longueurs sont égales, la plus petite référence dans l’ordre alphabétique l’emporte. Les références du tableau ont toutes le même format, avec deux chiffres. La *mémoire* de l’opération peut tenir sur un Post-it : un candidat, avec sa longueur et son code. Au départ, le Post-it est vide.

Pendant les 8 premières minutes, complétez la grille. Comparez au besoin exprimé en cm. La colonne « avant → après » contient le code sur le Post-it juste avant puis juste après la lecture. Indiquez une raison pour chaque conservation ou remplacement.

| Fiche | Bonne teinte ? | OK ? | Longueur suffisante ? | Avant → après |
|---|---|---|---|---|
| R04 |  |  |  | aucun → … |
| R02 |  |  |  | … → … |
| R06 |  |  |  | … → … |
| R03 |  |  |  | … → … |
| R07 |  |  |  | … → … |

Pendant les 7 minutes suivantes, échangez les grilles. Un autre algorithme remplace son premier candidat uniquement si le suivant est *strictement* plus court. Sur quelle fiche les deux traces se séparent-elles ? Écrivez un pseudo-code qui permet à votre partenaire de recommencer sans vous poser de question. Expliquez la phrase « meilleur candidat parmi les fiches déjà lues » après la troisième puis après la quatrième fiche. Cette propriété conservée à chaque tour s’appelle un *invariant*.

Utilisez les 5 dernières minutes pour renseigner le bon. Écrivez le code du rouleau, la longueur avant réservation, la longueur réservée et le reliquat. Quel choix de structure conserve les données nécessaires : une liste de fiches, un ensemble de longueurs, ou un dictionnaire avec une clé par teinte ? Pour le dictionnaire, précisez ce que doit contenir la valeur associée à « indigo ».

## 30–50 min · Mettre deux recherches à l’épreuve

**Dix minutes pour quatre essais.** Pour chaque ligne, prédisez le résultat avant de programmer quoi que ce soit. Toutes les pièces mentionnées ici sont admises et indigo. Ajoutez un cinquième test pour un besoin égal à zéro. Un *test* associe une entrée précise et un résultat attendu. Le succès sur un exemple ne règle pas à lui seul tous les cas.

| Stock indépendant | Besoin | Résultat que vous attendez | Erreur que l’essai pourrait révéler |
|---|---:|---|---|
| A de 300 cm | 300 cm | … | … |
| B de 320 cm, puis A de 320 cm | 300 cm | … | … |
| Aucune fiche | 300 cm | … | … |
| A de 150 cm et B de 150 cm | 300 cm | … | … |

**Dix minutes pour un index.** Un autre jour, le magasin vous remet un index **déjà trié**, limité aux rouleaux admis de la bonne teinte. Il contient les longueurs 290, 300, 320, 320, 360 cm. Les positions sont 0, 1, 2, 3, 4. Retrouvez la première longueur au moins égale à **315 cm**, puis à **370 cm**. Commencez avec la borne gauche 0 incluse et la borne droite 5 exclue. La zone [0, 5[ contient 0, 1, 2, 3 et 4. La borne 5 repère la séparation juste après la dernière fiche. La position du milieu est la partie entière de la demi-somme des deux bornes. Par exemple, la moitié de 5 vaut 2,5 et sa partie entière vaut 2.

| Besoin | Bornes avant lecture | Position et valeur lue | Borne à déplacer | Bornes après lecture |
|---|---|---|---|---|
| 315 cm, premier tour | [0, 5[ | … | … | … |
| 315 cm, tour suivant | … | … | … | … |
| 370 cm, premier tour | [0, 5[ | … | … | … |
| 370 cm, tour suivant | … | … | … | … |

Quand la valeur du milieu est trop petite, elle et toutes celles situées à sa gauche peuvent être éliminées. Quand elle suffit, une position encore plus à gauche peut convenir. Demandez-vous ce qui se passe quand les bornes se rejoignent à 5. À partir de ces seules longueurs, pouvez-vous signer un bon de coupe portant une référence ? Pour retrouver la raison de chaque élimination dans le manuel, lire la section 4.1. Les sections 5.1 et 5.2 distinguent ensuite la justification de la réponse et le travail nécessaire pour l’obtenir.

## 50–70 min · Constituer la file avant le passage du transporteur

À 14 h, la responsable qualité peut ouvrir **deux colis**. Elle reçoit des scores de priorité et la liste dans l’ordre d’enregistrement. La règle signalée par l’atelier retient les scores **au moins égaux à 0,60**, range ces colis par score décroissant, puis conserve l’ordre d’enregistrement en cas d’égalité. Le seuil se traduit par `score >= 0.60` lorsque les scores sont saisis de 0 à 1 en Python. Dans le corrigé, les scores sont écrits en centièmes entiers pour que 0,60 devienne exactement 60. Un score se lit en centièmes : 0,80 est plus élevé que 0,60. Les défauts réels ne seront établis que plus tard. Masquez le tableau d’audit de la section suivante jusqu’à ce que votre file soit écrite.

| Ordre | Colis | Article | Score disponible à 14 h |
|---:|---|---|---:|
| 1 | C1 | robe | 0,90 |
| 2 | C2 | chemise | 0,80 |
| 3 | C3 | robe | 0,80 |
| 4 | C4 | veste | 0,60 |
| 5 | C5 | chemise | 0,40 |
| 6 | C6 | veste | 0,30 |

Pour faire un premier essai, écrivez A, B, C sur trois cartes, avec les scores 0,85, 0,55 et 0,70. Placez les cartes retenues à gauche. Avec une seule place de contrôle, glissez un crayon après la première carte de cette file. La carte retenue qui vient après le crayon reste en attente. La carte sous le seuil reste à part. Appliquez maintenant ce geste aux six colis.

1. Notez les codes signalés dans l’ordre. Tracez une barre après la deuxième place. Copiez sur le bordereau les codes **à ouvrir**, **signalés en attente** et **sous le seuil**. Vérifiez que chaque colis apparaît une seule fois.
2. Précisez quelle règle de départage a décidé du sort de C2 et de C3. Pourquoi cette règle diffère-t-elle du départage des rouleaux ?
3. Figez sur le papier le seuil, l’heure, la capacité et l’ordre de la file. Votre partenaire peut maintenant dévoiler l’audit. Ce geste sépare une décision prise avec les informations disponibles et le jugement porté sur elle après coup. Dans le manuel, la section 10.1 suit le passage d’un score à un signalement puis à une décision, et la section 10.3 introduit la capacité de traitement.

## 70–90 min · Évaluer ce qui a réellement été fait

**Douze minutes pour l’audit.** Les contrôles indépendants complets, y compris les contrôles différés, ont établi les résultats suivants.

| Colis | C1 | C2 | C3 | C4 | C5 | C6 |
|---|---|---|---|---|---|---|
| Défaut confirmé | oui | non | oui | oui | non | oui |

Pour chaque question, écrivez d’abord « parmi … », puis le numérateur et le dénominateur. Deux questions peuvent porter sur les mêmes colis et demander des fractions différentes.

| Question | Groupe de départ | Sous-groupe compté | Fraction puis pourcentage |
|---|---|---|---|
| Parmi les défauts confirmés, combien ont été signalés ? | … | … | … |
| Parmi les défauts confirmés, combien ont été ouverts à temps ? | … | … | … |
| Parmi les colis ouverts à temps, combien avaient un défaut ? | … | … | … |

Un collègue lit « 0,80 » comme « 80 % des colis de ce groupe sont défectueux ». Combien de colis portent ce score aujourd’hui ? Quelle proportion de défauts observez-vous sur ces colis ? Précisez ce qu’il faudrait enregistrer sur plusieurs semaines pour pouvoir étudier la signification du score.

**Huit minutes pour repérer une fuite temporelle.** La boutique veut préparer le prochain réassort de vestes. Les ventes réalisées pendant quatre semaines successives sont 18, 22, 20 puis 24 unités. Pour prévoir S4, un tableur propose (20 + 24)/2 = 22. Cachez S4. Pourriez-vous obtenir ce calcul le dimanche soir à la fin de S3 ? Rejouez deux méthodes : la moyenne des deux semaines qui précèdent, puis la dernière valeur connue.

| Semaine visée | Prévision moyenne sur 2 | Écart absolu (pièces) | Prévision dernière valeur | Écart absolu (pièces) |
|---|---|---|---|---|
| S3 | … | … | … | … |
| S4 | … | … | … | … |
| Moyenne des écarts |  | … |  | … |

La section 9.2 du manuel reprend la question « cette information était-elle disponible à la date de prévision ? ». Un écart absolu est une distance. Prévoir 19 et vendre 21, ou prévoir 23 et vendre 21, donne dans les deux cas un écart de 2 pièces. Décidez quelle méthode mérite un essai ultérieur, puis écrivez une raison pour laquelle deux semaines suffisent mal à choisir définitivement.

## 90–110 min · Donner un visa pour chaque mention d’étiquette

Juste avant l’impression, la boutique présente trois pièces justificatives. Le nom commercial « Nuit » apparaît sur deux articles. Sur la collection concernée, la règle de publication exige la bonne référence, la révision validée en vigueur et un champ documenté. La personne responsable du produit donne le visa final.

| Document | Produit | Révision | Champ lavage | Champ séchage |
|---|---|---|---|---|
| F1 | Jupe J8, coloris nuit | 1, ancienne | 40 °C | non renseigné |
| F2 | Jupe J8, coloris nuit | 2, validée en vigueur | 30 °C | non renseigné |
| F3 | Robe R8, nom commercial Nuit | 1, validée pour R8 | non utilisé ici | sèche-linge autorisé |

La boutique prépare l’étiquette de **J8**. Lisez les trois propositions. Soulignez chaque affirmation séparément et notez le document qui pourrait l’établir.

- Proposition A. « Lavage à 40 °C, selon la fiche J8 de l’an dernier. »
- Proposition B. « Lavage à 30 °C d’après J8 révision 2, ligne lavage. Séchage à confirmer. »
- Proposition C. « Lavage à 30 °C et sèche-linge autorisé, la robe Nuit a cette consigne. »

Renseignez le visa de la jupe et proposez trois essais très courts. Dans le premier, on fournit uniquement la fiche R8. Dans le deuxième, on présente les deux versions de J8 en inversant leur ordre de lecture. Dans le troisième, on fournit seulement F2. Pour chacun, écrivez exactement ce que l’on peut publier. Si F2 devient inaccessible, à qui transmettre la demande et quelle information lui demander ? La section 12.1 du manuel étudie la sélection des sources ; la section 11.2 aide à relier la justification à l’action que le destinataire peut entreprendre.

| Champ de J8 | Texte autorisé ou action | Document, révision, champ | Décision restante et responsable |
|---|---|---|---|
| Lavage | … | … | … |
| Séchage | … | … | … |

## 110–120 min · Passer le dossier à l’équipe suivante

Votre partenaire reprend les quatre feuilles. Annoncez en moins d’une minute la pièce réservée, la file datée de 14 h et le texte du visa. Il choisit une des deux modifications ci-dessous. Revenez **à chaque fois** aux fiches initiales, changez une seule entrée et indiquez les cellules à mettre à jour.

- Le contrôle libère uniquement R02. Quel nouveau bon signer ? Quelles données justifieraient de recalculer la file de colis ?
- La responsable qualité obtient une troisième place, sans changer les scores. Qui s’ajoute à la liste ouverte ? Qui attend encore ? Recalculez les trois fractions d’audit.

La section 12.10 du manuel prolonge le geste de rejouer une décision d’expédition à partir des informations conservées. Individuellement, écrivez un billet de sortie de trois lignes : un nombre exact avec son unité ou son dénominateur, la condition qui permet de le calculer, et un exemple où le même chiffre conduirait à une autre décision.

## Après la séance · Trois prolongements au choix

**Matériaux textiles.** Trois rouleaux indigo admis peuvent servir à un panneau qui exige **300 cm utiles après relaxation**. M01 a 310 cm avant relaxation et un retrait estimé de 4 %. M02 a 308 cm et 2 %. M03 a 300 cm et 0 %. Le retrait est supposé uniforme dans le sens de coupe. Calculez les longueurs utiles. Choisissez la plus courte pièce suffisante. Construisez un cas où classer selon la longueur brute change le choix, puis indiquez que faire si l’information sur le retrait manque.

**Manche instrumentée.** Sur un mannequin, une couture conductrice est contrôlée par une mesure de résistance. Sans contact, reconnecter. Avec un contact établi et une résistance d’au moins 120 Ω, revoir la couture. Sinon, continuer. Quatre fiches arrivent : à 0 s, contact présent et 105 Ω ; à 1 s, contact absent et valeur manquante ; à 2 s, contact présent et 120 Ω ; à 3 s, contact présent et 118 Ω. Écrivez les actions. Une règle qui remplace toute absence par zéro et ne teste que la résistance aboutit-elle à la même trace ?

**Cartes TEX-KNOW.** La fiche T2, une côte fine, était correctement identifiée avec l’ancienne règle et devient erronée avec la nouvelle. Sur T3, un piqué, l’ancienne était erronée et la nouvelle est correcte. Quelles informations sont perdues en conservant uniquement le total de réponses exactes ? Quelle fiche rouvrir si la question est de comprendre une dégradation ? Les six cartes du dossier *Du fil sensible à une décision vérifiable* permettent ensuite de prolonger l’étude sur le même principe, à partir de données pédagogiques.

## Corrigé détaillé

### Lire le besoin et écrire le contrat

À l’échelle 1 pour 10, 30 cm de papier représentent 300 cm de tissu, soit 3,00 m. Deux bandes de 15 cm représentent également 300 cm *au total*. Pour obtenir le panneau d’une seule pièce, il faudrait les raccorder. La géométrie exigée par le patron rend la disposition en une bande recevable.

Les trois questions sont « est-ce indigo ? », « le contrôle a-t-il donné OK ? » et « la longueur libre de ce rouleau atteint-elle 300 cm ? ». Une seule réponse négative suffit pour refuser une fiche. Une longueur exactement égale à la demande suffit. Les fiches d’entrée ont des codes uniques et des longueurs libres entières positives ou nulles, en cm. Le besoin est un entier strictement positif. La sortie est le code du plus court rouleau admissible, départagé par ordre alphabétique. S’il n’y en a aucun, renvoyer `None`, qui représente l’absence de résultat. Face à un besoin nul, signaler une erreur de saisie. La personne chargée de la commande pourra alors corriger le besoin au lieu de demander un réassort.

### Retrouver la première divergence dans la mémoire du magasin

| Fiche | Teinte, statut, longueur | Meilleur avant | Meilleur après | Pourquoi ? |
|---|---|---|---|---|
| R04 | oui, oui, oui | aucun | R04 | 320 cm couvrent le besoin. |
| R02 | oui, non, oui | R04 | R04 | La mesure de longueur convient. Le contrôle reste en attente. |
| R06 | non, oui, oui | R04 | R04 | La couleur écrue empêche la réservation. |
| R03 | oui, oui, oui | R04 | R03 | 320 cm aussi. R03 vient avant R04. |
| R07 | oui, oui, non | R03 | R03 | Il manque 300 − 290 = 10 cm. |

Bon signé : « Réserver **300 cm sur R03**. Longueur libre avant réservation : 320 cm. Reliquat après coupe : 20 cm. » En mètres, 3,20 − 3,00 = 0,20 m. À la troisième fiche, R04 est le meilleur des trois premiers enregistrements et même le seul admissible. À la quatrième, R03 devient le meilleur des quatre. L’algorithme proposé par le collègue laisse R04 sur son Post-it à la quatrième fiche, puisque les deux longueurs sont égales. Sa trace reste R04 jusqu’à la fin.

```text
MÉMORISER « aucun candidat »
POUR chaque fiche, dans l’ordre du magasin
    SI la teinte convient ET le statut est OK ET la longueur suffit
        SI la mémoire est vide, mémoriser la fiche
        SINON SI elle est plus courte que le candidat, la mémoriser
        SINON SI elle est de même longueur et son code est plus petit, la mémoriser
RENDRE le code mémorisé, ou l’absence de candidat
```

Pourquoi peut-on effacer l’ancien candidat ? Avant de lire une fiche, la mémoire contient le meilleur de ce qu’on a déjà accepté. Une fiche rejetée ne peut pas le battre. Une fiche acceptée le bat uniquement lorsqu’elle a une longueur plus petite, ou la même longueur avec une référence plus petite. Après cinq lectures, « ce qu’on a déjà lu » est tout le stock. On examine cinq fiches, une fois chacune, et l’on garde un seul candidat, quelle que soit la taille du stock.

Une liste de fiches conserve l’identité et les longueurs répétées. Un ensemble des seules longueurs fusionne les deux valeurs 320 et perd les codes. Un dictionnaire par teinte peut convenir s’il associe une **liste** de rouleaux à « indigo ». S’il garde un seul rouleau par clé, l’ajout de R07 peut effacer R03. Le bon à signer a besoin d’une référence de rouleau.

### Tester une condition à la fois, puis la réaliser en Python

| Essai | Réponse attendue | Erreur détectée |
|---|---|---|
| A de 300 cm pour 300 | A | Écrire « strictement plus long » élimine une pièce exacte. |
| B puis A, tous deux de 320 cm | A | Garder le premier ex æquo rendrait B. |
| Stock vide et besoin valide | Aucun candidat | Le programme doit sortir même sans première ligne. |
| Deux pièces distinctes de 150 cm | Aucun candidat | Additionner les chutes donnerait un faux accord. |
| Besoin égal à zéro | Erreur de saisie | Une demande invalide ne doit pas devenir une promesse de stock. |

Pour choisir entre deux couples `(longueur, référence)`, Python compare d’abord la longueur. En cas d’égalité, il compare les références. Dans le code suivant, `None` est le Post-it vide, `==` pose une question d’égalité et `return` rend la réponse au magasin. Les fiches sont supposées conformes au contrat ci-dessus. La fonction contrôle la demande.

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
    if meilleur is None:
        return None
    return meilleur[1]

stock = [
    ("R04", "indigo", 320, "OK"), ("R02", "indigo", 300, "attente"),
    ("R06", "écru", 300, "OK"),  ("R03", "indigo", 320, "OK"),
    ("R07", "indigo", 290, "OK"),
]
assert choisir(stock, "indigo", 300) == "R03"
```

```python
def piece(code, cm):
    return (code, "indigo", cm, "OK")

assert choisir([piece("A", 300)], "indigo", 300) == "A"
assert choisir([piece("B", 320), piece("A", 320)], "indigo", 300) == "A"
assert choisir([], "indigo", 300) is None
assert choisir([piece("A", 150), piece("B", 150)], "indigo", 300) is None
try:
    choisir([], "indigo", 0)
except ValueError:
    pass
else:
    raise AssertionError("Une demande nulle aurait dû être refusée.")
```

### Tracer les deux recherches dans l’index trié

| Besoin (cm) | Avant | Milieu et valeur | Raisonnement | Après |
|---:|---|---|---|---|
| 315 | [0, 5[ | 2 : 320 | 320 suffit ; il faut encore chercher plus à gauche. | [0, 2[ |
| 315 | [0, 2[ | 1 : 300 | 300 ne suffit pas ; les positions 0 et 1 sont éliminées. | [2, 2[ |
| 370 | [0, 5[ | 2 : 320 | Trop court ; éliminer 0, 1 et 2. | [3, 5[ |
| 370 | [3, 5[ | 4 : 360 | Trop court ; éliminer 3 et 4. | [5, 5[ |

Pour 315 cm on trouve la position 2, première des deux pièces affichées à 320 cm. Pour 370 cm, la position d’insertion est 5, juste après la dernière pièce. Il faut conclure « aucune longueur suffisante » avant d’essayer de lire la case 5. Cet index permet de donner une longueur. Pour restituer un code sans ambiguïté, garder les couples (longueur, référence) triés dans cet ordre, parmi les rouleaux admis et de la teinte demandée. Une coupe ou un changement de statut doit alors mettre cet index à jour. Pour une petite commande unique sur un tableau non trié, le parcours direct évite cette préparation.

```python
def premiere_longueur(longueurs, besoin):
    gauche, droite = 0, len(longueurs)
    while gauche < droite:
        milieu = (gauche + droite) // 2
        if longueurs[milieu] < besoin:
            gauche = milieu + 1
        else:
            droite = milieu
    if gauche == len(longueurs):
        return None
    return gauche

longueurs = [290, 300, 320, 320, 360]
assert premiere_longueur(longueurs, 315) == 2
assert premiere_longueur(longueurs, 320) == 2
assert premiere_longueur(longueurs, 370) is None
assert premiere_longueur([], 300) is None
```

### Établir la file sans connaître l’audit

Sur les trois cartes d’entraînement, A et C franchissent le seuil. A est prioritaire et occupe la seule place, C reste signalé en attente, B est sous le seuil. Pour les six colis, la file triée est **C1, C2 | C3, C4**. C4 entre dans la file à 0,60 exactement. C2 et C3 ont le même score ; le règlement conserve leur ordre d’enregistrement. Au magasin, le départage cherchait le plus petit code. Ce sont deux choix métier qu’il faut écrire séparément.

| Action à 14 h | Codes | Justification à donner au transporteur |
|---|---|---|
| Ouvrir avant le départ | C1, C2 | Deux meilleures positions avec deux places disponibles. |
| Signaler et conserver en attente | C3, C4 | Seuil franchi, postes déjà occupés. |
| Ne pas signaler avec cette règle | C5, C6 | Scores sous 0,60. |

Le bordereau contient bien 2 + 2 + 2 = 6 identifiants distincts. Aucune conclusion de conformité individuelle ne découle du seul fait qu’un colis reste fermé. Si la politique du site demande de retenir un colis signalé en attente, le responsable applique ensuite cette politique à la file produite.

En Python, représentons 0,80 par l’entier 80 centièmes. Le tri est *stable* : deux scores égaux gardent leur ordre d’entrée. La fonction accepte la liste des scores, le seuil et la capacité. Elle ne reçoit pas les défauts constatés plus tard.

```python
def organiser_controle(fiches, seuil, places):
    if type(places) is not int or places < 0:
        raise ValueError("La capacité est un entier positif ou nul.")
    retenues = []
    for code, score in fiches:
        if score >= seuil:
            retenues.append((code, score))
    def score_de(fiche):
        return fiche[1]
    retenues.sort(key=score_de, reverse=True)
    file = [fiche[0] for fiche in retenues]
    return file[:places], file[places:]

scores = [("C1", 90), ("C2", 80), ("C3", 80),
          ("C4", 60), ("C5", 40), ("C6", 30)]
assert organiser_controle(scores, 60, 2) == (["C1", "C2"], ["C3", "C4"])
assert organiser_controle(scores, 60, 0) == ([], ["C1", "C2", "C3", "C4"])
assert organiser_controle([("X", 60)], 60, 1) == (["X"], [])
```

### Compter les défauts avec le bon dénominateur

Les quatre défauts établis sont **C1, C3, C4 et C6**. Prenez quatre jetons portant ces codes. C1, C3 et C4 sont dans la file des alertes. Seul C1 est aussi dans les colis ouverts à temps. Pour la troisième question, laissez les quatre jetons de côté et prenez ceux des deux colis ouverts, C1 et C2.

| Question | Groupe de départ | Cas comptés | Calcul |
|---|---|---|---|
| Défauts retrouvés par le signalement | 4 défauts | C1, C3, C4 | 3/4 = 75 % |
| Défauts effectivement vus avant le départ | 4 défauts | C1 | 1/4 = 25 % |
| Défauts parmi les ouvertures | 2 ouvertures | C1 | 1/2 = 50 % |

Pourquoi la première fraction reste-t-elle élevée alors que deux défauts signalés partent en attente ? Elle décrit la règle de signalement avant de tenir compte des deux postes de contrôle. Pourquoi C6 manque-t-il dans les deux premières listes de résultats ? Son score reste sous le seuil. Ajouter une place de contrôle ne change pas son score. Avec zéro place et les mêmes scores, la couverture à temps serait de 0/4. La proportion de défauts par ouverture serait indéfinie : aucun colis n’aurait été ouvert.

Dans le groupe de score 0,80, C2 est conforme et C3 présente un défaut. La fréquence observée vaut 1/2. Un score conçu pour ordonner des dossiers peut seulement exprimer une priorité. Si l’on veut le lire comme un risque annoncé, il faut comparer l’annonce et les fréquences observées sur de nombreux cas. Enregistrer pour chacun l’article, la date, le score avant contrôle, le statut de sélection et le verdict indépendant. Auditer aussi un échantillon de colis sous le seuil évite de prendre les seuls cas ouverts pour toute la production. Si les taux de sondage diffèrent entre groupes, en tenir compte dans le bilan global.

### Reconstituer ce qu’on savait le dimanche soir

Au soir de S2, seules 18 et 22 sont connues. Pour S3, leur moyenne vaut (18 + 22)/2 = 20 ; la dernière valeur connue est 22. On découvre ensuite 20 ventes. Au soir de S3, les deux derniers nombres disponibles sont 22 et 20. Pour S4, leur moyenne vaut 21 et la dernière valeur connue est 20. Les 24 ventes de S4 ne sont accessibles qu’une fois la semaine terminée. Les employer dans la prévision revient à regarder la réponse avant de répondre.

| Semaine | Ventes réelles | Moyenne sur 2 | Écart absolu | Dernière valeur | Écart absolu |
|---|---:|---:|---:|---:|---:|
| S3 | 20 | 20 | 0 | 22 | 2 |
| S4 | 24 | 21 | 3 | 20 | 4 |

La première méthode donne (0 + 3)/2 = **1,5 pièce** d’écart absolu moyen. Pour la seconde, (2 + 4)/2 = **3 pièces**. La moyenne sur deux semaines mérite donc un nouvel essai. Les deux semaines visées pourraient relever d’une même promotion, ou les ventes pourraient être limitées par une rupture de taille. Figer la méthode et la rejouer sur des semaines ultérieures donnera une comparaison plus informative.

### Viser uniquement ce que la fiche courante établit

| Champ | Texte ou action | Preuve | Suite à donner |
|---|---|---|---|
| Lavage de J8 | 30 °C | F2, J8, révision 2, champ lavage | Reporter cette valeur avec sa source dans le journal. |
| Séchage de J8 | À confirmer | F2, champ séchage vide | Demander la consigne au responsable produit. |

La proposition A copie une température réelle mais issue d’une ancienne révision. La proposition B transmet les deux états correctement. Dans C, le lavage à 30 °C peut être soutenu par F2 ; la permission de séchage vient de R8. Un nom commercial partagé entre deux vêtements ne permet pas de copier une consigne. Une mention sur le séchage reste donc en attente. Si l’impression exige une étiquette complète, garder celle-ci en attente de visa. Si F2 devient inaccessible, transmettre J8 et son coloris au responsable produit et demander la révision en vigueur avec les champs vérifiés avant une nouvelle impression.

| Test de régression | Résultat attendu | Cause d’erreur isolée |
|---|---|---|
| Présenter seulement F3 pour la demande J8 | Aucun champ validé pour J8 | Confondre le nom « Nuit » et la référence article. |
| Présenter F2 puis F1, puis recommencer dans l’ordre F1 puis F2 | Lavage 30 °C dans les deux essais | Accepter la dernière fiche lue au lieu de la révision en vigueur. |
| Présenter seulement F2, sans séchage | Lavage 30 °C ; séchage à confirmer | Compléter un champ vide par une affirmation sans preuve. |

### Transmettre le dossier et rejouer les changements

Exemple de transmission : « Réserver 300 cm sur R03 ; il restera 20 cm. À 14 h, avec un seuil inclus de 0,60 et deux places, C1 et C2 seront ouverts, C3 et C4 restent en attente. Pour J8, reporter 30 °C selon la révision 2 et demander le visa séchage au responsable produit. » Le mot *attente* ne désigne pas le même objet sur les trois feuilles. Dans le stock il vise une autorisation d’emploi, dans la file un manque de capacité, et sur l’étiquette une information à confirmer.

**Changement de statut seul.** R02 est maintenant un rouleau indigo admis de 300 cm. Il couvre exactement la demande et devient plus court que R03 et R04. Le nouveau bon porte R02, 300 cm réservés et zéro reliquat. Les données de la file restent celles de 14 h. Rien dans le dossier ne relie ce changement de statut à un score ou à une capacité d’ouverture.

**Changement de capacité seul.** Avec trois places, on ouvre C1, C2 et C3. C4 reste en attente ; C5 et C6 restent sous le seuil. Trois défauts sont toujours signalés sur quatre (75 %). Deux défauts sont ouverts à temps sur quatre (50 %). Deux des trois colis ouverts sont défectueux, soit 2/3, environ 66,7 %. Le bon de coupe et le visa d’étiquette demeurent justifiés par leurs propres documents.

Exemple de billet de sortie : « Parmi quatre défauts confirmés, un est ouvert à temps avec deux places. C1 est retenu dès la première place et C3 est troisième dans la file. Si la capacité passe à trois, l’ouverture de C3 porte la couverture à deux défauts sur quatre. »

### Correction des prolongements de parcours

**Matériaux.** Un retrait de 4 % laisse 96 cm à partir de 100 cm. La longueur utile attendue pour M01 est 310 × 0,96 = **297,6 cm**, insuffisante malgré les 310 cm lus avant relaxation. M02 donne 308 × 0,98 = **301,84 cm**. M03 donne **300 cm** et remplit exactement le besoin. Avec ces trois chiffres, le classement brut choisirait aussi M03. Pour tester la règle plutôt que cette coïncidence, retirez M03 et donnez à M01 une longueur brute de 307 cm. Une préférence pour la plus courte pièce brute choisirait M01, alors que 307 × 0,96 = 294,72 cm utiles et que M02 suffit. Si le retrait manque, demander une mesure avant de promettre la coupe. Le résultat dépend aussi du sens de coupe et du protocole d’essai.

**Manche instrumentée.** Interroger d’abord le contact. La branche « absent » conduit directement à reconnecter. La branche « présent » examine la valeur et inclut 120 Ω dans la zone de vérification. La suite est *continuer, reconnecter, revoir la couture, continuer*. À 1 s, transformer la valeur absente en zéro puis tester uniquement le seuil donnerait à tort « continuer ». Sur ce banc, le résultat commande un geste sur le montage. Il ne permet pas à lui seul d’attribuer une cause à la fibre ni de tirer une conclusion sur une personne. La même distinction entre absence et valeur mesurée s’applique au fil sensible au glucose dans le dossier de textiles de santé.

**Cartes TEX-KNOW.** A comme B réussissent un cas sur deux si l’on ne regarde que T2 et T3. Pourtant B perd la bonne décision sur T2 et répare celle de T3. Pour enquêter sur la dégradation, rouvrir en priorité T2 et retrouver sa spécification de référence. Le rapprochement par carte permet de voir ce qui a changé malgré un total identique. Ce petit exemple illustre la démarche d’audit présentée dans le projet de Kim Duc Tran et Kim Phuc Tran. [TEX-KNOW, dépôt de réplication](https://github.com/kimphuctran/TEX-KNOW).
