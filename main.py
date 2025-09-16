import pygame

pygame.init()
screen_width, screen_height = 500, 500
font_size=72
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('hello')


background_image = pygame.transform.scale(pygame.image.load("download.jpg"),
                                          (screen_width, screen_height))
    
font = pygame.font.SysFont("Times New Roman", font_size)

font.render("Hello welcome to my world!")

    
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
pygame.quit()