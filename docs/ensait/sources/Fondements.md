# Comment transformer un besoin d’atelier en algorithme ?

Une styliste veut « garder les bonnes bandes » avant de coudre une poche. Sana garde une bande de 12 mm. Louis la met de côté : il a compris « moins de 12 mm ». Ils ont lu le même nombre. Pour pouvoir leur confier une série de cinq cents bandes, il faut d’abord écrire ce que le mot « bonne » signifie, puis trouver une manière de vérifier que la règle fait bien ce que demande la styliste. Le premier outil du cours est une feuille de papier divisée en trois colonnes : ce que je reçois, ce que je décide, ce qui me permettra de vérifier.

## Question, méthode, programme

Un **problème** décrit le résultat recherché pour des entrées admissibles. Un **algorithme** donne des opérations assez précises pour qu’un exécutant les suive. Pour les problèmes de ce cours, chaque entrée admissible conduit en un nombre fini d’étapes à une sortie prévue. Un **programme** exprime la procédure dans une langue que la machine peut exécuter. Plusieurs algorithmes peuvent résoudre le même problème ; le même algorithme peut se programmer dans plusieurs langages. La **spécification**, ou contrat, définit les entrées, la sortie attendue et les conditions du résultat. Elle nous permet de juger deux solutions différentes.

| À préciser | Exemple pour la bande de maille |
|---|---|
| Objet et unité | Une bande porte une référence, une largeur en millimètres et une fiche de contrôle. |
| Entrées possibles | Une largeur mesurée ou absente. La fiche est validée ou en attente. |
| Sorties possibles | « mesurer », « écarter », « attendre » ou « accepter ». Chaque mot désigne un geste. |
| Résultat à garantir | « accepter » exige une largeur de 10 à 12 mm inclus et une fiche validée. |
| Fin du traitement | Quatre issues possibles pour une bande. Pour un lot, arrêter quand la dernière bande est traitée. |

Le **cahier des charges** précise le besoin industriel. Le **contrat** en retient ce qui doit être calculable. Si une valeur manque, « à mesurer » donne à l’équipe un prochain geste précis. Si la consigne autorise les deux extrémités, chacun doit pouvoir retrouver « accepter » pour 10 mm comme pour 12 mm lorsque la fiche est validée.

## Penser en étapes avant de coder

1. **Décomposer.** Traiter séparément l’absence de mesure, la largeur utilisable, puis l’état de la fiche. Pour chaque branche demander « que fait la personne au poste suivant ? ».
2. **Choisir une représentation.** Une rangée de tableau représente une bande. Son identifiant reste un texte. Sa largeur est un nombre dans l’unité fixée. Une mesure absente conserve une valeur distincte.
3. **Abstraire.** Garder la largeur et la fiche pour cette décision. La couleur, essentielle pour assortir un vêtement, n’entre pas dans la règle de largeur. Expliquer pourquoi on peut l’écarter évite de perdre une information utile par habitude.
4. **Tracer et mettre en défaut.** Faire agir une personne comme la machine. Une autre prépare une entrée qui l’obligera à choisir entre deux lectures possibles de la consigne.
5. **Comparer.** Une fois la réponse juste sur le jeu d’essai, demander si la procédure utilise trop de lectures, de mémoire ou de places au contrôle. L’unité de coût dépend du poste.

**À faire.** Pauline propose de tester d’abord si la fiche est validée. La bande E4 n’a ni mesure ni fiche validée. Que demande le contrat ? Quelle observation suffirait à réfuter la proposition ?

**Correction.** Le contrat donne la priorité à l’acquisition de la largeur. On doit rendre « mesurer ». Si la nouvelle première ligne rend tout de suite « attendre » lorsqu’une fiche est en attente, elle masque l’absence de mesure sur E4. Cette seule entrée, appelée **contre-exemple**, suffit pour montrer que les deux règles diffèrent. On rétablit l’ordre, puis on rejoue E4 et une bande de 11 mm avec fiche en attente. Cette dernière doit encore rendre « attendre ».

## Quand écrire une règle et quand apprendre ?

Dans le tri de largeur, le patron donne les deux limites. Une ingénieure peut expliquer chaque rejet en relisant la mesure et le contrat. Pour repérer sur une photographie un défaut qui dépend de la lumière et de la texture, une procédure pourrait apprendre à partir d’images déjà inspectées. Une personne définit alors l’objet à repérer, choisit les exemples, la façon de mesurer une erreur et le recours prévu en cas d’incertitude. L’essai sur des rouleaux différents de ceux utilisés pour apprendre permet d’estimer si la méthode se transpose.

