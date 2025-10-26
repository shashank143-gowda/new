"""Simplified model of the Great Wall of China."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render a stylized segment of the Great Wall."""
    glColor3f(0.6, 0.5, 0.4)
    glBegin(GL_QUADS)
    # Base wall segment
    for x in range(-5, 6):
        glVertex3f(x, 0.0, -2.0)
        glVertex3f(x + 1, 0.0, -2.0)
        glVertex3f(x + 1, 2.0, -2.0)
        glVertex3f(x, 2.0, -2.0)

        glVertex3f(x, 0.0, 2.0)
        glVertex3f(x + 1, 0.0, 2.0)
        glVertex3f(x + 1, 2.0, 2.0)
        glVertex3f(x, 2.0, 2.0)

        glVertex3f(x, 0.0, -2.0)
        glVertex3f(x, 0.0, 2.0)
        glVertex3f(x, 2.0, 2.0)
        glVertex3f(x, 2.0, -2.0)
    glEnd()