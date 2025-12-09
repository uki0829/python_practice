class Settings:
    """sotre all settings for aline invasion game"""

    def __init__(self):
        """initialize the game settings"""
        # screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        self.speed_factor = 3
        self.bullet_speed_factor = 6
        self.bullet_width = 5
        self.bullet_height = 10
        self.bullet_color = (255, 0, 0)
        self.bullets_allowed = 5
        self.alien_speed_factor = 2
        self.fleet_direction = 1  # 1 represents right; -1 represents left
        self.fleet_drop_speed = 10
        self.ship_limit = 3
        self.ship_speed_factor = 1.5
