"""Animation utilities for monument rotation and transitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


def ease_in_out_cubic(t: float) -> float:
    """Smooth easing function for transitions."""
    if t < 0.5:
        return 4.0 * t * t * t
    f = (2.0 * t) - 2.0
    return 0.5 * f * f * f + 1.0


@dataclass
class RotationState:
    """Tracks rotation for a monument."""

    yaw: float = 0.0
    pitch: float = 0.0
    roll: float = 0.0
    auto_rotate: bool = True
    speed: float = 0.45

    def update(self, delta_time: float) -> None:
        """Update the yaw angle when auto-rotation is enabled."""
        if self.auto_rotate:
            self.yaw += self.speed * delta_time


class TransitionController:
    """Manages transitions between monuments."""

    def __init__(self, duration: float = 2.0) -> None:
        self.duration = duration
        self.timer = 0.0
        self.active = False
        self.source_index = 0
        self.target_index = 0

    def start(self, source_index: int, target_index: int) -> None:
        self.source_index = source_index
        self.target_index = target_index
        self.timer = 0.0
        self.active = True

    def update(self, delta_time: float) -> float:
        """Update the transition timer and return blend factor."""
        if not self.active:
            return 1.0
        self.timer += delta_time
        t = min(self.timer / self.duration, 1.0)
        if t >= 1.0:
            self.active = False
        return ease_in_out_cubic(t)


class AnimationManager:
    """Handles rotation states and transitions for all monuments."""

    def __init__(self, monument_ids: Dict[int, str]) -> None:
        self._rotations: Dict[int, RotationState] = {
            monument_id: RotationState() for monument_id in monument_ids
        }
        self.transition = TransitionController()
        self.current_monument = 0

    def update(self, delta_time: float) -> None:
        """Update rotation state for the current monument."""
        self._rotations[self.current_monument].update(delta_time)

    def toggle_auto_rotation(self, monument_id: int) -> None:
        """Toggle auto-rotation for a specific monument."""
        self._rotations[monument_id].auto_rotate = not self._rotations[monument_id].auto_rotate

    def get_rotation(self, monument_id: int) -> RotationState:
        """Return the rotation state for a monument."""
        return self._rotations[monument_id]

    def switch_monument(self, monument_id: int) -> None:
        """Begin transition to a new monument."""
        if monument_id == self.current_monument:
            return
        self.transition.start(self.current_monument, monument_id)
        self.current_monument = monument_id