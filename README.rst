PC Airlines
^^^^^^^^^^^

Programme de gestion de données d'une compagnie aérienne

Conseils
========

**Vous disposez d'1 heure pour réaliser cet exercice.**

Ce que nous attendons de vous :

- l'écriture d'un code lisible et robuste
- l'utilisation du versionning
- l'écriture de test

Vous n'avez pas besoin :

- D'ajouter de nouvelle librairie
- D'améliorer l'affichage des routes sur le navigateur

Notes : 

- Le fichier ``data.py`` est hors limites de l'exercice. Il n'est présent que pour simuler l’existence d'une infra plus complexe. Vous pouvez le modifier mais ces modifications ne seront pas évaluées.
- Le dossier ``tests`` contient trois cas de tests pour vous aider à démarrer. Vous pouvez les modifier ou en ajouter d'autres.
- Les questions sont indépendantes et peuvent être traitées dans n'importe quel ordre. L'idée est plus importante que l'exécution : si vous avez une bonne idée mais pas le temps de la coder laissez un commentaire ça nous intéresse.


Quickstart
==========

Installation
------------

Cloner le repo git puis aller dans le dossier pc_airlines (la racine du projet).

Créer un environnement virtuel avec votre outil préféré, ou sinon :

``python3 -m venv .venv && source .venv/bin/activate``

Une fois dans votre environnement virtuel propre, entrer :

``pip install -r requirements.txt``

Exécution
---------

Pour lancer le site, exécuter :

``python -m pc_airlines``

ou pour l’exécuter avec flask :

``flask --app pc_airlines run --debug``

Test
----

Les tests tournent avec pytest. Pour tous les lancer :

``pytest tests``


Contexte
========

Nous sommes une compagnie aérienne internationale avec énormément de clients. En reprenant le projet vous devez être conscient que les performances et la stabilité sont très importantes pour le client. Le développeur précédent a laissé le projet dans un état discutable et vous devez répondre aux demandes du client tout en améliorant sa maintenabilité et les performances. Le client vous a prévenu qu'il n'accepterait pas d'avoir des régressions à chaque mise en prod comme c'était le cas précédemment.


Requête 1
---------

Un audit a montré que la fonction `book_flight` était fragile et peu maintenable. Il nous rappelle qu'un passager ne doit pas pouvoir réserver deux fois le même vol. De plus le client se plaint des messages d'erreur qui n'aident personne, voir de plantages dans certains cas. Corrigez ces problèmes.


Requête 2
---------

Le client se plaint de la lenteur des appels à

``http://localhost:5000/person/12/flights``

qui selon lui prennent plus de 2 minutes et plantent assez souvent. Améliorez-en la fiabilité et les performances.


Requête 3
----------

Le client aimerait ajouter un programme de fidélité rétroactif à ses voyageurs avec les règles suivantes :

 - Les 3 premiers vols comptent double
 - Si un voyageur a plusieurs réservations sur un vol, ce vol ne compte qu'une seule fois
 - au-delà de 7 vols les points sont divisés par 2
 - un km parcouru rapporte 0.7 points


Le développeur précédent a dit avoir commencé à travailler dessus. Reprenez son travail et finissez l'implémentation.

Commentaire de Ferdinand :
je n'ai pas trouvé le travail du précédent développeur. Il me semble déjà manquer la donnée de la date du Flight.


Requête bonus
-------------

Le client souhaiterait connaitre la faisabilité et le coût d'un système de tracking de bagages intégré dans l'application. Il s'agit d'accéder à l'historique de la localisation des bagages. Comment le concevriez-vous ?


Conclusion
==========

Nous comprendrons que toutes les requêtes n'aient pas pu être terminées, et nous n'attendons pas à avoir un code parfait. Vos réponses serviront de base à la discussion de l'entretien de feedback, où vous pourrez expliquer ce que vous auriez fait avec plus de temps.

**Merci et bon développement**