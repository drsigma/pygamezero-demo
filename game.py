import random

# Configurações da tela
WIDTH = 1000
HEIGHT = 500
CELL_SIZE = 50

# Labirinto (matriz)
labirinto = [
    [1, 1, 1, 1, 1, 7, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [3, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 2],
    [1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

player_pos = [5, 1]
game_state = "playing"  # estados: "playing", "win", "lose"
enemy_timer = 30
ENEMY_MOVE_DELAY = 30

# Enemies
enemies = [
    {"pos": [1, 2]},
    {"pos": [15, 7]},
    {"pos": [10, 4]}
]
initial_enemy_positions = [{"pos": enemy["pos"][:]} for enemy in enemies]

# Botões para restart e exit
restart_button = Rect((WIDTH//2 - 100, HEIGHT//2 + 60), (200, 50))
exit_button = Rect((WIDTH//2 - 100, HEIGHT//2 + 130), (200, 50))

# Botão mute no canto superior direito
mute_button = Rect((WIDTH - 60, 10), (50, 50))
sound_muted = False
music_started = False

def draw_maze():
    for row in range(len(labirinto)):
        for col in range(len(labirinto[row])):
            cell = labirinto[row][col]
            rect = Rect(col*CELL_SIZE, row*CELL_SIZE, CELL_SIZE, CELL_SIZE)

            if cell == 1:
                # parede com imagem wall.png
                screen.blit("wall", (col*CELL_SIZE, row*CELL_SIZE))
            elif cell == 2:
                # saída verde sólido
                screen.draw.filled_rect(rect, (0,255,0))
            elif cell in (3,6):
                # portais com fundo branco (pode personalizar se quiser)
                screen.draw.filled_rect(rect, (255,255,255))
            elif cell in (4,7):
                screen.draw.filled_rect(rect, (255,255,255))
            else:
                # caminho com background1.png
                screen.blit("background1", (col*CELL_SIZE, row*CELL_SIZE))

def draw_player():
    x = player_pos[0]*CELL_SIZE + CELL_SIZE//2
    y = player_pos[1]*CELL_SIZE + CELL_SIZE//2
    screen.blit("character-a", (x-25, y-25))

def draw_enemies():
    for enemy in enemies:
        x = enemy["pos"][0]*CELL_SIZE + CELL_SIZE//2
        y = enemy["pos"][1]*CELL_SIZE + CELL_SIZE//2
        screen.blit("character-r", (x-25, y-25))

def move_enemies():
    global enemy_timer
    enemy_timer -= 1
    if enemy_timer <= 0:
        for enemy in enemies:
            x, y = enemy["pos"]
            directions = [(0,-1), (0,1), (-1,0), (1,0)]
            random.shuffle(directions)
            for dx, dy in directions:
                nx, ny = x+dx, y+dy
                if 0 <= ny < len(labirinto) and 0 <= nx < len(labirinto[0]) and labirinto[ny][nx] != 1:
                    enemy["pos"] = [nx, ny]
                    break
        enemy_timer = ENEMY_MOVE_DELAY

def check_collision():
    global game_state
    for enemy in enemies:
        if player_pos == enemy["pos"]:
            game_state = "lose"
            music.stop()
            if not sound_muted:
                music.play("gameover")
            break

def draw_menu():
    text = "GAME OVER" if game_state == "lose" else "YOU WIN!"
    screen.draw.text(text, center=(WIDTH//2, HEIGHT//2 - 40), fontsize=80, color="white")
    screen.draw.filled_rect(restart_button, (70, 130, 180))
    screen.draw.filled_rect(exit_button, (180, 70, 70))
    screen.draw.text("Restart", center=restart_button.center, fontsize=36, color="white")
    screen.draw.text("Exit", center=exit_button.center, fontsize=36, color="white")

def draw_mute_button():
    screen.blit("sound", (mute_button.x, mute_button.y))

def draw():
    screen.clear()
    draw_maze()
    if game_state == "playing":
        draw_player()
        draw_enemies()
    else:
        draw_menu()
    draw_mute_button()

def update():
    global music_started
    if not sound_muted and not music_started and game_state == "playing":
        music.play("fundo")
        music_started = True
    if game_state == "playing":
        move_enemies()
        check_collision()

def on_key_down(key):
    global player_pos, game_state, music_started

    if game_state != "playing":
        return

    x, y = player_pos
    new_x, new_y = x, y

    if key == keys.UP and y > 0:
        new_y -= 1
    elif key == keys.DOWN and y < len(labirinto) - 1:
        new_y += 1
    elif key == keys.LEFT and x > 0:
        new_x -= 1
    elif key == keys.RIGHT and x < len(labirinto[0]) - 1:
        new_x += 1

    if labirinto[new_y][new_x] != 1:
        player_pos = [new_x, new_y]

    cell = labirinto[player_pos[1]][player_pos[0]]
    if cell == 3:
        player_pos = [19, 2]
    elif cell == 6:
        player_pos = [0, 2]
    elif cell == 7:
        player_pos = [5, 9]
    elif cell == 4:
        player_pos = [5, 0]
    elif cell == 2:
        game_state = "win"
        music.stop()
        if not sound_muted:
            music.play("gameover")

def on_mouse_down(pos):
    global game_state, player_pos, enemies, music_started, sound_muted

    if mute_button.collidepoint(pos):
        sound_muted = not sound_muted
        if sound_muted:
            music.stop()
        else:
            if game_state == "playing":
                music.play("fundo")
                music_started = True
            elif game_state in ["win", "lose"]:
                music.play("gameover")
        return

    if game_state in ["win", "lose"]:
        if restart_button.collidepoint(pos):
            player_pos[:] = [5, 1]
            for i, enemy in enumerate(enemies):
                enemy["pos"] = initial_enemy_positions[i]["pos"][:]
            game_state = "playing"
            music_started = False
            if not sound_muted:
                music.play("fundo")
        elif exit_button.collidepoint(pos):
            exit()
