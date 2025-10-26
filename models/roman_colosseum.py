"""Simplified model of the Roman Colosseum."""

from __future__ import annotations

from OpenGL.GL import (
    glBegin,
    glColor3f,
    glEnd,
    glVertex3f,
    GL_QUADS,
)


def render() -> None:
    """Render a simplified elliptical structure."""
    glColor3f(0.75, 0.7, 0.6)
    glBegin(GL_QUADS)
    for i in range(16):
        angle = (i / 16.0) * 3.14159 * 2.0
        next_angle = ((i + 1) / 16.0) * 3.14159 * 2.0
        x1 = 6.0 * float(__import__("math").cos(angle))
        z1 = 4.0 * float(__import__("math").sin(angle))
        x2 = 6.0 * float(__import__("math").cos(next_angle))
        z2 = 4.0 * float(__import__("math").sin(next_angle))
        glVertex3f(x1, 0.0, z1)
        glVertex3f(x2, 0.0, z2)
        glVertex3f(x2, 2.0, z2)
        glVertex3f(x1, 2.0, z1)
    glEnd()