import pygame


class Ship:
    def __init__(self, ai_settings, screen):
        """Intialize the ship and it's startign position"""
        self.screen = screen
        self.ai_settings = ai_settings
        # load the ship image and get its rect
        self.image = pygame.image.load("images/space_ship.bmp")
        self.image = pygame.transform.scale(self.image, (40, 75))
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        # start each ship in the bottom center of the screen
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom
        self.center = float(self.rect.centerx)
        # movement flags
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def update(self):
        """update the ship's position based on movement flag"""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.speed_factor
        self.rect.centerx = self.center
        if self.moving_up and self.rect.top > 0:
            self.rect.centery -= self.ai_settings.speed_factor
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.centery += self.ai_settings.speed_factor

    def blitme(self):
        """draw the sip at its current location"""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """center the ship on the screen"""
        self.center = self.screen_rect.centerx
