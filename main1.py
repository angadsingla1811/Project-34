import pygame

pygame.init()

width, height = 640, 480
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("My first game screen")

White = (255, 255, 255)
Blue = (0, 0, 255)

font = pygame.font.Font(None, 36)
text = font.render("Welcome to My First Game Screen!", True, (0, 0, 0))
text_rect = text.get_rect(center=(width // 2, 50))

rect_width, rect_height = 200, 100
rect = pygame.Rect(
    width // 2 - rect_width // 2,
    height // 2 - rect_height // 2,
    rect_width,
    rect_height
)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(White)
    pygame.draw.rect(screen, Blue, rect)
    screen.blit(text, text_rect)
    pygame.display.flip()

pygame.quit()