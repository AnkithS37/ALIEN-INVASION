"""
Program Name: Galactic Defender - Track 2 (button.py)
Author: Ankith Srivathsan
Purpose: Draws the themed LAUNCH button shown on the start and game over screens.
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

import pygame.font


class Button:
    """A clickable, space-themed button for the game."""

    def __init__(self, ai_game, msg: str) -> None:
        """Initialize button attributes."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Button size and theme colors.
        self.width, self.height = 240, 60
        self.button_color = (25, 25, 112)
        self.border_color = (0, 229, 255)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont('arial', 36, bold=True)

        # Build the button's rect and center it on the screen.
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg: str) -> None:
        """Turn msg into a rendered image and center it on the button."""
        self.msg_image = self.font.render(msg, True, self.text_color, self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self) -> None:
        """Draw the button, its glowing border, then the text on top."""
        self.screen.fill(self.button_color, self.rect)
        pygame.draw.rect(self.screen, self.border_color, self.rect, 3)
        self.screen.blit(self.msg_image, self.msg_image_rect)