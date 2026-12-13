"""
Program Name: Galactic Defender - Track 2 (planet.py)
Author: Ankith Srivathsan
Purpose: Draws a large ringed planet partly off-screen in the bottom-left corner.
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

import pygame


class Planet:
    """A large planet drawn with layered shapes, sitting in the bottom-left corner."""

    def __init__(self, ai_game) -> None:
        """Set the planet's position and size."""
        self.screen = ai_game.screen
        screen_rect = self.screen.get_rect()
        self.center = (40, screen_rect.height - 40)  # partly off the bottom-left corner
        self.radius = 140

    def draw(self) -> None:
        """Draw the ring, the planet body, and a lit highlight."""
        cx, cy = self.center
        r = self.radius

        # Ring first, so the planet body covers the middle of it.
        ring_rect = pygame.Rect(0, 0, int(r * 2.6), int(r * 0.7))
        ring_rect.center = (cx, cy)
        pygame.draw.ellipse(self.screen, (120, 90, 160), ring_rect, 8)

        # Planet body.
        pygame.draw.circle(self.screen, (45, 70, 130), (cx, cy), r)

        # Lit highlight toward the upper right, so the planet looks round.
        pygame.draw.circle(self.screen, (80, 120, 190), (cx + 25, cy - 25), r - 45)