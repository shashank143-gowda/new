"""Simplified model of Chichen Itza pyramid."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render a step pyramid."""
    glColor3f(0.7, 0.7, 0.6)
    glBegin(GL_QUADS)
    for level in range(5):
        size = 5.0 - level
        height = level * 0.6
        glVertex3f(-size, height, -size)
        glVertex3f(size, height, -size)
        glVertex3f(size, height, size)
        glVertex3f(-size, height, size)
    glEnd()