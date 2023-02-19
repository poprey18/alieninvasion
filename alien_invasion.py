import sys
import pygame

from setting import Settings
from ship import Ship

class AlienInvasion:
    '''Overall class to manage game assets and behavior'''

    def __init__(self):
        '''Initialize the game, and create game resources'''
        pygame.init()
        self.setting = Settings()
        #Setting Screen Dimensions
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.setting.screen_width = self.screen.get_rect().width
        self.setting.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")

        # Set background colour.
        self.bg_colour = (self.setting.bg_colour)

        self.ship = Ship(self)

    def run_game(self):
        '''Start the main loop for game'''
        while True:
            self._check_events_()
            self.ship.update()
            self._update_screen()

    def _update_screen(self):
        # Redraw the screen during each pass through the loop
        self.screen.fill(self.bg_colour)
        self.ship.blitme()
        # Make the most resently drawn screen visable.
        pygame.display.flip()

    def _check_events_(self):
        # Watch for  keyboard and mouse events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        '''responds to keydown events'''
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        if event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        '''responds to keyup events'''
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        if event.key == pygame.K_LEFT:
            self.ship.moving_left = False

if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()