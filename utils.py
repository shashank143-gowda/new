"""Utility functions for the 3D explorer."""

from __future__ import annotations

import time


class FrameTimer:
    """Utility to compute frame delta time and FPS."""

    def __init__(self) -> None:
        self.previous_time = time.perf_counter()
        self.delta_time = 0.0
        self.fps = 0.0

    def tick(self) -> None:
        """Update the timer with the current time."""
        current_time = time.perf_counter()
        self.delta_time = current_time - self.previous_time
        self.previous_time = current_time
        if self.delta_time > 0:
            self.fps = 1.0 / self.delta_time
        else:
            self.fps = 0.0