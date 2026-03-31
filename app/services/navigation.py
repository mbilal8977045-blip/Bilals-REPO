from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(slots=True)
class ObstacleDetector:
    """Lightweight baseline obstacle detector using image saliency heuristics.

    This is a placeholder for YOLO-based detection in production.
    """

    def detect(self, image: np.ndarray) -> list[dict[str, str]]:
        h, w, _ = image.shape
        gray = image.mean(axis=2)
        lower_half = gray[h // 2 :, :]

        left_density = float((lower_half[:, : w // 3] < 80).mean())
        center_density = float((lower_half[:, w // 3 : 2 * w // 3] < 80).mean())
        right_density = float((lower_half[:, 2 * w // 3 :] < 80).mean())

        warnings: list[dict[str, str]] = []
        for direction, density in [
            ("left", left_density),
            ("center", center_density),
            ("right", right_density),
        ]:
            if density > 0.30:
                severity = "high" if density > 0.45 else "medium"
                message = self._message(direction, severity)
                warnings.append(
                    {
                        "label": "possible_obstacle",
                        "direction": direction,
                        "severity": severity,
                        "message": message,
                    }
                )

        return warnings

    @staticmethod
    def _message(direction: str, severity: str) -> str:
        if direction == "center" and severity == "high":
            return "Stop. Obstacle directly ahead."
        if direction == "left":
            return "Obstacle on left. Move slightly right."
        if direction == "right":
            return "Obstacle on right. Move slightly left."
        return "Obstacle ahead. Proceed carefully."
