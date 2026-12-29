# MultiACE U1 Snapmaker Test Etape 2 — branche test visible, aucune Release

Test non officiel, base **Snapmaker Orca officiel stable 2.4.3**
(Full Spectrum d'origine gardé), différent de MultiACE U1 Slicer et
du test étape 1. MultiACE intégré en C++ natif, aucun plugin, aucun
code Snorca copié, aucun Companion SSH.

Compilation Windows par workflow manuel sur branche test visible
séparée, **artefact seulement, aucune Release, rien publié**.

## Dans ce build étape 2

- Identité distincte de l'étape 1 : « MultiACE U1 Snapmaker Test
  Etape 2 », config `MultiACEU1SnapmakerTest2`, installateur,
  registre et raccourci bureau séparés. S'installe à côté de
  l'étape 1, de Snapmaker Orca et de MultiACE U1 Slicer, sans rien
  désinstaller ni tuer de processus.
- Étape 1 incluse : bouton **MultiACE Sync** dans Préparer, lecture
  seule multiACE LAN/Tailscale, palette réelle (nombre, couleurs
  badges et objet, identité de voie), lignes manuelles/hors ACE
  préservées une fois l'identité présente.
  Comptes : Normal 4 ; Multi 1/2/3/4 ACE = 4/8/12/16 ;
  Head 1/2/3/4 ACE = 7/10/13/16 feeders inclus ; tête sur ACE
  déconnecté = aucune voie ; voie vide sans couleur inventée.
- **Imprimer la plaque** (Snapmaker U1) ouvre la fenêtre MultiACE :
  attribution de chaque filament du projet parmi **toutes** les voies
  synchronisées (ACE et feeders Head), changement manuel possible,
  choix déjà synchronisé prioritaire, matière d'abord ensuite ;
  options **Nivellement / Dynamic flow / Timelapse** décochées par
  défaut et mémorisées ; nom affiché « Snapmaker U1 », jamais Artisan.
- Options envoyées à multiACE
  (`POST /multiace/api/preflight/prefs`) : refus = rien envoyé.
  Fichier découpé envoyé à l'inbox Preflight multiACE, puis sa page
  s'ouvre pour confirmer et lancer ; les échanges ACE automatiques
  sont alors ceux de multiACE pendant l'impression.
- Miniature : en-tête G-code « Snapmaker Orca » d'origine gardé
  (identité reconnue par la U1), miniatures 48x48/300x300 et M73
  déjà par défaut dans la base 2.4.3 ; extraction miniature `.ufp`
  (`/Metadata/thumbnail.png`) présente dans le cœur testé, pas encore
  branchée à un envoi compressé.
- Export fichier inchangé. Aucun réglage multiACE/firmware/écran
  d'origine touché, hors options de lancement cochées par
  l'utilisateur.

## Pas encore dans ce build — dit plainement

**Le lancement direct sans confirmation Preflight n'y est pas.**
Préparer le fichier avec les échanges ACE automatiques est fait par
le code Python de l'imprimante (celui que le plugin Pro exécute) ;
son portage en C++ natif n'est pas fait. Donc : attribution et
options dans notre fenêtre, envoi à multiACE, confirmation finale
dans son Preflight. L'attribution choisie ici est gardée localement
(plan forcé) mais pas encore transmise à multiACE : revérifier les
bobines dans le Preflight avant de lancer.

## Test demandé (petite pièce multicolore surveillée)

1. Installer à côté, ouvrir « MultiACE U1 Snapmaker Test Etape 2 ».
2. MultiACE Sync : Préparer = 8 vraies couleurs chez Fabrice (Multi
   2 ACE), badges et objet, capture.
3. Petite pièce 2 couleurs ou plus, découper, Imprimer la plaque :
   vérifier l'attribution parmi les 8, changer une couleur à la
   main, cocher une option, envoyer.
4. Confirmer dans le Preflight multiACE ouvert, lancer, surveiller :
   échanges ACE visibles, miniature sur l'écran d'origine, nom
   « Snapmaker U1 », option choisie bien appliquée.
5. Dire ce qui diffère, avec capture touche/fenêtre/écran.

Rien n'est « réglé » avant ce test réel. Non officiel, non affilié
à Snapmaker. AGPL-3.0, crédits dans `NOTICE-MULTIACE.md`.
Aucune donnée personnelle dans ce paquet.
