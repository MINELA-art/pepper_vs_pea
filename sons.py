import pygame
class Sons:
    def __init__(self):
        self.sons={
            'click': pygame.mixer.Sound("pp/click.wav"),
            'game_over': pygame.mixer.Sound("pp/game_over.wav"),
            'pluie': pygame.mixer.Sound("pp/pois+sol.mp3"),
            'tir': pygame.mixer.Sound("pp/feu_sortant.mp3"),
            'musique': pygame.mixer.Sound("pp/musique.mp3"),
        }

    def jouer(self, nom):
        self.sons[nom].play()
