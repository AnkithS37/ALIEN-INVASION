"""
Program Name: Galactic Defender - Track 2 (alien.py)
Author: Ankith Srivathsan
Purpose: Defines the Alien class: a custom spinning UFO sprite that moves across the screen.
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

from pathlib import Path
import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game) -> None:
        """Initialize the alien and set its starting postion"""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Load the alien image and set its rect attribute.
        self.image = pygame.image.load(Path(__file__).parent / 'images' / 'alien.png')
        self.image = pygame.transform.scale(self.image, (60, 60))
        # Build two animation frames: normal and rotated 45 degrees.
        self.frame_1 = self.image
        rotated = pygame.transform.rotate(self.frame_1, 45)
        self.frame_2 = pygame.Surface((60, 60), pygame.SRCALPHA)
        self.frame_2.blit(rotated, rotated.get_rect(center=(30, 30)))
        self.frame_counter = 0
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)

    def check_edges(self) -> bool:
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self) -> None:
        """Move the alien right or left."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
        # Swap between the two frames every 20 game ticks.
        self.frame_counter += 1
        if (self.frame_counter // 20) % 2 == 0:
            self.image = self.frame_1
        else:
            self.image = self.frame_2