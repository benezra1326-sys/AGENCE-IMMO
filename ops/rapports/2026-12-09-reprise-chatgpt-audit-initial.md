# Reprise AVISHAY MARBELLA — audit initial du 9 décembre 2026

**Statut : audit partiel documenté, aucune publication ni dépense déclenchée.**  
Source : branche par défaut `claude/project-thread-gsstlq` du dépôt AGENCE-IMMO et lecture du titre de l'artefact Claude. Les données interactives d'ArtifactData dans Victor ne sont pas accessibles via lecture seule du navigateur. Les états ci-dessous ne sont pas des validations de services en direct.

## Acquis conservés
- Instructions `CLAUDE.md` et sous-agents dans `.claude/agents`.
- Back-office Python (`backoffice/app`), stockage SQLite local et exemples de déploiement.
- Registre de connexions et d'agents (`backoffice/registre`), daté du 12/11.
- Référentiel biens `data/biens`, dossiers de contenu et scripts de montage.
- Prospection LinkedIn semaines 1 et 2 (semaine 2 marquée en pause).
- Plan de huit automatisations n8n (`ops/n8n/plan-automatisations.md`) : **plan**, pas workflows actifs vérifiés.
- Inventaire de sauvegarde du 22/11 : archive médias / backoffice-base / 994 contacts annoncée **hors dépôt**.

## Distinction critique
1. Le dépôt et ses fichiers sont accessibles ; droits GitHub lecture/écriture confirmés.
2. Les statuts « opérationnel » du registre de connexions décrivent des tests faits dans **l'environnement Claude en novembre**, pas une connexion validée depuis ChatGPT aujourd'hui.
3. `backoffice/README.md` décrit un service en mode **test** ; ni serveur public, ni exécution 24h/24, ni délivrabilité Telegram/email, ni Meta Ads ne sont vérifiés en production.
4. Les tâches JSON anciennes peuvent indiquer « terminée » pour la fabrication et « à valider » pour la publication. La source faisant foi pour les validations ultérieures est **Victor / backoffice-base**, non encore accessible.
5. Les médias lourds (.mp4, voix, musiques, archives) sont hors dépôt ; aucun fichier ne doit être refabriqué tant qu'il n'est pas établi qu'il manque.
6. Registre Meta Ads (12/11) : **manquant**. Ne pas annoncer de campagne publicitaire active ni de résultats chiffrés sans preuve de Meta Ads Manager.
7. Le calendrier du 10/11 est dépassé : ne pas programmer automatiquement ses dates.

## Actions prioritaires sans dépense
- Récupérer `backoffice-base/` et `inventaire-fichiers.txt` de la sauvegarde du 22/11 ou accéder à Victor dans un navigateur contrôlable ; rapprocher chaque décision du fichier de tâche.
- Pour chaque contenu : identifier version finale, fichier réel, droits médias, texte, son, voix, prix/date, retour utilisateur, statut, canal, lien du post/du brouillon.
- Vérifier les comptes Instagram @avishay.marbella et Meta Ads depuis une session autorisée ; consigner les vraies métriques.
- Réconcilier la liste des leads déjà consentants et en cours (ne jamais importer les 994 contacts en campagnes sortantes : consentement email non acquis selon inventaire).
- Sélectionner une offre immobilière réellement disponible et autorisée, avec contact entrant simple ; soumettre le kit de lancement à validation.
- Prévoir suivi : dépenses confirmées, demandes, contacts qualifiés, rendez-vous, visites, offres, ventes, commissions **encaissées** (séparées des montants potentiels).

## Points techniques à tester avant déploiement
- `backoffice/app/serveur.py` : Basic Auth du tableau de bord, routes de réception des leads et fichiers ; vérifier authentification, protections de données, limites d'import, erreurs HTTP et sécurité avant exposition publique.
- `backoffice/app/service.py` : seules les tâches `recap` et `recap_apps` possèdent ici des exécuteurs serveur ; la coordination des contenus n'est pas un moteur agent autonome opérationnel.
- `backoffice/app/commissions.py` : simulation de commission, pas lecture de contrats ni preuve d'encaissement.
- `ops/n8n/plan-automatisations.md` : instructions sans preuve d'instance n8n, de workflow actif ou de webhook.

## Règles d'exécution
- Ne rien effacer, ne pas toucher à la branche de Claude sans revue.
- Aucune publication, message externe, approbation, automatisation d'envoi ou dépense sans autorisation explicite.
- Respecter les décisions historiques de Victor ; si ambiguës, ne pas remplacer une validation par un statut ancien.
- Ne pas mettre les données clients, clés API ni archives personnelles dans ce dépôt public.
