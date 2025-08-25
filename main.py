import pygame, sys, random

pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")
clock = pygame.time.Clock()

bird_x, bird_y = 100, HEIGHT // 2
bird_radius = 20
gravity = 0.5
velocity = 0
game_over = False
score = 0

pipe_width = 60
pipe_gap = 150
pipes = []
def create_pipe():
    height = random.randint(100, 400)
    return [WIDTH, height, False]  

pipes.append(create_pipe())

font = pygame.font.SysFont(None, 48)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                velocity = -8
            if event.key == pygame.K_r and game_over:
                bird_y = HEIGHT // 2
                velocity = 0
                pipes = [create_pipe()]
                score = 0
                game_over = False

    if not game_over:
        velocity += gravity
        bird_y += velocity

        for pipe in pipes:
            pipe[0] -= 3
            if not pipe[2] and pipe[0] + pipe_width < bird_x:
                score += 1
                pipe[2] = True

        if pipes[-1][0] < WIDTH - 200:
            pipes.append(create_pipe())
        if pipes[0][0] < -pipe_width:
            pipes.pop(0)

        if bird_y - bird_radius < 0 or bird_y + bird_radius > HEIGHT:
            game_over = True
        for x, h, _ in pipes:
            if bird_x + bird_radius > x and bird_x - bird_radius < x + pipe_width:
                if bird_y - bird_radius < h or bird_y + bird_radius > h + pipe_gap:
                    game_over = True

    screen.fill((135, 206, 235))
    pygame.draw.circle(screen, (255, 255, 0), (bird_x, int(bird_y)), bird_radius)

    for x, h, _ in pipes:
        pygame.draw.rect(screen, (0, 200, 0), (x, 0, pipe_width, h))
        pygame.draw.rect(screen, (0, 200, 0), (x, h + pipe_gap, pipe_width, HEIGHT))

    text = font.render(str(score), True, (255, 255, 255))
    screen.blit(text, (WIDTH//2 - 20, 20))

    if game_over:
        over_text = font.render("R pour Restart", True, (255, 0, 0))
        screen.blit(over_text, (20, HEIGHT//2))

    pygame.display.update()
    clock.tick(60)
