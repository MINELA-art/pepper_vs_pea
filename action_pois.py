
import pygame
from pois import Pois

#création d'une classe pour gerer cette action à un temps régulier
class action_pois_tombant:
    # compteur qui surveillera le chargement actuel de la barre
    def __init__(self, jeu):
        self.percent = 0
        self.percent_vitesse = 40
        self.jeu = jeu
        self.mode_pluie = False

        #définir un groupe de pois tombants
        self.all_pois=pygame.sprite.Group()

    def ajout_pourcetage(self):
            self.percent += self.percent_vitesse/100

    def barre_de_pois_totalement_pleine(self):
        return self.percent >= 100

    def recommencer_le_remplissage_de_la_barre_des_pois(self):
        self.percent=0

    def pois_qui_tombe(self):
        # boucle pour les valeurs entre 1 et 10.
        for i in range(1, 15):
            # faire apparaitre le premier pois
            self.all_pois.add(Pois( self))

    def pluie_pois(self):
        #cas ou la barre de chargement des pois est totalement pleine
        if self.barre_de_pois_totalement_pleine() and len( self.jeu.all_ennemis ) == 0 :
            self.pois_qui_tombe()
            self.mode_pluie = True

    def chargement_barre (self, surface):

            #ajouter un pourcentage à la barre de chargement des pois
            self.ajout_pourcetage()


            #barre noire arrière
            pygame.draw.rect(surface, (0,0,0),[0,surface.get_height()-30, surface.get_width(), 10])
            #barre rouge avant
            pygame.draw.rect(surface, (187, 11, 11), [0, surface.get_height()-30, (surface.get_width()/100)*self.percent, 8])