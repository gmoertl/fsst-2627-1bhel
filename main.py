import pygame

pygame.init() 

# 1. Fenster
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)


#Player 1
Player1 = pygame.Rect( 20, 20, 100, 100 )

player = pygame.Rect( 0, 0, 20, 20)

# 2. Game loop
while True:

    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == 256:
            exit()

    # draw the rect