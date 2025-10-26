"""Simplified model of Machu Picchu terraces."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render stylized terraced structures."""
    glColor3f(0.4, 0.6, 0.3)
    glBegin(GL_QUADS)
    for i in range(4):
        height = i * 0.5
        depth = 4.0 - i
        glVertex3f(-4.0, height, -depth)
        glVertex3f(4.0, height, -depth)
        glVertex3f(4.0, height, -depth + 1.0)
        glVertex3f(-4.0, height, -depth + 1.0)
    glEnd()