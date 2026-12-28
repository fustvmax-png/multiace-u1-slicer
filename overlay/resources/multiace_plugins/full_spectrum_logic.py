"""Logique Full Spectrum (prototype local, hors slicer).

But : prouver les calculs Ratio / Cycle / Match / Gradient / Subdivide
avant l'intégration native C++ dans la version parallèle, sans toucher
à la version Multi qui fonctionne chez Fabrice.

Aucune dépendance externe. Les couleurs sont des tuples RGB 0-255.
Le mélange affiché est une approximation (moyenne pondérée en lumière
linéaire) : le résultat imprimé dépend du filament, de la géométrie
et des réglages, comme le dit le guide Snapmaker.
"""
from __future__ import annotations

import itertools
import math
from dataclasses import dataclass


# ---------------------------------------------------------------- couleurs
def _srgb_to_linear(c: float) -> float:
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _linear_to_srgb(c: float) -> int:
    c = max(0.0, min(1.0, c))
    v = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return round(v * 255)


def mix_colors(colors, ratios):
    """Couleur approximative d'un mélange Ratio (2 à 3 filaments)."""
    if not 2 <= len(colors) <= 3:
        raise ValueError("Ratio : 2 à 3 filaments")
    if len(colors) != len(ratios):
        raise ValueError("ratios et couleurs de longueurs différentes")
    total = float(sum(ratios))
    if total <= 0 or any(r < 0 for r in ratios):
        raise ValueError("ratios invalides")
    weights = [r / total for r in ratios]
    out = []
    for channel in range(3):
        lin = sum(w * _srgb_to_linear(c[channel]) for w, c in zip(weights, colors))
        out.append(_linear_to_srgb(lin))
    return tuple(out)


def _rgb_to_lab(rgb):
    r, g, b = (_srgb_to_linear(c) for c in rgb)
    x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047
    y = (r * 0.2126 + g * 0.7152 + b * 0.0722) / 1.00000
    z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883

    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116

    fx, fy, fz = f(x), f(y), f(z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def color_distance(a, b) -> float:
    """Distance perceptuelle CIE76 entre deux couleurs RGB."""
    la, lb = _rgb_to_lab(a), _rgb_to_lab(b)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(la, lb)))


# ------------------------------------------------------------------- Match
@dataclass(frozen=True)
class MatchResult:
    indexes: tuple      # indices des filaments choisis (2 ou 3)
    ratios: tuple       # pourcentages entiers, somme 100
    preview: tuple      # couleur approximative obtenue
    distance: float     # écart perceptuel avec la cible


def match_color(target, palette, step=5, min_ratio=15):
    """Match : meilleur mélange de 2 à 3 filaments pour une couleur cible.

    Recherche exhaustive par pas de `step` %, chaque filament gardé au
    moins à `min_ratio` % (défaut Snapmaker : 15 %). Les filaments hors
    mélange ne sont jamais inventés : seuls ceux de `palette` (donc ceux
    synchronisés ACE + chargeurs) peuvent être choisis.
    """
    if len(palette) < 2:
        raise ValueError("Match : au moins 2 filaments disponibles")
    best = None
    sizes = (2, 3) if len(palette) >= 3 else (2,)
    for size in sizes:
        for indexes in itertools.combinations(range(len(palette)), size):
            colors = [palette[i] for i in indexes]
            # compositions de 100 en `size` parts, pas `step`, min `min_ratio`
            units = 100 // step
            min_units = math.ceil(min_ratio / step)
            for parts in itertools.combinations(range(1, units), size - 1):
                bounds = (0,) + parts + (units,)
                ratios_units = [bounds[i + 1] - bounds[i] for i in range(size)]
                if any(u < min_units for u in ratios_units):
                    continue
                ratios = tuple(u * step for u in ratios_units)
                if sum(ratios) != 100:
                    continue
                preview = mix_colors(colors, ratios)
                dist = color_distance(target, preview)
                if best is None or dist < best.distance:
                    best = MatchResult(indexes, ratios, preview, dist)
    return best


