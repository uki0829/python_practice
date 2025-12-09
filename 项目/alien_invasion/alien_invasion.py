import pygame
from ship import Ship
from settings import Settings
import game_functions as gf
from pygame.sprite import Group
from game_stats import GameStats
from button import Button


def run_game():
    # Initialize game and create a screen object
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion")
    # create button
    play_button = Button(ai_settings, screen, "Play")
    # estatblish game statistics
    stats = GameStats(ai_settings)
    # make a ship
    ship = Ship(ai_settings, screen)
    bullets = Group()
    # build a alien
    aliens = Group()
    gf.create_fleet(ai_settings, screen, ship, aliens)
    # Start the main loop for the game
    while True:
        # use the check events function that we defined
        gf.check_events(ai_settings, screen, ship, bullets)
        if stats.game_active:
            ship.update()
            gf.update_bullets(ai_settings, screen, ship, aliens, bullets)
            gf.update_aliens(ai_settings, stats, screen, ship, aliens, bullets)
        # use the update screen function that we defined
        gf.update_screen(ai_settings, screen, ship, aliens, bullets, play_button)
        # get rid of bullets that have disappeared
        for bullet in bullets.copy():
            if bullet.rect.bottom <= 0:
                bullets.remove(bullet)


run_game()
