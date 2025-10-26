"""Main entry point for the Seven Wonders 3D explorer."""

from __future__ import annotations

import sys
from dataclasses import dataclass
from typing import Dict

import numpy as np
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_DEPTH_BUFFER_BIT,
    glClear,
    glMatrixMode,
    glViewport,
)
from OpenGL.GLUT import (
    GLUT_DOUBLE,
    GLUT_RGB,
    GLUT_DEPTH,
    glutCreateWindow,
    glutDisplayFunc,
    glutIdleFunc,
    glutInit,
    glutInitDisplayMode,
    glutInitWindowPosition,
    glutInitWindowSize,
    glutKeyboardFunc,
    glutMainLoop,
    glutMouseFunc,
    glutMotionFunc,
    glutSwapBuffers,
)
from OpenGL.GLU import gluPerspective

from animation import AnimationManager
from camera import Camera
from lighting import DAY_PRESET, NIGHT_PRESET, blend_presets
from models import get_monument_renderers
from renderer import Renderable, Renderer
from ui import HUD, Menu, MenuItem
from utils import FrameTimer

WINDOW_SIZE = (1280, 720)
FIELD_OF_VIEW = 60.0
NEAR_PLANE = 0.1
FAR_PLANE = 500.0


@dataclass
class AppState:
    """Holds global application state for callbacks."""

    camera: Camera
    renderer: Renderer
    animation: AnimationManager
    hud: HUD
    frame_timer: FrameTimer
    monuments: Dict[int, Dict[str, object]]
    menu: Menu
    lighting_ratio: float = 1.0


state: AppState | None = None
last_mouse_position = np.array([0.0, 0.0], dtype=np.float32)
mouse_buttons = {"left": False, "middle": False, "right": False}


def initialize_window() -> None:
    """Initialize GLUT window and callbacks."""
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(*WINDOW_SIZE)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Seven Wonders Explorer")
    glutDisplayFunc(on_display)
    glutIdleFunc(on_idle)
    glutMouseFunc(on_mouse)
    glutMotionFunc(on_mouse_motion)
    glutKeyboardFunc(on_keyboard)


def initialize_projection(width: int, height: int) -> None:
    """Setup perspective projection."""
    aspect_ratio = width / float(height)
    glViewport(0, 0, width, height)
    glMatrixMode(5889)  # GL_PROJECTION
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    gluPerspective(FIELD_OF_VIEW, aspect_ratio, NEAR_PLANE, FAR_PLANE)


def initialize_app() -> AppState:
    """Create the core application state."""
    monuments = get_monument_renderers()
    menu_items = {
        index: MenuItem(
            label=monuments[index]["name"],
            action=lambda idx=index: state.animation.switch_monument(idx),
        )
        for index in monuments
    }
    menu = Menu(menu_items)

    camera = Camera()
    animation = AnimationManager(monuments)

    def get_lights():
        return blend_presets(state.lighting_ratio)

    renderer = Renderer(
        camera=camera,
        monuments={idx: Renderable(data["name"], data["render"]) for idx, data in monuments.items()},
        get_active_lights=get_lights,
        scene_selector=lambda: state.animation.current_monument,
    )
    renderer.initialize()

    hud = HUD()
    frame_timer = FrameTimer()

    return AppState(
        camera=camera,
        renderer=renderer,
        animation=animation,
        hud=hud,
        frame_timer=frame_timer,
        monuments=monuments,
        menu=menu,
        lighting_ratio=1.0,
    )


def on_display() -> None:
    """GLUT display callback."""
    state.renderer.render_frame()
    state.hud.draw()
    glutSwapBuffers()


def on_idle() -> None:
    """GLUT idle callback to update animation."""
    state.frame_timer.tick()
    dt = state.frame_timer.delta_time
    state.animation.update(dt)
    state.hud.update(
        title=state.monuments[state.animation.current_monument]["name"],
        info=state.monuments[state.animation.current_monument]["info"],
        fps=state.frame_timer.fps,
    )
    glutSwapBuffers()


def on_mouse(button: int, state_value: int, x: int, y: int) -> None:
    """Handle mouse button events."""
    global last_mouse_position
    last_mouse_position = np.array([x, y], dtype=np.float32)
    if button == 0:  # Left
        mouse_buttons["left"] = state_value == 0
    elif button == 1:  # Middle
        mouse_buttons["middle"] = state_value == 0
    elif button == 2:  # Right
        mouse_buttons["right"] = state_value == 0


def on_mouse_motion(x: int, y: int) -> None:
    """Handle mouse motion events."""
    global last_mouse_position
    current_pos = np.array([x, y], dtype=np.float32)
    delta = current_pos - last_mouse_position
    last_mouse_position = current_pos

    if mouse_buttons["left"]:
        state.camera.orbit(delta_x=delta[0], delta_y=delta[1])
    if mouse_buttons["right"]:
        state.camera.pan(delta_x=delta[0], delta_y=delta[1])


def on_keyboard(key: bytes, x: int, y: int) -> None:
    """Handle keyboard events for menu navigation and lighting."""
    char = key.decode("utf-8")
    if char == " ":
        current = state.animation.current_monument
        state.animation.toggle_auto_rotation(current)
    elif char == "a":
        state.menu.navigate(-1)
    elif char == "d":
        state.menu.navigate(1)
    elif char == "\r":
        state.menu.activate()
    elif char == "1":
        state.lighting_ratio = 1.0
    elif char == "2":
        state.lighting_ratio = 0.0
    elif char == "w":
        state.camera.pan(0.0, -10.0)
    elif char == "s":
        state.camera.pan(0.0, 10.0)
    elif char == "q":
        state.camera.zoom(-1.0)
    elif char == "e":
        state.camera.zoom(1.0)


if __name__ == "__main__":
    initialize_window()
    initialize_projection(*WINDOW_SIZE)
    state = initialize_app()
    glutMainLoop()