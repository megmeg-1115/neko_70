import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 700, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("cat_80")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 22)
big_font = pygame.font.SysFont(None, 40)

friendship = 0
MAX_FRIENDSHIP = 100
level = 1
level_up_timer = 0

button_apple = pygame.Rect(WIDTH - 300, HEIGHT - 60, 130, 40)
button_milk = pygame.Rect(WIDTH - 150, HEIGHT - 60, 130, 40)

cat_x = WIDTH // 2
cat_y = HEIGHT // 2 + 60
cat_dir = 1
cat_speed_walk = 0.22
cat_state = "walk"
cat_state_timer = 0

hearts = []
bubble = None


def draw_night_background():
    for y in range(0, HEIGHT, 2):
        t = y / HEIGHT
        r = int(5 + (25 - 5) * t)
        g = int(10 + (35 - 10) * t)
        b = int(25 + (60 - 25) * t)
        pygame.draw.rect(screen, (r, g, b), (0, y, WIDTH, 2))
    pygame.draw.circle(screen, (250, 248, 230), (90, 70), 20)
    for s in [(550, 40), (430, 60), (300, 30), (160, 90), (650, 100)]:
        pygame.draw.circle(screen, (235, 235, 255), s, 2)
    for x in [0, 100, 250, 400, 550]:
        pygame.draw.polygon(screen, (15, 20, 35),
                            [(x, HEIGHT - 50), (x + 75, HEIGHT - 140), (x + 150, HEIGHT - 50)])
    pygame.draw.rect(screen, (20, 25, 45), (0, HEIGHT - 50, WIDTH, 50))


def draw_cat_side(x, y, dir_):
    body_color = (176, 125, 83)
    ear_inner = (210, 170, 140)
    shadow_color = (120, 85, 55)

    pygame.draw.ellipse(screen, shadow_color, (x - 29, y - 16, 58, 28))
    pygame.draw.ellipse(screen, body_color, (x - 28, y - 18, 56, 28))

    if dir_ >= 0:
        head_x = x + 24
        head_y = y - 6
        pygame.draw.circle(screen, body_color, (head_x, head_y), 12)
        pygame.draw.polygon(screen, body_color, [(head_x - 6, head_y - 10), (head_x - 2, head_y - 24), (head_x + 4, head_y - 10)])
        pygame.draw.polygon(screen, ear_inner, [(head_x - 5, head_y - 11), (head_x - 2, head_y - 20), (head_x + 2, head_y - 11)])
        pygame.draw.circle(screen, (15, 15, 15), (head_x + 4, head_y), 2)
        pygame.draw.line(screen, body_color, (x - 18, y - 8), (x - 32, y - 20), 3)
    else:
        head_x = x - 24
        head_y = y - 6
        pygame.draw.circle(screen, body_color, (head_x, head_y), 12)
        pygame.draw.polygon(screen, body_color, [(head_x + 6, head_y - 10), (head_x + 2, head_y - 24), (head_x - 4, head_y - 10)])
        pygame.draw.polygon(screen, ear_inner, [(head_x + 5, head_y - 11), (head_x + 2, head_y - 20), (head_x - 2, head_y - 11)])
        pygame.draw.circle(screen, (15, 15, 15), (head_x - 4, head_y), 2)
        pygame.draw.line(screen, body_color, (x + 18, y - 8), (x + 32, y - 20), 3)

    pygame.draw.line(screen, body_color, (x - 10, y + 7), (x - 10, y + 24), 4)
    pygame.draw.line(screen, body_color, (x + 10, y + 7), (x + 10, y + 24), 4)


def draw_buttons(level):
    pygame.draw.rect(screen, (50, 85, 130), button_apple, border_radius=10)
    center = (button_apple.x + 65, button_apple.y + 22)
    pygame.draw.circle(screen, (230, 50, 60), center, 10)
    pygame.draw.rect(screen, (20, 120, 40), (center[0] - 2, center[1] - 14, 4, 5))
    pygame.draw.circle(screen, (30, 150, 60), (center[0] + 6, center[1] - 14), 4)

    if level >= 2:
        pygame.draw.rect(screen, (90, 130, 170), button_milk, border_radius=10)
        bx, by = button_milk.x + 65, button_milk.y + 22
        pygame.draw.rect(screen, (255, 255, 255), (bx - 7, by - 12, 14, 22), border_radius=3)
        pygame.draw.rect(screen, (180, 220, 255), (bx - 7, by - 5, 14, 10), border_radius=3)
        pygame.draw.rect(screen, (255, 255, 255), (bx - 8, by - 15, 16, 4), border_radius=2)


