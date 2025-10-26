"""Simplified model of Christ the Redeemer."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render a stylized statue with outstretched arms."""
    glColor3f(0.9, 0.9, 0.9)
    glBegin(GL_QUADS)
    # Body
    glVertex3f(-0.5, 0.0, -0.5)
    glVertex3f(0.5, 0.0, -0.5)
    glVertex3f(0.5, 4.0, -0.5)
    glVertex3f(-0.5, 4.0, -0.5)

    glVertex3f(-0.5, 0.0, 0.5)
    glVertex3f(0.5, 0.0, 0.5)
    glVertex3f(0.5, 4.0, 0.5)
    glVertex3f(-0.5, 4.0, 0.5)

    # Arms
    glVertex3f(-3.0, 3.0, -0.5)
    glVertex3f(3.0, 3.0, -0.5)
    glVertex3f(3.0, 3.5, -0.5)
    glVertex3f(-3.0, 3.5, -0.5)

    glVertex3f(-3.0, 3.0, 0.5)
    glVertex3f(3.0, 3.0, 0.5)
    glVertex3f(3.0, 3.5, 0.5)
    glVertex3f(-3.0, 3.5, 0.5)
    glEnd()