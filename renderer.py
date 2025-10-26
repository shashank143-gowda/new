"""Rendering pipeline setup for the Seven Wonders explorer."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_DEPTH_BUFFER_BIT,
    GL_DEPTH_TEST,
    GL_LIGHT0,
    GL_LIGHT1,
    GL_LIGHTING,
    GL_POSITION,
    glClear,
    glClearColor,
    glDisable,
    glEnable,
    glLightfv,
    glLoadIdentity,
    glMatrixMode,
)
from OpenGL.GLUT import glutSwapBuffers

from OpenGL.GLU import gluLookAt

from camera import Camera
from lighting import DirectionalLight, PointLight

GL_MODELVIEW = 5888
GL_PROJECTION = 5889


@dataclass
class Renderable:
    """Describes a renderable monument object."""

    name: str
    render_fn: callable


class Renderer:
    """Responsible for setting up OpenGL state and drawing scenes."""

    def __init__(
        self,
        camera: Camera,
        monuments: Dict[int, Renderable],
        get_active_lights,
        scene_selector,
    ) -> None:
        self.camera = camera
        self.monuments = monuments
        self.get_active_lights = get_active_lights
        self.scene_selector = scene_selector
        self.clear_color = (0.1, 0.1, 0.13, 1.0)

    def initialize(self) -> None:
        """Configure OpenGL state."""
        glEnable(GL_DEPTH_TEST)
        glClearColor(*self.clear_color)

    def render_frame(self) -> None:
        """Render a single frame."""
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        position = self.camera.position
        target = self.camera.target
        gluLookAt(
            position[0],
            position[1],
            position[2],
            target[0],
            target[1],
            target[2],
            0.0,
            1.0,
            0.0,
        )

        lights = self.get_active_lights()
        self._apply_lighting(lights)

        active_id = self.scene_selector()
        active_renderable = self.monuments.get(active_id)
        if active_renderable:
            active_renderable.render_fn()

        glutSwapBuffers()

    def _apply_lighting(self, lights) -> None:
        """Apply directional and point light settings."""
        glEnable(GL_LIGHTING)
        directional: DirectionalLight = lights["directional"]
        glEnable(GL_LIGHT0)
        glLightfv(GL_LIGHT0, GL_POSITION, [
            -directional.direction[0],
            -directional.direction[1],
            -directional.direction[2],
            0.0,
        ])

        # Setup point lights (simple example using GL_LIGHT1)
        point_lights: List[PointLight] = lights.get("point_lights", [])
        if point_lights:
            glEnable(GL_LIGHT1)
            point = point_lights[0]
            glLightfv(GL_LIGHT1, GL_POSITION, [
                point.position[0],
                point.position[1],
                point.position[2],
                1.0,
            ])
        else:
            glDisable(GL_LIGHT1)