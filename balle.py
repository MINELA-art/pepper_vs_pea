import pygame
from sons import Sons
#definir la classe qui gere la balle
class balle(pygame.sprite.Sprite):
    # definition du constructeur
    def __init__(self,personnage):
        super().__init__()
        #caractéristique d'une balle
        self.velocity = 3
        self.personnage = personnage
        self.image=pygame.image.load('pp/balle.png')
        self.image=pygame.transform.scale(self.image,(40,50))
        self.rect=self.image.get_rect()
        self.rect.x=personnage.rect.x+100
        self.rect.y=personnage.rect.y+25
        self.image_originale=self.image
        self.angle=0

    def rotation_balle(self):
        #tourner les balles en deplacement
        self.angle=self.angle+10
        self.image=pygame.transform.rotozoom(self.image_originale, self.angle,1)
        self.rect=self.image.get_rect(center=self.rect.center)

    def supp_balle(self):
        self.personnage.all_balles.remove(self)


    def mouv_balle(self):
        self.rect.x += self.velocity
        self.rotation_balle()

        #verifier si la balle entre en collision avec un monstre
        for ennemi in self.personnage.jeu.point_de_collision(self,self.personnage.jeu.all_ennemis):
            #supprimer la balle
            self.supp_balle()
            # infliger le degat
            ennemi.domage(self.personnage.attack)


        #suppression des balles lorsqu'elles sortent de la fenetre du jeu
        if self.rect.x>700:
            self.supp_balle()

