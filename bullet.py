"""
Program Name: Galactic Defender - Track 2 (bullet.py)
Author: Ankith Srivathsan
Purpose: Defines the Bullet class, which draws the laser and moves it up the screen.
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

import pygame
from pathlib import Path
from pygame.sprite import Sprite



class Bullet(Sprite):
    """A class to manage bullets fired from the ship"""


    def __init__(self, ai_game) -> None:
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Create a bullet rect at (0, 0) and then set correct position.
        # Load the laser image and get its rect.
        self.image = pygame.image.load(Path(__file__).parent / 'images' / 'laser.png')
        self.rect = self.image.get_rect()
        self.rect.midtop = ai_game.ship.rect.midtop

        # Store the bullet's position as a decimal value.
        self.y = float(self.rect.y)

    def update(self) -> None:
        """Move the bullet up the screen."""
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self) -> None:
        """Draw the bullet to the screen."""
        self.screen.blit(self.image, self.rect)