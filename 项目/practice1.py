import pygame
import sys


def run_game():
    # Initialize pygame
    pygame.init()
    # Set up the screen
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Practice Window")

    # Main loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        # Fill the screen with a color (RGB)
        screen.fill((0, 0, 255))

        # Update the display
        pygame.display.flip()


run_game()
