"""User interface logic for the 3D explorer."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict

from OpenGL.GL import (
    GL_MODELVIEW,
    glColor3f,
    glLoadIdentity,
    glMatrixMode,
    glRasterPos2f,
)
from OpenGL.GLUT import glutBitmapCharacter, glutBitmapLength, GLUT_BITMAP_HELVETICA_18


@dataclass
class MenuItem:
    """Represents a menu item for selecting monuments or toggles."""

    label: str
    action: Callable[[], None]


class HUD:
    """Heads-up display for monument name and FPS counter."""

    def __init__(self) -> None:
        self.title = ""
        self.info = ""
        self.fps = 0.0

    def update(self, title: str, info: str, fps: float) -> None:
        """Update HUD text entries."""
        self.title = title
        self.info = info
        self.fps = fps

    def draw(self) -> None:
        """Render HUD text on screen."""
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        glColor3f(1.0, 1.0, 1.0)
        self._draw_text(15, 25, f"{self.title} - {self.info}")
        self._draw_text(15, 45, f"FPS: {self.fps:.1f}")

    def _draw_text(self, x: float, y: float, text: str) -> None:
        """Draw bitmap text at a 2D position."""
        glRasterPos2f(x, y)
        for char in text:
            glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(char))


class Menu:
    """On-screen menu for monument selection and settings."""

    def __init__(self, items: Dict[int, MenuItem]) -> None:
        self.items = items
        self.active_index = 0

    def navigate(self, delta: int) -> None:
        """Navigate menu items by delta."""
        indices = list(self.items.keys())
        current_pos = indices.index(self.active_index)
        new_pos = (current_pos + delta) % len(indices)
        self.active_index = indices[new_pos]

    def activate(self) -> None:
        """Activate the current menu item."""
        self.items[self.active_index].action()