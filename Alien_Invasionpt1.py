"""
Program Name: Galactic Defender - Track 2 (Alien_Invasionpt1.py)
Author: Ankith Srivathsan
Purpose: Main game file. Runs the game loop, handles input, game states (LAUNCH screen, play, game over), scoring, HUD, and audio.
Starter Code Links: https://github.com/ehmatthes/pcc_3e
Date Updated: 12/13/2026
"""

import sys
from time import sleep
from pathlib import Path

import pygame

from bullet import Bullet
from alien import Alien
from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from ship import Ship
from button import Button
from starfield import Starfield
from planet import Planet


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self) -> None:
        """Initialize the game, and create game resources."""
        pygame.init()
        pygame.mixer.music.set_volume(0.3)
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Galactic Defender - Track 2")

        # Load the laser sound.
        self.laser_sound = pygame.mixer.Sound(Path(__file__).parent / 'sounds' / 'laser.ogg')
        self.explosion_sound = pygame.mixer.Sound(Path(__file__).parent / 'sounds' / 'explosion.ogg')
        self.click_sound = pygame.mixer.Sound(Path(__file__).parent / 'sounds' / 'select.ogg')
        self.hit_sound = pygame.mixer.Sound(Path(__file__).parent / 'sounds' / 'game_over.ogg')
        self.bg_music = Path(__file__).parent / 'sounds' / 'Background.mp3'
        self.game_over_music = Path(__file__).parent / 'sounds' / 'Pressure.ogg'


        # Create an instance to store game statistics.
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        # Set the background color
        self.bg_color = self.settings.bg_color
        self.starfield = Starfield(self)
        self.planet = Planet(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        #Start Alien Invasion in an inactive state; the LAUNCH button shows first.
        self.game_active = False

        self.play_button = Button(self, "LAUNCH")
        self.banner_font = pygame.font.SysFont('arial', 72, bold=True)
        self.banner_text = "GALACTIC DEFENDER"

    def run_game(self) -> None:
        """Start the main loop for the game."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(60)


    def _check_events(self) -> None:
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos: tuple[int, int]) -> None:
        """Start a new game when the player clicks LAUNCH."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            self.click_sound.play()
            pygame.mixer.music.load(self.bg_music)
            pygame.mixer.music.play(-1)

            # Reset the game settings.
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True


            self.bullets.empty()
            self.aliens.empty()


            self._create_fleet()
            self.ship.center_ship()
            # Hide the mouse cursor.
            pygame.mouse.set_visible(False)

    def _check_keydown_events(self, event: pygame.event.Event) -> None:
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event: pygame.event.Event) -> None:
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self) -> None:
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.laser_sound.play()

    def _update_bullets(self) -> None:
        """Update the position of bullets and get rid of old bullets."""
        self.bullets.update()

        # Get rid of bullets that have disappeared off the top of the screen.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self) -> None:
        """Respond to bullet-alien collisions."""
        # check for any bullets that have hit aliens.
        # if so, get rid of the bullet and the alien
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
            self.explosion_sound.play()

        if not self.aliens:
            # Destroy existing bullets and create a new fleet.
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()
            self.stats.level += 1
            self.sb.prep_level()

    def _update_aliens(self) -> None:
        """Check if the fleet is at an egde, then update postions."""
        self._check_fleet_edges()
        self.aliens.update()

        # Look for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        # look for aliens hitting the bottom of the screen.
        self._check_aliens_bottom()


    def _ship_hit(self) -> None:
        """Respond to the ship being hit by an alien."""
        self.hit_sound.play()
        if self.stats.ships_left > 0:
            # Lose one ship and update the HUD.
            self.stats.ships_left -= 1
            self.sb.prep_ships()
            # Clear bullets and aliens, then rebuild the fleet.
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            # Out of ships: game over, bring back the cursor and Play button.
            self.game_active = False
            self.banner_text = "GAME OVER"
            pygame.mouse.set_visible(True)
            pygame.mixer.music.load(self.game_over_music)
            pygame.mixer.music.play(-1)

    def _check_aliens_bottom(self) -> None:
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Treat this the same as if the ship got hit.
                self._ship_hit()
                break

    def _create_fleet(self) -> None:
        """Create the alien fleet in a V (wedge) formation."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        center_x = self.settings.screen_width // 2 - alien_width // 2
        rows = 5
        for row in range(rows):
            offset = int((rows - 1 - row) * alien_width * 1.5)
            y_position = int(alien_height + row * alien_height * 1.5)
            self._create_alien(center_x - offset, y_position)
            if offset > 0:
                self._create_alien(center_x + offset, y_position)

    def _create_alien(self, x_position: int, y_position: int) -> None:
        """Create an alien and place it in the row"""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self) -> None:
        """Respond approproately if any aliens have reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self) -> None:
        """Drop the entire fleet and change the fleet's direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_screen(self) -> None:
        """Update images on the screen, and flip to the new screen."""
        # Fill the background with deep space, then draw the moving stars.
        self.screen.fill((5, 5, 20))
        self.planet.draw()
        self.starfield.update()
        self.starfield.draw()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        # Draw the score information.
        self.sb.show_score()
        if not self.game_active:
            self._draw_banner()
            self.play_button.draw_button()
        pygame.display.flip()

    def _draw_banner(self) -> None:
        """Draw the title or GAME OVER text above the LAUNCH button."""
        banner = self.banner_font.render(self.banner_text, True, (0, 229, 255))
        banner_rect = banner.get_rect()
        banner_rect.centerx = self.screen.get_rect().centerx
        banner_rect.bottom = self.play_button.rect.top - 30
        self.screen.blit(banner, banner_rect)


if __name__ == '__main__':
    # make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()


