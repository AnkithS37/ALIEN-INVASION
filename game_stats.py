"""
Program Name: Galactic Defender - Track 2 (game_stats.py)
Author: Ankith Srivathsan
Purpose: Defines the GameStats class, which stores game statistics (kept from the starter code).
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

class GameStats:
    """Track statistics for Alien Invasion."""
    
    def __init__(self, ai_game) -> None:
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()


        # High score should never be reset.
        self.high_score = 0

    def reset_stats(self) -> None:
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1