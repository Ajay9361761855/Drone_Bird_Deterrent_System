import pygame
import random

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Drone Bird Deterrent Simulation")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# Drone Properties
drone = pygame.Rect(100, HEIGHT // 2 - 25, 60, 60)
birds = []

# Timers
ADD_BIRD_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ADD_BIRD_EVENT, 1500)  # Add bird every 1.5 sec

# Fonts
font = pygame.font.SysFont(None, 36)

# Main Loop
clock = pygame.time.Clock()
running = True
deterrent_active = False

# Bird spawn from all sides
def spawn_bird():
    side = random.choice(['left', 'right', 'top', 'bottom'])
    if side == 'left':
        return pygame.Rect(0, random.randint(50, HEIGHT - 50), 20, 20), (5, 0)
    elif side == 'right':
        return pygame.Rect(WIDTH, random.randint(50, HEIGHT - 50), 20, 20), (-5, 0)
    elif side == 'top':
        return pygame.Rect(random.randint(50, WIDTH - 50), 0, 20, 20), (0, 5)
    elif side == 'bottom':
        return pygame.Rect(random.randint(50, WIDTH - 50), HEIGHT, 20, 20), (0, -5)

# Draw Everything
def draw_window():
    win.fill(WHITE)
    pygame.draw.rect(win, GREEN if not deterrent_active else YELLOW, drone)
    for bird, _ in birds:
        pygame.draw.circle(win, RED, (bird.x, bird.y), 20)
    text = font.render("Deterrent: " + ("ACTIVE" if deterrent_active else "OFF"), True, BLACK)
    win.blit(text, (10, 10))
    pygame.display.update()

# Main Game Loop
while running:
    clock.tick(60)
    deterrent_active = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == ADD_BIRD_EVENT:
            bird, velocity = spawn_bird()
            birds.append((bird, velocity))

    # Simulate drone forward movement by shifting background (birds)
    for i in range(len(birds)):
        bird, velocity = birds[i]
        bird.x += velocity[0] - 2  # Background scrolls left by 2px
        bird.y += velocity[1]

        # Remove bird if off-screen
        if bird.x < -20 or bird.x > WIDTH + 20 or bird.y < -20 or bird.y > HEIGHT + 20:
            birds[i] = None

        # Proximity Detection (Evasion)
        if drone.colliderect(bird.inflate(100, 100)):
            deterrent_active = True
            dx = drone.centerx - bird.centerx
            dy = drone.centery - bird.centery

            # Evasive Maneuver (Speed = 15)
            if abs(dx) > abs(dy):
                if dx > 0 and drone.x < WIDTH - drone.width - 15:
                    drone.x += 15  # Move Right Fast
                elif dx < 0 and drone.x > 15:
                    drone.x -= 15  # Move Left Fast
            else:
                if dy > 0 and drone.y < HEIGHT - drone.height - 15:
                    drone.y += 15  # Move Down Fast
                elif dy < 0 and drone.y > 15:
                    drone.y -= 15  # Move Up Fast

    # Clean up birds
    birds = [b for b in birds if b is not None]

    # Auto Forward Drone Movement (Simulated frame movement)
    if drone.x < WIDTH // 2:
        drone.x += 2  # Drone slowly moves forward (right)

    draw_window()

pygame.quit()