def draw_friendship_bar(value, level):
    label = font.render(f"Friendship (Lv.{level})", True, (230, 230, 230))
    screen.blit(label, (20, HEIGHT - 84))
    bg = pygame.Rect(20, HEIGHT - 55, 300, 18)
    pygame.draw.rect(screen, (30, 40, 60), bg, border_radius=6)
    ratio = min(value / MAX_FRIENDSHIP, 1.0)
    fg = pygame.Rect(20, HEIGHT - 55, int(300 * ratio), 18)
    pygame.draw.rect(screen, (255, 150, 160), fg, border_radius=6)
    num = font.render(f"{value}/{MAX_FRIENDSHIP}", True, (230, 230, 230))
    screen.blit(num, (330, HEIGHT - 58))


def add_heart(x, y):
    hearts.append({"x": x, "y": y, "vy": -0.6, "life": 120})


def draw_hearts():
    remove_idx = []
    for i, h in enumerate(hearts):
        h["y"] += h["vy"]
        h["life"] -= 1
        color = (255, 140, 160)
        x = h["x"]
        y = h["y"]
        pygame.draw.circle(screen, color, (int(x - 3), int(y)), 5)
        pygame.draw.circle(screen, color, (int(x + 3), int(y)), 5)
        pygame.draw.polygon(screen, color, [(x - 7, y + 2), (x + 7, y + 2), (x, y + 11)])
        if h["life"] <= 0:
            remove_idx.append(i)
    for i in reversed(remove_idx):
        del hearts[i]


def show_bubble(kind, x, y, dir_):
    global bubble
    offset_x = 40 if dir_ >= 0 else -40
    bubble = {"kind": kind, "x": x + offset_x, "y": y - 65, "timer": 70}


def draw_bubble():
    global bubble
    if not bubble:
        return
    bubble["timer"] -= 1
    x = bubble["x"]
    y = bubble["y"]
    pygame.draw.rect(screen, (245, 245, 245), (x - 26, y - 18, 52, 32), border_radius=8)
    if bubble["kind"] == "apple":
        pygame.draw.circle(screen, (230, 50, 60), (x, y), 8)
        pygame.draw.rect(screen, (20, 120, 40), (x - 1, y - 10, 2, 5))
        pygame.draw.circle(screen, (30, 150, 60), (x + 4, y - 10), 3)
    elif bubble["kind"] == "milk":
        pygame.draw.rect(screen, (255, 255, 255), (x - 6, y - 12, 12, 20), border_radius=2)
        pygame.draw.rect(screen, (180, 220, 255), (x - 6, y - 5, 12, 10), border_radius=2)
    if bubble["timer"] <= 0:
        bubble = None


def draw_level_up():
    global level_up_timer
    if level_up_timer > 0:
        surf = big_font.render("LEVEL UP!", True, (255, 235, 235))
        rect = surf.get_rect(center=(WIDTH // 2, 60))
        screen.blit(surf, rect)
        level_up_timer -= 1


def increase_friendship(amount):
    global friendship, level, level_up_timer
    friendship += amount
    if friendship >= MAX_FRIENDSHIP:
        friendship = 0
        level += 1
        level_up_timer = 120


def update_cat(dt):
    global cat_x, cat_dir, cat_state, cat_state_timer
    cat_state_timer -= dt
    if cat_state_timer <= 0:
        if random.random() < 0.5:
            cat_state = "walk"
            cat_state_timer = random.randint(1200, 2400)
        else:
            cat_state = "stop"
            cat_state_timer = random.randint(800, 1600)
    if cat_state == "walk":
        cat_x += cat_dir * cat_speed_walk * dt
        if cat_x < 60:
            cat_x = 60
            cat_dir = 1
        elif cat_x > WIDTH - 60:
            cat_x = WIDTH - 60
            cat_dir = -1


running = True
while running:
    dt = clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            if abs(mx - cat_x) < 45 and abs(my - cat_y + 10) < 40:
                add_heart(cat_x, cat_y - 45)
                increase_friendship(4)
            elif button_apple.collidepoint(mx, my):
                add_heart(cat_x, cat_y - 45)
                show_bubble("apple", cat_x, cat_y, cat_dir)
                increase_friendship(6)
            elif level >= 2 and button_milk.collidepoint(mx, my):
                add_heart(cat_x, cat_y - 45)
                show_bubble("milk", cat_x, cat_y, cat_dir)
                increase_friendship(8)

    update_cat(dt)

    draw_night_background()
    draw_cat_side(int(cat_x), cat_y, cat_dir)
    draw_buttons(level)
    draw_friendship_bar(friendship, level)
    draw_hearts()
    draw_bubble()
    draw_level_up()

    pygame.display.flip()

pygame.quit()
sys.exit()
