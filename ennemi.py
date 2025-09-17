import pygame
import random

#creer la classe qui va gerer les ennemis
class Ennemi(pygame.sprite.Sprite):
    def __init__(self, jeu):
        super().__init__()
        self.jeu=jeu
        self.health=100
        self.max_health=100
        self.attack=0.3
        self.image=pygame.image.load('pp/ennemi.png')
        self.image=pygame.transform.scale(self.image,(80,80))
        self.rect=self.image.get_rect()
        self.rect.x=620 + random.randint(0,50)
        self.rect.y=285
        self.velocity=random.randint(10,15)

    def domage(self, degat):
        # infliger les dégats
        self.health -= degat
        #verifier si le nouveau nombre de point de l'ennemi est suprieur à 0
        if self.health <= 0:
            #augmenter le score
            self.jeu.ajout_score()
            # faire réaparaitre l'ennemi comme un autre ennemi mais avec des propriétés un peu differentes
            self.rect.x= 620+random.randint(0,50)
            self.velocity= random.randint(1, 2)
            self.health=self.max_health


            # si la barre pour les pois est pleine:
            if self.jeu.action_pois.barre_de_pois_totalement_pleine():
                # retirer l'ennemi du jeu
                self.jeu.all_ennemis.remove(self)

                # essayer de déclancher la pluie de pois
                self.jeu.action_pois.pluie_pois()

    def barre_vitale(self, surface):
        # dessinner la barre de vie arriere(surface,couleur,position)
        pygame.draw.rect(surface, (111, 20, 60), [self.rect.x, self.rect.y-20, self.max_health, 5])

        # dessinner la barre de vie
        pygame.draw.rect(surface,(111, 210, 46), [self.rect.x, self.rect.y-20, self.health, 4])


    def deplacement_ennemi(self):
        #possible seulement en cas d'abscence de collision un groupe de personnage
        if not self.jeu.point_de_collision(self, self.jeu.all_personnages):
            self.rect.x -= self.velocity
        # si l'ennemi est en collision avec le personnage
        else:
            # infliger les degats au personnage(joueur)
            self.jeu.personnage.domage(self.attack)

#définir une classe pour les petites gousses de pois
#class Petite_gousse(Ennemi):
   #def __init__(self, jeu):
        #super().__init__(jeu,"pg")