| Question | Règle écrite par l’équipe | Règle ajustée sur des exemples |
|---|---|---|
| D’où vient la décision ? | Le patron demande une largeur entre deux bornes données. | Un apprentissage choisit un paramètre, par exemple un seuil de retrait, selon un critère annoncé. |
| Quel travail précède l’usage ? | Écrire la règle, vérifier les unités et les cas limites. | Choisir les données et le critère, séparer les lots, entraîner, puis évaluer sur d’autres lots. |
| Que vérifier ? | Le programme respecte-t-il la règle ? La règle traduit-elle le besoin ? | Le programme applique-t-il le modèle voulu ? Quelles erreurs le modèle commet-il sur d’autres matières ? |
| Comment les associer ? | Une règle écarte les dossiers incomplets et limite les places d’essai. | Un modèle classe les dossiers complets. Une personne décide de la conduite à tenir en cas de doute. |

Le terme **intelligence artificielle**, ou **IA**, recouvre plusieurs traditions. Des systèmes symboliques utilisent des règles et une recherche explicites. L’**apprentissage automatique** désigne les méthodes qui ajustent des paramètres à partir d’exemples. Un modèle appris se calcule lui aussi par des algorithmes. Il peut, une fois entraîné, rendre exactement la même prédiction à chaque appel. À l’inverse, une procédure classique peut tirer au hasard les lots d’un audit. Le hasard, à lui seul, ne distingue donc pas les deux démarches.

**En binôme.** Pour commander des tee-shirts en cartons de douze, distinguez ce qu’on peut imposer exactement de ce qui doit être estimé. **Correction.** L’arrondi à un nombre entier de cartons relève d’une règle explicite du fournisseur. Les ventes de la prochaine semaine sont inconnues. On peut les estimer par une moyenne du passé puis comparer cette référence à un modèle appris, en les évaluant sur les mêmes semaines futures. Une prévision en pièces doit encore être transformée en une commande conforme.

## Quelques dates pour comprendre les outils d’aujourd’hui

| Repère | Ce qui change pour le concepteur |
|---|---|
| 1950 · Alan Turing | Le jeu de l’imitation déplace une question abstraite sur la pensée vers une situation où l’on observe une conduite. Dans nos exercices aussi, le choix du test influence la conclusion. |
| 1955–1956 · Dartmouth | La proposition écrite en 1955 prépare l’école d’été de 1956. Elle met en discussion langage, apprentissage et raisonnement. Plusieurs voies de recherche coexistent dès le départ. |
| 1997 · Deep Blue | La victoire dans le match contre Garry Kasparov illustre la puissance de la recherche de coups combinée à une évaluation des positions, pour un jeu dont les règles sont connues. |
| 2012 · AlexNet | Un réseau apprend sur des images annotées à reconnaître des catégories. Pour l’inspection textile, cette idée amène immédiatement deux questions : qui annote, et sur quels rouleaux teste-t-on ? |
| 2016 · AlphaGo | Une méthode qui combine réseaux appris et recherche remporte un match contre Lee Sedol. Un programme peut donc faire travailler ensemble ces deux approches. |
| 2017, puis 2022 · Transformer et dialogue | En 2017 le Transformer exploite l’attention entre éléments d’une séquence. En 2022, la mise à disposition de ChatGPT illustre la diffusion d’interfaces conversationnelles capables de proposer un texte ou du code. Leur proposition se vérifie sur le contrat et sur des exemples. |

Pour retrouver les travaux et les démonstrations : [Turing, 1950](https://doi.org/10.1093/mind/LIX.236.433) ; [proposition de Dartmouth, 1955](https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html) ; [Deep Blue, histoire du projet IBM](https://www.ibm.com/history/deep-blue) ; [Krizhevsky, Sutskever et Hinton, 2012](https://proceedings.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) ; [AlphaGo, historique du projet](https://deepmind.google/research/breakthroughs/alphago/) ; [Vaswani et ses collègues, 2017](https://arxiv.org/abs/1706.03762) ; [présentation publique de ChatGPT, 2022](https://openai.com/index/chatgpt/).

## Du papier au clavier

Avant d’ouvrir Python, écrire une entrée qui doit réussir, une qui doit échouer et une entrée pour laquelle il manque une information. Le chapitre suivant met ces exemples en code. Essayez d’abord de dire à voix haute ce que vaut la case du compteur après chaque bande. Le gestionnaire de stock qui compte des pièces disponibles et la technicienne qui compte des bandes acceptées emploient la même structure de calcul.
