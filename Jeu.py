import pygame
import random
from action_pois import action_pois_tombant
from personnage import personnage
from ennemi import Ennemi
from sons import Sons


# creer une classe qui va representer notre jeu
class Jeu:
    def __init__(self):
        #definir si le jeu a commencé
        self.is_playing = False
        # génerer notre personnage quand une nouvelle partie est crée
        self.all_personnages= pygame.sprite.Group()
        self.personnage = personnage(self)
        self.all_personnages.add(self.personnage)

        #gerer les sons
        self.sons= Sons()

        # générer l'évènement de spois qui tombent
        self.action_pois = action_pois_tombant(self)

        #creation d'un groupe d'ennemis
        self.all_ennemis= pygame.sprite.Group()
        #mettre le score à 0 au début du jeu
        self.score=0
        self.pressed={}



    def start(self):
        self.is_playing = True
        self.affichage_ennemi()
        self.affichage_ennemi()
        #jouer la musique du jeu
        self.sons.jouer('musique')

    def ajout_score(self):
        self.score += 1

    def jeu_fini(self):
        #remettre le jeu à zero
        self.all_ennemis = pygame.sprite.Group()
        self.action_pois.all_pois=pygame.sprite.Group()
        self.personnage.health = self.personnage.max_health
        self.action_pois.recommencer_le_remplissage_de_la_barre_des_pois()
        self.is_playing= False
        self.score=0
        # jouer le son de game_over
        self.sons.jouer('game_over')
    def mise_a_jour(self, fenetre):

        #afficher le score
        #choix de la police d'écriture du score
        police = pygame.font.SysFont("monospace",16)
        texte_score = police.render(f"Score:{self.score}", 1, (0,0,0))
        fenetre.blit(texte_score,(20,20))

        # faire apparaitre le joueur dans la fenetre du jeu
        fenetre.blit(self.personnage.image, self.personnage.rect)

        # actualiser la barre de vie du joueur
        self.personnage.barre_vitale(fenetre)

        #actualiser la barre d'évènement du jeu
        self.action_pois.chargement_barre(fenetre)

        # recuperation des balles
        for balle in self.personnage.all_balles:
            balle.mouv_balle()

        # recuperation des ennemis
        for ennemi in self.all_ennemis:
            ennemi.deplacement_ennemi()
            ennemi.barre_vitale(fenetre)

        # récuperer les pois du jeu
        for pois in self.action_pois.all_pois:
            pois.chute()

        # appliquer l'ensemble des images du groupe de balles
        self.personnage.all_balles.draw(fenetre)

        # appliquer l'ensemble des ennemis sur la fenetre du jeu
        self.all_ennemis.draw(fenetre)

        #appliquer l'ensemble des images des pois tombants
        self.action_pois.all_pois.draw(fenetre)

        # verifier si la direction dans laquelle le joueur souhaite aller
        if self.pressed.get(pygame.K_RIGHT):
            # verifier que le joueur peut se déplacer à droite pour empecher qu'il ne sorte de la fenetre du jeu
            if self.personnage.rect.x < 600:
                self.personnage.move_right()

        elif self.pressed.get(pygame.K_LEFT):
            # verifier que le joueur peut se déplacer à gauche pour empecher qu'il ne sorte de la fenetre du jeu
            if self.personnage.rect.x > 0:
                self.personnage.move_left()



    def affichage_ennemi(self):
        ennemi = Ennemi(self)
        self.all_ennemis.add(ennemi)

    def point_de_collision(self, sprite, group):
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)







