"""Simplified model of Petra."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render a stylized facade of Petra."""
    glColor3f(0.8, 0.4, 0.3)
    glBegin(GL_QUADS)
    # Main facade block
    glVertex3f(-3.0, 0.0, -1.0)
    glVertex3f(3.0, 0.0, -1.0)
    glVertex3f(3.0, 6.0, -1.0)
    glVertex3f(-3.0, 6.0, -1.0)

    glVertex3f(-3.0, 0.0, 1.0)
    glVertex3f(3.0, 0.0, 1.0)
    glVertex3f(3.0, 6.0, 1.0)
    glVertex3f(-3.0, 6.0, 1.0)

    glVertex3f(-3.0, 0.0, -1.0)
    glVertex3f(-3.0, 0.0, 1.0)
    glVertex3f(-3.0, 6.0, 1.0)
    glVertex3f(-3.0, 6.0, -1.0)

    glVertex3f(3.0, 0.0, -1.0)
    glVertex3f(3.0, 0.0, 1.0)
    glVertex3f(3.0, 6.0, 1.0)
    glVertex3f(3.0, 6.0, -1.0)
    glEnd()