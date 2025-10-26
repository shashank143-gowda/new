"""Simplified model of the Taj Mahal."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render a stylized domed structure with minarets."""
    glColor3f(0.95, 0.95, 1.0)
    glBegin(GL_QUADS)
    # Main building
    glVertex3f(-3.0, 0.0, -3.0)
    glVertex3f(3.0, 0.0, -3.0)
    glVertex3f(3.0, 3.0, -3.0)
    glVertex3f(-3.0, 3.0, -3.0)

    glVertex3f(-3.0, 0.0, 3.0)
    glVertex3f(3.0, 0.0, 3.0)
    glVertex3f(3.0, 3.0, 3.0)
    glVertex3f(-3.0, 3.0, 3.0)

    # Minarets
    for corner in [(-4.0, -4.0), (4.0, -4.0), (4.0, 4.0), (-4.0, 4.0)]:
        x, z = corner
        glVertex3f(x, 0.0, z)
        glVertex3f(x + 0.5, 0.0, z)
        glVertex3f(x + 0.5, 3.5, z)
        glVertex3f(x, 3.5, z)

        glVertex3f(x, 0.0, z + 0.5)
        glVertex3f(x + 0.5, 0.0, z + 0.5)
        glVertex3f(x + 0.5, 3.5, z + 0.5)
        glVertex3f(x, 3.5, z + 0.5)
    glEnd()