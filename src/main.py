import pygame
import math
import random
from config import *
from marble import Marble

# Pygame initialization 
pygame.init()

HEIGHT += 100  # Enlarge the screen height to fit the button under the container

SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
background_image = pygame.image.load('assets/background.png').convert()
background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

# Load shake logo for button
shake_icon = pygame.image.load('assets/shake_icon.png').convert_alpha()
shake_icon = pygame.transform.scale(shake_icon, (30, 30))  # Scale larger to fit bigger button

# Global variables for skill
skill_uses = 2
shake_active = False
shake_timer = 0
button_rect = pygame.Rect((BOX_LEFT + BOX_RIGHT) // 2 - 80, BOX_BOTTOM + 40, 160, 40)  # Larger button

def reset_game():
    global marbles, current_type, next_type, next_next_type, current_marble, game_over, score, last_drop_time, skill_uses, shake_active, shake_timer
    marbles = []
    current_type = random.randint(0, 4)
    next_type = random.randint(0, 4)
    next_next_type = random.randint(0, 4)
    current_marble = Marble(WIDTH // 2, 80, current_type)
    game_over = False
    score = 0
    last_drop_time = 0
    skill_uses = 2
    shake_active = False
    shake_timer = 0

reset_game()

def draw_marble(screen, marble, color, black, ox=0, oy=0):
    x, y, r = int(marble.x + ox), int(marble.y + oy), marble.radius
    pygame.draw.circle(screen, black, (x, y), r + 2) 
    bright_color = (min(255, color[0] + 50), min(255, color[1] + 50), min(255, color[2] + 50))
    pygame.draw.circle(screen, bright_color, (x, y), r)
    
    pygame.draw.circle(screen, (255, 255, 255), (x - r // 3, y - r // 3), r // 2)
    pygame.draw.circle(screen, (255, 255, 255, 150), (x - r // 4, y - r // 4), r // 3)  
    
    for i in range(3):
        star_x = x - r // 2 + i * (r // 2)
        star_y = y - r // 2
        pygame.draw.polygon(screen, (255, 255, 0), [(star_x, star_y - 5), (star_x - 5, star_y), (star_x, star_y + 5), (star_x + 5, star_y)], 0)
    
    if marble.type_id == 0:
        for angle in range(0, 360, 45):
            start_angle = math.radians(angle)
            end_angle = math.radians(angle + 120)
            pygame.draw.arc(screen, black, (x - r, y - r, 2 * r, 2 * r), start_angle, end_angle, 4)
    elif marble.type_id == 1: 
        for i in range(10):
            dot_x = x + int(r * math.cos(2 * math.pi * i / 10) * 0.7)
            dot_y = y + int(r * math.sin(2 * math.pi * i / 10) * 0.7)
            pygame.draw.circle(screen, (255, 255, 255), (dot_x, dot_y), max(3, r // 6))
            pygame.draw.circle(screen, black, (dot_x, dot_y), max(3, r // 6), 2)  
    elif marble.type_id == 2:  
        for i in range(15): 
            dot_r = random.randint(2, max(4, r // 5))
            dot_x = x + random.randint(-r + dot_r, r - dot_r)
            dot_y = y + random.randint(-r + dot_r, r - dot_r)
            if math.sqrt((dot_x - x)**2 + (dot_y - y)**2) + dot_r <= r:  
                dot_color = (random.randint(150, 255), random.randint(150, 255), random.randint(150, 255))
                pygame.draw.circle(screen, dot_color, (dot_x, dot_y), dot_r)
                pygame.draw.circle(screen, black, (dot_x, dot_y), dot_r, 2) 
    elif marble.type_id == 3: 
        for rad in range(r // 2, r, r // 4):
            pygame.draw.circle(screen, (255, 255, 0), (x, y), rad, 4) 
    elif marble.type_id == 4:  
        for angle in range(0, 720, 30):
            rad = r * (angle / 720.0)
            dx = int(rad * math.cos(math.radians(angle)))
            dy = int(rad * math.sin(math.radians(angle)))
            pygame.draw.circle(screen, (255, 255, 0), (x + dx, y + dy), 3)
    elif marble.type_id == 5:  
        for i in range(6):
            bub_r = random.randint(r // 4, r // 2)
            bub_x = x + random.randint(-r + bub_r, r - bub_r)
            bub_y = y + random.randint(-r + bub_r, r - bub_r)
            pygame.draw.circle(screen, (255, 255, 255), (bub_x, bub_y), bub_r)
            pygame.draw.circle(screen, black, (bub_x, bub_y), bub_r, 2) 
    elif marble.type_id == 6: 
        pygame.draw.line(screen, black, (x - r, y), (x + r, y), 5)
        pygame.draw.line(screen, black, (x, y - r), (x, y + r), 5)
        for i in range(4):
            star_x = x + int(r * math.cos(math.pi / 4 + i * math.pi / 2) * 0.5)
            star_y = y + int(r * math.sin(math.pi / 4 + i * math.pi / 2) * 0.5)
            points = [(star_x, star_y - 8), (star_x - 8, star_y), (star_x, star_y + 8), (star_x + 8, star_y)]
            pygame.draw.polygon(screen, (255, 255, 0), points, 0)
    elif marble.type_id == 7:  
        for i in range(30):
            speck_x = x + random.randint(-r, r)
            speck_y = y + random.randint(-r, r)
            if math.sqrt((speck_x - x)**2 + (speck_y - y)**2) <= r:
                speck_color = (random.randint(200, 255), random.randint(200, 255), random.randint(200, 255))
                pygame.draw.circle(screen, speck_color, (speck_x, speck_y), 2)
    elif marble.type_id == 8:  
        for i in range(-r, r, r // 8):
            pygame.draw.line(screen, (255, 255, 255), (x - r, y + i), (x + r, y + i + math.sin(i / 5.0) * 15), 4)
    elif marble.type_id == 9:  
        for rad in range(r // 4, r, r // 4):
            pygame.draw.circle(screen, (255, 255, 0), (x, y), rad, 4)
            pygame.draw.circle(screen, (255, 255, 255, 100), (x, y), rad + 2, 2)  
    elif marble.type_id == 10:  
        for i in range(1, 6):
            shade = (min(255, color[0] + i * 30), min(255, color[1] + i * 30), min(255, color[2] + i * 30))
            pygame.draw.circle(screen, shade, (x, y), int(r * (1 - i / 6.0)), 0)
        pygame.draw.circle(screen, (255, 255, 255), (x - r // 3, y - r // 3), r // 2)

clock = pygame.time.Clock()
running = True
while running:
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_SPACE:
                reset_game()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if not game_over:
                if button_rect.collidepoint(mouse_pos) and skill_uses > 0:
                    # Activate skill: jolt marbles and start shake
                    for f in marbles:
                        f.vx += random.uniform(-50, 50)  # Stronger horizontal impulse
                        f.vy += random.uniform(-10, 10)  # Stronger vertical impulse
                    skill_uses -= 1
                    shake_active = True
                    shake_timer = 180  # 3 seconds at 60 FPS
                elif current_time - last_drop_time >= DROP_DELAY:
                    # Drop marble
                    current_marble.vy = 0 
                    marbles.append(current_marble)
                    current_type = next_type
                    next_type = next_next_type
                    next_next_type = random.randint(0, 4)
                    current_marble = Marble(WIDTH // 2, 80, current_type)
                    last_drop_time = current_time

    if game_over:
        SCREEN.blit(background_image, (0, 0))

        # Dynamic font sizes based on screen width
        game_over_font_size = max(20, WIDTH // 20)  # Minimum 20 for readability
        instruction_font_size = max(15, WIDTH // 30)  # Minimum 15 for readability
        font = pygame.font.SysFont(None, game_over_font_size)
        instruction_font = pygame.font.SysFont(None, instruction_font_size)

        # Render game over text and center it
        game_over_text = font.render(f"Game Over - Score: {score}", True, BLACK)
        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))

        # Render retry instruction and center it
        instruction_text = instruction_font.render("Press SPACE to retry", True, BLACK)
        instruction_rect = instruction_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + HEIGHT // 20))

        # Draw semi-transparent background for better readability
        background_rect = pygame.Surface((max(game_over_rect.width, instruction_rect.width) + 20, game_over_rect.height + instruction_rect.height + 20))
        background_rect.set_alpha(200)  # Semi-transparent (0-255)
        background_rect.fill((255, 255, 255))  # White background
        background_rect_pos = (WIDTH // 2 - background_rect.get_width() // 2, HEIGHT // 2 - background_rect.get_height() // 2)
        SCREEN.blit(background_rect, background_rect_pos)

        # Draw text
        SCREEN.blit(game_over_text, game_over_rect)
        SCREEN.blit(instruction_text, instruction_rect)
        
        pygame.display.flip()
        clock.tick(60)
        continue

    # Update shake
    if shake_active:
        for f in marbles:
            f.vx += random.uniform(-5, 5)  # Stronger continuous horizontal nudge
            f.vy += random.uniform(-2, 2)  # Stronger continuous vertical nudge
        shake_timer -= 1
        if shake_timer <= 0:
            shake_active = False

    # Horizontal sinusoidal shake with increased amplitude
    offset_x = int(60 * math.sin(2 * math.pi * (180 - shake_timer) / 60)) if shake_active else 0
    offset_y = 0  # No vertical shake

    SCREEN.blit(background_image, (offset_x, offset_y))

    # Update current marble position to follow mouse (clamped to box)
    mouse_x, _ = pygame.mouse.get_pos()
    current_marble.x = max(BOX_LEFT + current_marble.radius, min(mouse_x, BOX_RIGHT - current_marble.radius))

    # Update positions and apply gravity for active marbles
    for f in marbles:
        f.vy += GRAVITY
        f.x += f.vx
        f.y += f.vy

        # Wall collisions (sides, bottom, and top during shake)
        if f.x - f.radius < BOX_LEFT:
            f.x = BOX_LEFT + f.radius
            f.vx = -f.vx * RESTITUTION
        if f.x + f.radius > BOX_RIGHT:
            f.x = BOX_RIGHT - f.radius
            f.vx = -f.vx * RESTITUTION
        if f.y + f.radius > BOX_BOTTOM:
            f.y = BOX_BOTTOM - f.radius
            f.vy = -f.vy * RESTITUTION
            f.vx *= FRICTION 
        if shake_active and f.y - f.radius < BOX_TOP:
            f.y = BOX_TOP + f.radius
            f.vy = -f.vy * RESTITUTION

    # Handle marble-marble collisions and merges
    i = 0
    while i < len(marbles):
        j = i + 1
        while j < len(marbles):
            f1 = marbles[i]
            f2 = marbles[j]
            dx = f1.x - f2.x
            dy = f1.y - f2.y
            dist = math.sqrt(dx**2 + dy**2)

            if dist < f1.radius + f2.radius:
                if f1.type_id == f2.type_id and f1.type_id < len(MARBLE_TYPES) - 1:
                    new_type = f1.type_id + 1
                    new_x = (f1.x * f1.mass + f2.x * f2.mass) / (f1.mass + f2.mass)
                    new_y = (f1.y * f1.mass + f2.y * f2.mass) / (f1.mass + f2.mass)
                    new_marble = Marble(new_x, new_y, new_type)
                    new_marble.vx = (f1.vx * f1.mass + f2.vx * f2.mass) / (f1.mass + f2.mass)
                    new_marble.vy = (f1.vy * f1.mass + f2.vy * f2.mass) / (f1.mass + f2.mass)
                    marbles.append(new_marble)
                    score += new_type + 1 
                    del marbles[j]  
                    del marbles[i]
                    break  
                else:
                    if dist == 0:
                        dist = 0.001 
                    nx = dx / dist
                    ny = dy / dist

                    overlap = (f1.radius + f2.radius - dist) / 2
                    f1.x += nx * overlap
                    f1.y += ny * overlap
                    f2.x -= nx * overlap
                    f2.y -= ny * overlap

                    v1 = f1.vx * nx + f1.vy * ny
                    v2 = f2.vx * nx + f2.vy * ny

                    new_v1 = (v1 * (f1.mass - f2.mass) + 2 * f2.mass * v2) / (f1.mass + f2.mass) * RESTITUTION
                    new_v2 = (v2 * (f2.mass - f1.mass) + 2 * f1.mass * v1) / (f1.mass + f2.mass) * RESTITUTION
                    
                    f1.vx += (new_v1 - v1) * nx
                    f1.vy += (new_v1 - v1) * ny
                    f2.vx += (new_v2 - v2) * nx
                    f2.vy += (new_v2 - v2) * ny

                    j += 1
            else:
                j += 1
        i += 1

    # Check game over (only when not shaking)
    if not shake_active:
        for f in marbles:
            if f.y - f.radius < BOX_TOP:
                f.above_counter += 1
                if f.above_counter > 120:  
                    game_over = True
                    break
            else:
                f.above_counter = 0

    # Draw score
    font = pygame.font.SysFont(None, 36)
    score_text = font.render(f"Score: {score}", True, BLACK)
    SCREEN.blit(score_text, (10, 10))

    # Draw the box boundaries with offset, thicker top line during shake
    pygame.draw.line(SCREEN, BLACK, (BOX_LEFT + offset_x, BOX_BOTTOM + offset_y), (BOX_LEFT + offset_x, BOX_TOP + offset_y), 5)
    pygame.draw.line(SCREEN, BLACK, (BOX_RIGHT + offset_x, BOX_BOTTOM + offset_y), (BOX_RIGHT + offset_x, BOX_TOP + offset_y), 5)
    pygame.draw.line(SCREEN, BLACK, (BOX_LEFT + offset_x, BOX_BOTTOM + offset_y), (BOX_RIGHT + offset_x, BOX_BOTTOM + offset_y), 5)
    pygame.draw.line(SCREEN, BLACK, (BOX_LEFT + offset_x, BOX_TOP + offset_y), (BOX_RIGHT + offset_x, BOX_TOP + offset_y), 5 if shake_active else 2)  # Thicker when shaking

    # Draw active marbles with marble-like designs and offset
    for f in marbles:
        draw_marble(SCREEN, f, COLORS[f.type_id], BLACK, offset_x, offset_y)

    # Draw current (preview) marble with marble-like design (no offset)
    draw_marble(SCREEN, current_marble, COLORS[current_marble.type_id], BLACK, 0, 0)

    # Draw preview for next two marbles (no offset)
    preview_font = pygame.font.SysFont(None, 24)
    next_text = preview_font.render("Next:", True, BLACK)
    SCREEN.blit(next_text, (WIDTH - 80, 10))
    
    # Preview next marble (smaller scale)
    next_preview = Marble(WIDTH - 60, 50, next_type)
    next_preview.radius = 15  
    draw_marble(SCREEN, next_preview, COLORS[next_preview.type_id], BLACK, 0, 0)
    
    # Preview next-next marble (smaller scale)
    next_next_preview = Marble(WIDTH - 60, 90, next_next_type)
    next_next_preview.radius = 15 
    draw_marble(SCREEN, next_next_preview, COLORS[next_next_preview.type_id], BLACK, 0, 0)

    # Draw skill button with logo (no offset)
    if skill_uses > 0:
        pygame.draw.rect(SCREEN, (200, 200, 200), button_rect)
        # Draw logo on the left side of the button
        icon_rect = shake_icon.get_rect(center=(button_rect.left + 20, button_rect.centery))
        SCREEN.blit(shake_icon, icon_rect)
        # Draw text centered, shifted right to accommodate logo
        button_font = pygame.font.SysFont(None, 24)  # Larger font size
        button_text = button_font.render(f"Shake ({skill_uses}/2)", True, BLACK)
        text_rect = button_text.get_rect(center=(button_rect.centerx + 15, button_rect.centery))  # Shift right by 15 pixels
        SCREEN.blit(button_text, text_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()