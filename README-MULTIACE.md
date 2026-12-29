# MultiACE U1 Snapmaker Test Etape 3 — lancement direct sans Preflight

Copie du README de la branche test, embarquée dans l'arbre compilé.
Test non officiel, base Snapmaker Orca 2.4.3, aucun plugin.
Bouton « MultiACE Sync » dans Préparer, attribution toutes voies,
options Nivellement / Dynamic flow / Timelapse, puis Imprimer lance
directement sans confirmation Preflight : l'aide embarquée exécute
localement le code Preflight de l'imprimante (lecture seule,
vérifié statiquement), comme le chemin prouvé MultiACE U1 Pro.
Échanges ACE automatiques, miniature écran d'origine, secours
confirmation étape 2 si le direct refuse avant envoi.
Rev1 (2026-12-29) : tous les chemins Imprimer de la U1 (bouton
principal, menu Print, Print all, raccourci) ouvrent la fenêtre
MultiACE avec toutes les voies synchronisées ; avant, le bouton
principal ouvrait la page d'origine Print Preprocessing limitée
aux 4 têtes/palette. Page d'origine gardée pour les autres
imprimantes, l'export et l'envoi sans impression.
Non affilié à Snapmaker. Voir NOTICE-MULTIACE.md.
Rev2 (2026-12-29) : fenêtre d'impression refaite comme la page
d'origine (cartes Modèle / Imprimante / Choisir les bobines /
Options, gros bouton bleu Imprimer), vraies couleurs en pastilles
pour chaque filament et chaque bobine du menu, plus de codes
hexadécimaux. Affichage seulement : attribution, options et
lancement direct inchangés.
Rev3 (2026-12-29) : page entière comme l'originale Print
Preprocessing (Modèle avec miniature à gauche, Imprimante,
cartes filaments horizontales, options à droite, gros bouton
Imprimer). Seuls les filaments réellement utilisés sur la plaque
découpée sont affichés et comptés (volumes du résultat de
tranchage ; 1 couleur = 1 carte), choix parmi toutes les voies.
Miniature réelle de la plaque (en-tête G-code) recolorée
entièrement et en direct quand on change une bobine, ombres et
reflets gardés, fond inchangé. Indices d'origine préservés :
les filaments non utilisés ne décalent rien dans le lancement
direct.
Rev4 (2026-12-29) : la fenêtre d'origine « Sync Filament
Information » est remplacée, pour la Snapmaker U1 seulement, par
notre fenêtre Sync même présentation (Match Mapping / Direct
Override, Source Filament, Printer Filament, Original Model /
Mapped Model, navigation plaques, Sync Now). Cartes Source =
seulement les couleurs présentes/utilisées sur la plaque choisie
(volumes du tranchage, repli toutes couleurs si non découpée) ;
menus Printer = bobines présentes sur l'imprimante, toutes voies
ACE et feeders Head, vraies couleurs. Match Mapping écrit
couleur/matière/identité des lignes montrées seulement, annulation
sans changement, rollback si échec ; Direct Override = palette
devient toutes les bobines présentes, manuels/hors ACE gardés.
Miniature réelle recolorée entièrement en direct. Le bouton
MultiACE Sync ouvre la même fenêtre. Autres imprimantes : fenêtre
d'origine inchangée. Limites : preset filament non renommé par
Match Mapping (couleur/matière/identité écrites), miniature
seulement si la plaque est découpée.

## Rev5 — onglet MultiACE (demande Fabrice 2026-12-29)

- Onglet **MultiACE** en haut, juste à côté de **Projet**, affichant le
  site MultiACE d'origine de l'imprimante tel quel
  (`http://<adresse U1>/multiace/`, même origine que
  `/multiace/api/state`), dans une deuxième vue web du type de
  l'onglet Appareil. Chargement au premier clic seulement, boutons
  **Recharger** et **Changer d'adresse**, message clair si adresse
  non configurée, imprimante injoignable ou autre imprimante que la
  Snapmaker U1 (onglet visible, rien chargé alors).
- Même adresse mémorisée et même garde réseau local/Tailscale que
  MultiACE Sync et l'impression directe. Nous ne touchons aucun
  réglage multiACE : l'utilisateur agit dans la page d'origine.
