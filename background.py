import pygame

pygame.init()

screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Penguin Game")

background = pygame.transform.scale(
    pygame.image.load("Penny.jpeg"), (500, 500))

penguin = pygame.transform.scale(
    pygame.image.load("Penny.jpeg"), (200, 200))

font = pygame.font.Font(None, 36)
text = font.render("Hello World", True, "black")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, (0, 0))
    screen.blit(penguin, (150, 100))
    screen.blit(text, (180, 380))

    pygame.display.flip()

pygame.quit()