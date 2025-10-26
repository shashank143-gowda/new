"""Camera module implementing orbit, pan, and zoom controls."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Tuple

import numpy as np

Vector3 = Tuple[float, float, float]


def clamp(value: float, min_value: float, max_value: float) -> float:
    """Clamp a value between a minimum and maximum."""
    return max(min_value, min(value, max_value))


@dataclass
class Camera:
    """Orbital camera supporting rotation, panning, and zooming."""

    target: np.ndarray = field(default_factory=lambda: np.zeros(3, dtype=np.float32))
    distance: float = 25.0
    min_distance: float = 5.0
    max_distance: float = 100.0
    azimuth: float = math.radians(45.0)
    elevation: float = math.radians(30.0)
    min_elevation: float = math.radians(-85.0)
    max_elevation: float = math.radians(85.0)
    pan_speed: float = 0.02
    orbit_speed: float = 0.005
    zoom_speed: float = 1.0

    _position: np.ndarray = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._update_position()

    @property
    def position(self) -> np.ndarray:
        """Get the camera position in world coordinates."""
        return self._position

    def orbit(self, delta_x: float, delta_y: float) -> None:
        """Update azimuth and elevation based on input deltas."""
        self.azimuth += delta_x * self.orbit_speed
        self.elevation += delta_y * self.orbit_speed
        self.elevation = clamp(self.elevation, self.min_elevation, self.max_elevation)
        self._update_position()

    def pan(self, delta_x: float, delta_y: float) -> None:
        """Translate the target point to simulate panning."""
        right = np.array([math.cos(self.azimuth), 0.0, -math.sin(self.azimuth)], dtype=np.float32)
        up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
        translation = (-delta_x * self.pan_speed * right) + (delta_y * self.pan_speed * up)
        self.target = self.target + translation
        self._update_position()

    def zoom(self, delta: float) -> None:
        """Adjust the camera distance for zooming."""
        self.distance -= delta * self.zoom_speed
        self.distance = clamp(self.distance, self.min_distance, self.max_distance)
        self._update_position()

    def get_view_matrix(self) -> np.ndarray:
        """Compute the view matrix using the current position and target."""
        forward = self.target - self.position
        forward = forward / np.linalg.norm(forward)
        up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
        right = np.cross(forward, up)
        right = right / np.linalg.norm(right)
        up = np.cross(right, forward)
        rotation = np.array([
            [right[0], right[1], right[2], 0.0],
            [up[0], up[1], up[2], 0.0],
            [-forward[0], -forward[1], -forward[2], 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ], dtype=np.float32)
        translation = np.array([
            [1.0, 0.0, 0.0, -self.position[0]],
            [0.0, 1.0, 0.0, -self.position[1]],
            [0.0, 0.0, 1.0, -self.position[2]],
            [0.0, 0.0, 0.0, 1.0],
        ], dtype=np.float32)
        return rotation @ translation

    def _update_position(self) -> None:
        """Recalculate camera position from spherical coordinates."""
        x = self.target[0] + self.distance * math.cos(self.elevation) * math.cos(self.azimuth)
        y = self.target[1] + self.distance * math.sin(self.elevation)
        z = self.target[2] + self.distance * math.cos(self.elevation) * math.sin(self.azimuth)
        self._position = np.array([x, y, z], dtype=np.float32)