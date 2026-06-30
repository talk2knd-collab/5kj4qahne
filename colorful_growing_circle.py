import pygame
pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill("white")

class Circle:
    def __init__(self, color, pos, r):
        self.color=color
        self.pos=pos
        self.r=r
        self.screen=screen
    def draw(self):
        pygame.draw.circle(self.screen, self.color, self.pos, self.r)

    def grow(self,r):
        self.r += r
        pygame.draw.circle(self.screen, self.color, self.pos, self.r)

position=(200,200)
radius=50
wid=2
pygame.draw.circle(screen,"yellow",position,radius,wid)
pygame.display.update()

circle1=Circle("blue",position,radius+60)
circle2=Circle("red",position,radius+40)
circle3=Circle("yellow",position,5)
circle4=Circle("green",position,20)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            circle1.draw()
            circle2.draw()
            circle3.draw()
            circle4.draw()
            pygame.display.update()

        elif event.type == pygame.MOUSEBUTTONUP:
            circle1.grow(20)
            circle2.grow(20)
            circle3.grow(20)
            circle4.grow(20)

        elif event.type == pygame.MOUSEMOTION:
            pos = pygame.mouse.get_pos()
            black_circle=Circle("black",pos,5)
            black_circle.draw()
            pygame.display.update()

            pygame.display.update()