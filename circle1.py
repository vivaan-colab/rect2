import pygame
pygame.init()
window=pygame.display.set_mode((600,500))
window.fill((255,255,255))
green=(150,255,200)
pygame.draw.circle(window,green,(200,200),50)
pygame.draw.circle(window,green,(100,100),50,3)
pygame.display.flip()
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()