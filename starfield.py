"""
Program Name: Galactic Defender - Track 2 (starfield.py)
Author: Ankith Srivathsan
Purpose: Draws a scrolling, multi-layer starfield for the background.
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

import random

import pygame


class Starfield:
    """Manage a scrolling background of stars in three depth layers."""


    def __init__(self, ai_game) -> None:
        """Create the stars and place them randomly on the screen."""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.stars = []

        # Each layer: (number of stars, speed in pixels per frame, radius, brightness)
        layers = [
            (60, 0.5, 1, 90),    # far away: slow, small, dim
            (40, 1.2, 2, 160),   # middle layer
            (20, 2.5, 3, 255),   # close: fast, big, bright
        ]
        for count, speed, size, brightness in layers:
            for _ in range(count):
                self.stars.append({
                    'x': random.randint(0, self.screen_rect.width),
                    'y': random.randint(0, self.screen_rect.height),
                    'speed': speed,
                    'size': size,
                    'color': (brightness, brightness, brightness),
                })

    def update(self) -> None:
        """Move stars downward. Stars that leave the bottom reappear at the top."""
        for star in self.stars:
            star['y'] += star['speed']
            if star['y'] > self.screen_rect.height:
                star['y'] = 0
                star['x'] = random.randint(0, self.screen_rect.width)

    def draw(self) -> None:
        """Draw every star on the screen."""
        for star in self.stars:
            pygame.draw.circle(
                self.screen,
                star['color'],
                (int(star['x']), int(star['y'])),
                star['size'],
            )
