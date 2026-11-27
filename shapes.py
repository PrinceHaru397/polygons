import pygame
pygame.init()
WIDTH = 600
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Polygon Shape")
class polygon():
    def __init__(self, color, points):
        self.color = color
        self.points = points
    def draw(self):
        pygame.draw.polygon(screen, self.color, self.points)

triangle = polygon("red", [(300, 100), (200, 250), (400, 250)])
pentagon = polygon("blue", [(100, 300), (150, 250), (220, 270), (220, 350), (150, 370)])

running = True
while running:
    screen.fill("black")
    triangle.draw()
    pentagon.draw()
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.display.update()
pygame.quit()