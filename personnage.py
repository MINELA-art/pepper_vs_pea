import pygame
from balle import balle


#créer une premiere classe pour le personnage
class personnage(pygame.sprite.Sprite):
    def __init__(self, jeu):
        super().__init__()
        self.jeu= jeu
        self.health = 100
        self.max_health = 100
        self.attack=20
        self.velocity =3
        self.all_balles=pygame.sprite.Group()
        self.image = pygame.image.load('pp/perso.png')
        self.image=pygame.transform.scale(self.image,(100,100))
        self.rect = self.image.get_rect()
        self.rect.x=300
        self.rect.y=270

    def domage(self, degat):
        if self.health > 0:
            self.health -= degat
        else:
            # si le joueur n'a plus de points de vie:
            self.jeu.jeu_fini()

    def barre_vitale(self, surface):
        # dessinner la barre de vie arriere(surface,couleur,position)
        pygame.draw.rect(surface, (111, 20, 60), [self.rect.x, self.rect.y - 20, self.max_health, 8])

        # dessinner la barre de vie
        pygame.draw.rect(surface, (111, 210, 46), [self.rect.x, self.rect.y - 20, self.health, 7])


    def lance_balle(self):
        #creer une nouvelle instance de la classe balle
        self.all_balles.add(balle(self))
        self.jeu.sons.jouer('tir')

    def move_right(self):
        #possible que si le joueur n'est pas en collision avec l'ennemi
        if not self.jeu.point_de_collision(self, self.jeu.all_ennemis):
            self.rect.x += self.velocity


    def move_left(self):
        self.rect.x -= self.velocity

    def move_up(self):
        self.rect.y -= self.velocity

    def move_down(self):
        self.rect.y += self.velocity

