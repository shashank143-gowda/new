"""Lighting module defining day/night presets and setup functions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

import numpy as np

Color = Tuple[float, float, float]


@dataclass
class DirectionalLight:
    """Represents a directional light source."""

    direction: np.ndarray
    color: Color
    intensity: float


@dataclass
class PointLight:
    """Represents a point light source."""

    position: np.ndarray
    color: Color
    intensity: float
    radius: float


DAY_PRESET: Dict[str, object] = {
    "directional": DirectionalLight(
        direction=np.array([-0.5, -1.0, -0.3], dtype=np.float32),
        color=(1.0, 0.98, 0.92),
        intensity=1.2,
    ),
    "ambient_color": (0.35, 0.35, 0.38),
    "ambient_intensity": 0.3,
    "point_lights": [
        PointLight(
            position=np.array([10.0, 15.0, 5.0], dtype=np.float32),
            color=(1.0, 0.95, 0.85),
            intensity=0.6,
            radius=35.0,
        )
    ],
}

NIGHT_PRESET: Dict[str, object] = {
    "directional": DirectionalLight(
        direction=np.array([-0.2, -1.0, -0.1], dtype=np.float32),
        color=(0.4, 0.5, 1.0),
        intensity=0.4,
    ),
    "ambient_color": (0.1, 0.1, 0.25),
    "ambient_intensity": 0.6,
    "point_lights": [
        PointLight(
            position=np.array([-8.0, 10.0, -5.0], dtype=np.float32),
            color=(0.8, 0.9, 1.0),
            intensity=0.9,
            radius=25.0,
        )
    ],
}


def blend_presets(day_ratio: float) -> Dict[str, object]:
    """Blend between day and night presets based on ratio."""
    day_ratio = max(0.0, min(1.0, day_ratio))
    night_ratio = 1.0 - day_ratio

    def lerp(a: float, b: float) -> float:
        return a * day_ratio + b * night_ratio

    def lerp_vec(a: np.ndarray, b: np.ndarray) -> np.ndarray:
        return np.array([lerp(a[i], b[i]) for i in range(3)], dtype=np.float32)

    directional = DirectionalLight(
        direction=lerp_vec(DAY_PRESET["directional"].direction, NIGHT_PRESET["directional"].direction),
        color=(
            lerp(DAY_PRESET["directional"].color[0], NIGHT_PRESET["directional"].color[0]),
            lerp(DAY_PRESET["directional"].color[1], NIGHT_PRESET["directional"].color[1]),
            lerp(DAY_PRESET["directional"].color[2], NIGHT_PRESET["directional"].color[2]),
        ),
        intensity=lerp(DAY_PRESET["directional"].intensity, NIGHT_PRESET["directional"].intensity),
    )

    ambient_color = (
        lerp(DAY_PRESET["ambient_color"][0], NIGHT_PRESET["ambient_color"][0]),
        lerp(DAY_PRESET["ambient_color"][1], NIGHT_PRESET["ambient_color"][1]),
        lerp(DAY_PRESET["ambient_color"][2], NIGHT_PRESET["ambient_color"][2]),
    )
    ambient_intensity = lerp(DAY_PRESET["ambient_intensity"], NIGHT_PRESET["ambient_intensity"])

    point_lights = []
    for day_light, night_light in zip(DAY_PRESET["point_lights"], NIGHT_PRESET["point_lights"]):
        point_lights.append(
            PointLight(
                position=lerp_vec(day_light.position, night_light.position),
                color=(
                    lerp(day_light.color[0], night_light.color[0]),
                    lerp(day_light.color[1], night_light.color[1]),
                    lerp(day_light.color[2], night_light.color[2]),
                ),
                intensity=lerp(day_light.intensity, night_light.intensity),
                radius=lerp(day_light.radius, night_light.radius),
            )
        )

    return {
        "directional": directional,
        "ambient_color": ambient_color,
        "ambient_intensity": ambient_intensity,
        "point_lights": point_lights,
    }