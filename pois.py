import pygame
import random
# classe des pois tombants
class Pois (pygame.sprite.Sprite):
    def __init__(self, action_pois):
        super().__init__()
        self.image=pygame.image.load('pp/petit_pois.png')
        self.image=pygame.transform.scale(self.image, (50,50))
        self.rect= self.image.get_rect()
        self.velocity = random.randint(1,5)
        self.rect.x = random.randint(25, 675)
        self.rect.y = - random.randint(0, 200)
        self.action_pois= action_pois

    def supp_pois(self):
        self.action_pois.all_pois.remove(self)
        # jouer le son de la balle qui tombe
        self.action_pois.jeu.sons.jouer('pluie')

        #vérifier si le nombre de pois est nul
        if len( self.action_pois.all_pois) == 0:
            #remettre la barre à 0
            self.action_pois.recommencer_le_remplissage_de_la_barre_des_pois()
            #faire apparaitre les ennemis
            self.action_pois.jeu.affichage_ennemi()
            self.action_pois.jeu.affichage_ennemi()
            self.action_pois.jeu.affichage_ennemi()
    def chute(self):
        self.rect.y += self.velocity

        # pois ne tombe pas
        if self.rect.y >= 400:
            # supprimer le pois
            self.supp_pois()

            # si il y'a plus de pois
            if len(self.action_pois.all_pois) == 0:
                #recommencer le remplissage de la barre des pois qui tombent
                self.action_pois.recommencer_le_remplissage_de_la_barre_des_pois()
                self.action_pois.mode_pluie = False

        #verifier si les pois touchent le joueur
        if self.action_pois.jeu.point_de_collision(self, self.action_pois.jeu.all_personnages):
            self.supp_pois()
            # baisser les points de vie du joueur
            self.action_pois.jeu.personnage.domage(20)


