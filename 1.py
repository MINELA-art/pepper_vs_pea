import math

import pygame
pygame.init()

from Jeu import Jeu

#def de la FPS pour la vitesse du jeu
clock = pygame.time.Clock()
FPS = 30
#générer la fenetre du jeu
pygame.display.set_caption("pepper vs pea")
fenetre=pygame.display.set_mode((700,400))

# création de l'arrière plan du jeu
image_de_fond=pygame.image.load('pp/fond.jpg')
image_de_fond=pygame.transform.scale(image_de_fond, (700,400))

# charger la page d'accueil du jeu avant le démarage de la partie
acceuil = pygame.image.load('pp/acceuil1.png')
acceuil = pygame.transform.scale(acceuil, (400,400))
acceuil_rect=acceuil.get_rect()
acceuil_rect.x= math.ceil(fenetre.get_width()/4)
acceuil_rect = acceuil.get_rect()

#boutton de lancement de la partie
bouton_start = pygame.image.load('pp/bouton.png')
bouton_start = pygame.transform.scale(bouton_start, (200,100))
bouton_start_rect=bouton_start.get_rect()
bouton_start_rect.x= 400
bouton_start_rect.y= 200

#charger le jeu
jeu=Jeu()

fenetre_reste_ouverte= True

while fenetre_reste_ouverte:
    clock.tick(FPS)

    #mettre l'arrière plan du jeu dans la fenetre du jeu
    fenetre.blit(image_de_fond, (0,0))

    #verifier si le jeu a commencé
    if jeu.is_playing :
        #declencher les elements de la partie
        jeu.mise_a_jour(fenetre)
    # vérifier que le jeu n'a pas encore commencé
    else :
        #ajouter l'ecran de bienvenue
        fenetre.blit(acceuil, acceuil_rect)
        fenetre.blit(bouton_start, bouton_start_rect)

        


    #mise à jour de l'écran
    pygame.display.flip()

    #si le joueur ferme la fenetre du jeu
    for action in pygame.event.get():
        if action.type==pygame.QUIT:
            fenetre_reste_ouverte= False
            pygame.quit()

        #detecter si le joueur presse une touche du clavier
        elif action.type == pygame.KEYDOWN:
            jeu.pressed[action.key] = True

            #detecter si la touche espace est enclenchée pour lancer les balles
            if action.key==pygame.K_SPACE:
                if jeu.is_playing:
                    jeu.personnage.lance_balle()
                else:
                    # faire le son du click
                    jeu.sons.jouer('click')
                    # lancer le jeu
                    jeu.start()


        # detecter si le joueur lache une touche du clavier
        elif action.type == pygame.KEYUP:
            jeu.pressed[action.key] = False
        elif action.type == pygame.MOUSEBUTTONDOWN:
            # verifier si la souris touche le bouton start
            if bouton_start_rect.collidepoint(action.pos):
                #faire le son du click
                jeu.sons.jouer('click')
                # lancer le jeu
                jeu.start()





