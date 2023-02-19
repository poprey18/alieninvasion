import sys

import pygame
from setting import Settings

class AlienInvasion:
    '''Overall class to manage game assets and behavior'''

    def __init__(self):
        '''Initialize the game, and create game resources'''
        pygame.init()
        self.setting = Settings()
        self.screen = pygame.display.set_mode(
            (self.setting.screen_width, self.setting.screen_height))
        pygame.display.set_caption("Alien Invasion")

        #Set background colour.
        self.bg_colour = (self.setting.bg_colour)

    def run_game(self):
        '''Start the main loop for game'''
        while True:
            # Watch for  keyboardand mouse events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()


            #Redraw the screen during each pass through the loop
            self.screen.fill(self.bg_colour)
            #Make the most resently drawn screen visable.
            pygame.display.flip()

if __name__ == '__main__':
    #Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()