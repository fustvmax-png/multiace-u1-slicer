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
