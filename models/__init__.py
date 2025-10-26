"""Monument model registry for the Seven Wonders explorer."""

from __future__ import annotations

from typing import Dict

from . import chichen_itza, christ_the_redeemer, great_wall, machu_picchu, petra, roman_colosseum, taj_mahal


def get_monument_renderers() -> Dict[int, Dict[str, object]]:
    """Return dictionary mapping monument IDs to render metadata."""
    return {
        0: {
            "name": "Great Wall of China",
            "info": "Ancient series of fortifications spanning northern China.",
            "render": great_wall.render,
        },
        1: {
            "name": "Petra (Jordan)",
            "info": "Rock-cut architecture of the Nabataeans in Jordan.",
            "render": petra.render,
        },
        2: {
            "name": "Christ the Redeemer",
            "info": "Iconic Art Deco statue overlooking Rio de Janeiro.",
            "render": christ_the_redeemer.render,
        },
        3: {
            "name": "Machu Picchu",
            "info": "Incan citadel set high in the Andes Mountains.",
            "render": machu_picchu.render,
        },
        4: {
            "name": "Chichen Itza",
            "info": "Mayan pyramid El Castillo with astronomical alignment.",
            "render": chichen_itza.render,
        },
        5: {
            "name": "Roman Colosseum",
            "info": "Ancient amphitheater in the heart of Rome.",
            "render": roman_colosseum.render,
        },
        6: {
            "name": "Taj Mahal",
            "info": "Mughal mausoleum renowned for its symmetry.",
            "render": taj_mahal.render,
        },
    }