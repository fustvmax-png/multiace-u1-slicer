# MultiACE U1 Snapmaker Test — étape 1 (branche test visible, aucune Release)

Test non officiel, base **Snapmaker Orca officiel stable 2.4.3**
(Full Spectrum d'origine gardé), différent de MultiACE U1 Slicer.
MultiACE intégré en C++ natif, aucun plugin, aucun code Snorca copié,
aucun Companion SSH.

Branche test visible choisie par Fabrice le 2026-12-29 (quota Actions
privé de décembre épuisé) : compilation Windows par workflow manuel,
**artefact seulement, aucune Release, rien publié**.

## Étape 1 dans ce paquet

- Identité séparée : « MultiACE U1 Snapmaker Test », dossier config
  `MultiACEU1SnapmakerTest`, installateur/registre/raccourcis séparés.
  L'installateur ne désinstalle pas Snapmaker Orca d'origine, ne touche
  ni à ses protocoles, ni à son pare-feu, ni à Snapmaker Connect, et
  ne tue aucun processus. Pas de vérification de mise à jour amont.
- Cœur natif voies/état/synchro intégré au build
  (`src/libslic3r/MultiAceLanes.hpp`, `MultiAceState.hpp`,
  `MultiAceSync.hpp`, tests hors ligne dans `tests/`).
- Bouton **« MultiACE Sync »** dans la barre Filaments de Préparer :
  lecture seule `GET /multiace/api/state` (+ livedata Head +
  `print_task_config`), adresses LAN/Tailscale seulement, pas de
  redirection, délais et taille bornés. Écriture réelle de la palette
  Préparer : nombre de filaments, `filament_colour` (badges et objet),
  identité de voie stable `multiace_lane_id`. Lignes manuelles /
  hors ACE préservées une fois l'identité présente ; première synchro
  sans identité = palette remplacée par les voies, avec confirmation
  si elle réduirait le nombre de filaments. Échec = palette intacte
  ou restaurée, projet modifié pendant la lecture = abandon.
- Comptes visés : Normal 4 ; Multi 1/2/3/4 ACE = 4/8/12/16 ;
  Head 1/2/3/4 ACE = 7/10/13/16 chargeurs d'origine inclus ;
  tête sur ACE déconnecté = aucune voie ; voie vide sans couleur
  inventée (couleur déjà affichée gardée, sinon gris neutre).

## Pas dans cette étape 1

Impression directe toutes voies, Nivellement / Dynamic flow /
Timelapse, miniature écran d'origine, profil MultiACE créé/sélectionné
automatiquement : étape 2, après preuve Préparer en vrai.
Le preset filament de chaque voie garde le preset déjà à cette
position (couleur et nombre synchronisés, matière non re-choisie).

## Preuve exigée avant la suite

Chez Fabrice, Multi 2 ACE : installer à côté (rien à désinstaller),
ouvrir, bouton « MultiACE Sync », adresse U1 locale/Tailscale si
demandée, Préparer = **8 vraies couleurs**, badges et objet.
Capture à l'appui. Rien n'est « réglé » avant ce test réel.

Non officiel, non affilié à Snapmaker. AGPL-3.0, crédits dans
`NOTICE-MULTIACE.md`. Aucune donnée personnelle dans ce paquet.