# ------------------------------------------------------------------- Cycle
def parse_cycle_pattern(pattern: str):
    """Motif Cycle -> numéros de filament (1-based), comme le natif C++."""
    trimmed = "".join(pattern.split()) if pattern else ""
    if not trimmed:
        raise ValueError("Cycle : motif vide, ex. 1224")
    if "," in trimmed or "/" in trimmed:
        seq = []
        for tok in trimmed.replace("/", ",").split(","):
            if not tok.isdigit() or int(tok) == 0:
                raise ValueError("Cycle : numéros séparés par / , ex. 1/12/12/4")
            seq.append(int(tok))
        return seq
    if any(not ch.isdigit() or ch == "0" for ch in trimmed):
        raise ValueError("Cycle : chiffres 1-9 seulement, ex. 1224")
    return [int(ch) for ch in trimmed]


def cycle_sequence(pattern: str, layers: int):
    """Cycle : séquence de filaments couche par couche.

    `pattern` = numéros de filament, ex. "1224", ou "1/12/12/4"
    (séparateur / ou ,) pour les installations de plus de 9 filaments.
    Retourne la liste des numéros pour `layers` couches.
    """
    seq = parse_cycle_pattern(pattern)
    if layers < 0:
        raise ValueError("layers négatif")
    return [seq[i % len(seq)] for i in range(layers)]


def cycle_ratios(pattern: str):
    """Proportions réelles d'un motif Cycle, en % par filament."""
    seq = parse_cycle_pattern(pattern)
    counts = {}
    for v in seq:
        counts[v] = counts.get(v, 0) + 1
    return {k: round(100 * v / len(seq), 1) for k, v in sorted(counts.items())}


# ---------------------------------------------------------------- Gradient
def gradient_colors(start, end, steps):
    """Gradient : `steps` couleurs entre deux couleurs (bornes incluses)."""
    if steps < 2:
        raise ValueError("Gradient : au moins 2 étapes")
    return [
        mix_colors([start, end], [100 * (1 - i / (steps - 1)), 100 * i / (steps - 1)])
        if 0 < i < steps - 1 else (tuple(start) if i == 0 else tuple(end))
        for i in range(steps)
    ]


def gradient_ratios(steps):
    """Ratios (filament A, filament B) de chaque étape du dégradé."""
    if steps < 2:
        raise ValueError("Gradient : au moins 2 étapes")
    return [(round(100 * (1 - i / (steps - 1))), round(100 * i / (steps - 1)))
            for i in range(steps)]


# --------------------------------------------------------------- Subdivide
def subdivide_plan(layer_height: float, mix_ratio_parts: int, min_sub_height=0.04):
    """Subdivide Mix Layer : hauteur des sous-couches d'une zone mélangée.

    Une couche normale est divisée en `mix_ratio_parts` sous-couches
    (ex. ratio 50/50 = 2, 33/33/33 = 3), sans descendre sous
    `min_sub_height`. Retourne (nombre de sous-couches, hauteur chacune).
    """
    if layer_height <= 0 or mix_ratio_parts < 1:
        raise ValueError("hauteur ou parts invalides")
    parts = mix_ratio_parts
    while parts > 1 and layer_height / parts < min_sub_height:
        parts -= 1
    return parts, round(layer_height / parts, 4)


# ------------------------------------------------- installations ACE / Head
def expected_filaments(mode: str, ace_count: int) -> int:
    """Nombre de filaments synchronisés selon l'installation.

    Sans ACE : 4 chargeurs. Head : 4 par ACE + chargeurs des têtes
    sans ACE (1 ACE = 7, 2 = 10, 3 = 13, 4 = 16). Multi : 4 par ACE
    (2 ACE = 8 chez Fabrice, 4 ACE = 16).
    """
    if not 0 <= ace_count <= 4:
        raise ValueError("0 à 4 ACE")
    if ace_count == 0:
        return 4
    if mode == "multi":
        return 4 * ace_count
    if mode == "head":
        return 4 * ace_count + (4 - ace_count)
    raise ValueError("mode multi ou head")