- Basé sur rev4 (fenêtre Sync incluse, impression directe intacte).
- À prouver en vrai : onglet visible à côté de Projet, page
  d'origine affichée et utilisable, rechargement, adresse changée,
  message si U1 éteinte, autre imprimante sans chargement.

## Rev6 — page d'impression verticale comme l'originale (2026-12-29)

- Page d'impression **verticale en hauteur** comme l'originale Print
  Preprocessing (correction Fabrice : « C'est en hauteur l'original »),
  de haut en bas : Model Information (miniature réelle recolorée
  entièrement au changement de bobine, plaque, temps, matière),
  Select Printer (visuel U1, nom, mode/voies), Configure Filaments
  (cartes des seules couleurs présentes sur l'objet, bande matière/
  grammes, pastille numéro, menu choix parmi toutes les voies
  ACE/feeders, grille 4 par rangée, défilement si beaucoup de cartes),
  Print Preferences (Nivellement / Dynamic flow / Timelapse), gros
  bouton bleu Imprimer en bas, Annuler à côté.
- Disposition seulement : attribution, options, lancement direct,
  fenêtre Sync rev4 et onglet MultiACE rev5 inchangés.
- À prouver en vrai : page verticale lisible sans chevauchement,
  1 couleur = 1 carte, multicolore = cartes des couleurs présentes,
  miniature recolorée, lancement direct petite pièce surveillée.

## Rev7 — Sync sans/avec projet, fenêtres entières, recoloration complète (2026-12-29)

Retours réels Fabrice (photos portable, projet Loup) : sans projet la
fenêtre Sync s'ouvrait sans rien actualiser et mal visible ; avec
projet elle marchait mais coupée ; page impression coupée aussi
(miniature en haut, carte filament 4 à droite, options invisibles) ;
recoloration miniature partielle.

- **Sync comme avant, jamais bloqué** : sans projet préparé (aucun
  objet sur une plaque), synchro directe de toutes les bobines
  présentes dans Préparer selon l'installation (8 en Multi 2 ACE),
  sans fenêtre d'attribution. Avec projet préparé : fenêtre
  d'attribution sur les couleurs présentes, menus toutes bobines,
  Sync Now. Bouton d'origine et bouton MultiACE Sync : même routage.
- **Fenêtres Sync et Impression entières** : taille plafonnée à la
  zone écran utile (barre des tâches exclue) quelle que soit la
  résolution / l'échelle DPI, centrées dans cette zone, rien coupé
  haut/bas/côtés. Onglets/statut et boutons Sync Now/Annuler (Sync),
  Imprimer/Annuler (impression) toujours visibles hors défilement ;
  seul le milieu défile (barre visible). Cartes en 4/3/2 colonnes
  selon la largeur, menus à largeur adaptée, miniature entière,
  visuels compacts sur écran bas, options Nivellement / Dynamic
  flow / Timelapse en une rangée. Textes/cartes/menus plus gros et
  contrastés ; plaque non découpée = message clair au lieu des
  grands carrés noirs Original/Mapped.
- **Actualisation** : état imprimante et couleurs projet relus à
  l'ouverture (bandeau de statut mode/bobines/couleurs), bouton
  **Actualiser** relit les deux sans fermer la fenêtre.
- **Recoloration miniature complète** (impression + Sync Mapped) :
  chaque zone de chaque filament présent prend la couleur choisie —
  plat, ombre profonde, reflet, bords anti-aliasés, blanc/beige/
  gris/noir, couleurs proches (rouge/orange, bleu/turquoise) —
  fond transparent et plateau intacts. Prouvé sur image synthétique
  multi-couleurs (tests), à confirmer sur le Loup réel.
- Inchangés : page impression verticale rev6 (logique), onglet
  MultiACE rev5, lancement direct, attribution, options.
- À prouver en vrai : sans projet = 8 couleurs synchronisées sans
  fenêtre ; avec Loup = fenêtre entière visible, Sync Now visible,
  page impression entière (miniature, 4 cartes, options, Imprimer),
  chaque couleur modifiée change toute sa zone sur la miniature.
