import pygame

from character import Character
from boat import Boat
from puzzle_rule import Puzzle_rule
from timer import Timer

pygame.init()
pygame.mixer.init()

WIDTH = 1000
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zombie Evacuation: Last Hope")

clock = pygame.time.Clock()

background = pygame.image.load("assets/images/background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Sounds
click_sound = pygame.mixer.Sound("assets/sounds/click.mp3")
warning_sound = pygame.mixer.Sound("assets/sounds/warning.mp3")
win_sound = pygame.mixer.Sound("assets/sounds/win.mp3")
lose_sound = pygame.mixer.Sound("assets/sounds/lose.mp3")

pygame.mixer.music.load("assets/sounds/menu_music.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

# Characters
civilian = Character("Civilian", "assets/images/civilian.png", 80, 290)
zombie = Character("Zombie", "assets/images/zombie_patient.png", 10, 290)
soldier = Character("Soldier", "assets/images/soldier.png", 60, 420)
doctor = Character("Doctor", "assets/images/doctor.png", 100, 280)
food_supply = Character("Food Supply", "assets/images/food_supply.png", 30, 210)
medicine_kit = Character("Medicine Kit", "assets/images/medicine_kit.png", 145, 260)

characters = [
    soldier,
    doctor,
    civilian,
    zombie,
    food_supply,
    medicine_kit
]

puzzle_rule = Puzzle_rule(characters)
boat = Boat("assets/images/boat.png")
timer = Timer(60)

running = True
game_over = False
game_win = False
game_pause = False
game_message = ""

warning_message = ""
warning_timer = 0
warning_played = False

game_state = "menu"
current_level = 1
level_time = 60
level_speed = 4


def draw_text(text, size, color, x, y):
    font = pygame.font.SysFont(None, size)
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def check_win(characters):
    for character in characters:
        if character.side != "right":
            return False
    return True


def reset_game():
    global boat, timer
    global game_over, game_win, game_pause, game_message
    global warning_message, warning_timer, warning_played

    soldier.move_to(60, 420)
    doctor.move_to(100, 280)
    civilian.move_to(80, 290)
    zombie.move_to(10, 290)
    food_supply.move_to(30, 210)
    medicine_kit.move_to(145, 260)

    for character in characters:
        character.side = "left"
        character.selected = False

    boat = Boat("assets/images/boat.png")
    boat.speed = level_speed

    timer = Timer(level_time)

    game_over = False
    game_win = False
    game_pause = False
    game_message = ""

    warning_message = ""
    warning_timer = 0
    warning_played = False


def set_level(level):
    global current_level, level_time, level_speed, game_state

    current_level = level

    if level == 1:
        level_time = 60
        level_speed = 4

    elif level == 2:
        level_time = 45
        level_speed = 5

    elif level == 3:
        level_time = 30
        level_speed = 6

    reset_game()
    game_state = "game"


while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_state == "menu":

                if event.key == pygame.K_1:
                    click_sound.play()
                    set_level(1)

                elif event.key == pygame.K_2:
                    click_sound.play()
                    game_state = "instructions"

                elif event.key == pygame.K_3:
                    click_sound.play()
                    game_state = "level_select"

                elif event.key == pygame.K_ESCAPE:
                    running = False

            elif game_state == "instructions":

                if event.key == pygame.K_RETURN:
                    click_sound.play()
                    game_state = "menu"

            elif game_state == "level_select":

                if event.key == pygame.K_1:
                    click_sound.play()
                    set_level(1)

                elif event.key == pygame.K_2:
                    click_sound.play()
                    set_level(2)

                elif event.key == pygame.K_3:
                    click_sound.play()
                    set_level(3)

                elif event.key == pygame.K_RETURN:
                    click_sound.play()
                    game_state = "menu"

            elif game_state == "game":

                if event.key == pygame.K_p and not game_over and not game_win:
                    click_sound.play()
                    game_pause = not game_pause

                if event.key == pygame.K_r:

                    if game_over or game_win:
                        click_sound.play()
                        reset_game()

                if event.key == pygame.K_ESCAPE:
                    click_sound.play()
                    game_state = "menu"

                if event.key == pygame.K_SPACE and not game_over and not game_win and not game_pause:

                    if len(boat.passengers) > 0 and boat.has_soldier():

                        boat.move()

                        rule_result = puzzle_rule.check_rules()

                        if rule_result is not None:
                            game_over = True
                            game_message = rule_result
                            lose_sound.play()

                    else:
                        warning_message = "Boat cannot move! Soldier is required."
                        warning_timer = 120
                        warning_sound.play()

        if game_state == "game":

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over and not game_win and not game_pause:

                mouse_pos = pygame.mouse.get_pos()

                if boat.is_clicked(mouse_pos):

                    selected_character = None

                    for character in characters:
                        if character.selected:
                            selected_character = character
                            break

                    if selected_character is not None and selected_character.side != "boat":
                        boat.add_passenger(selected_character)
                        click_sound.play()

                    elif selected_character is None:

                        boat.unload_passenger()
                        click_sound.play()

                        rule_result = puzzle_rule.check_rules()

                        if rule_result is not None:
                            game_over = True
                            game_message = rule_result
                            lose_sound.play()

                        elif check_win(characters):
                            game_win = True
                            game_message = "All survivors and supplies have reached the Safe Zone!"
                            win_sound.play()

                else:
                    clicked_character = None
                    shortest_distance = 999999

                    for character in characters:

                        if character.side == "boat":
                            continue

                        if character.is_clicked(mouse_pos):

                            dx = mouse_pos[0] - character.rect.centerx
                            dy = mouse_pos[1] - character.rect.centery
                            distance = (dx * dx) + (dy * dy)

                            if distance < shortest_distance:
                                shortest_distance = distance
                                clicked_character = character

                    if clicked_character is not None:

                        for c in characters:
                            c.selected = False

                        clicked_character.selected = True
                        click_sound.play()

    # MENU SCREEN
    if game_state == "menu":

        screen.fill((10, 10, 10))

        draw_text("ZOMBIE EVACUATION", 70, (0, 255, 0), 240, 120)
        draw_text("LAST HOPE", 55, (255, 255, 255), 385, 185)

        draw_text("1. Start Game", 40, (255, 255, 0), 400, 290)
        draw_text("2. Instructions", 40, (255, 255, 0), 400, 340)
        draw_text("3. Select Level", 40, (255, 255, 0), 400, 390)
        draw_text("ESC. Exit", 35, (255, 255, 255), 425, 460)

    # INSTRUCTIONS SCREEN
    elif game_state == "instructions":

        screen.fill((20, 20, 20))

        draw_text("HOW TO PLAY", 60, (0, 255, 0), 350, 60)

        draw_text("- Click a character to select.", 32, (255, 255, 255), 220, 150)
        draw_text("- Click the boat to load or unload passengers.", 32, (255, 255, 255), 220, 190)
        draw_text("- Press SPACE to move the boat.", 32, (255, 255, 255), 220, 230)
        draw_text("- Press P to pause or resume the game.", 32, (255, 255, 255), 220, 270)
        draw_text("- Boat can carry maximum 2 entities.", 32, (255, 255, 255), 220, 310)
        draw_text("- Soldier must be on boat to move it.", 32, (255, 255, 255), 220, 350)
        draw_text("- Zombie cannot stay with Civilian alone.", 32, (255, 255, 255), 220, 390)
        draw_text("- Doctor can cure the Zombie Patient.", 32, (255, 255, 255), 220, 430)
        draw_text("- Rescue everyone before time runs out.", 32, (255, 255, 255), 220, 470)

        draw_text("Press ENTER to return to Menu", 32, (255, 255, 0), 300, 540)

    # LEVEL SELECT SCREEN
    elif game_state == "level_select":

        screen.fill((15, 15, 15))

        draw_text("SELECT LEVEL", 60, (0, 255, 0), 345, 80)

        draw_text("1. Level 1 - Easy     60 Seconds", 38, (255, 255, 255), 280, 190)
        draw_text("2. Level 2 - Medium   45 Seconds", 38, (255, 255, 255), 280, 260)
        draw_text("3. Level 3 - Hard     30 Seconds", 38, (255, 255, 255), 280, 330)

        draw_text("Press ENTER to return to Menu", 32, (255, 255, 0), 310, 470)

    # GAME SCREEN
    elif game_state == "game":

        if not game_over and not game_win and not game_pause:
            boat.update()
            timer.update()

            if timer.time_left == 10 and not warning_played:
                warning_sound.play()
                warning_played = True

            if timer.is_time_up():
                game_over = True
                game_message = "Time is up! The Zombie has attacked the survivors!"
                lose_sound.play()

        screen.blit(background, (0, 0))

        boat.draw(screen)

        for character in characters:
            character.draw(screen)

        timer.draw(screen)

        draw_text(f"Level {current_level}", 35, (255, 255, 255), 830, 30)
        draw_text("ESC: Menu", 28, (255, 255, 255), 830, 65)
        draw_text("P: Pause", 28, (255, 255, 255), 830, 95)

        if timer.time_left <= 10 and not game_over and not game_win and not game_pause:
            draw_text("WARNING! Zombie is getting stronger!", 36, (255, 0, 0), 280, 60)

        if warning_timer > 0 and not game_over and not game_win and not game_pause:
            draw_text(warning_message, 32, (255, 255, 0), 300, 100)
            warning_timer -= 1

        if game_pause and not game_over and not game_win:
            draw_text("GAME PAUSED", 70, (255, 255, 0), 300, 230)
            draw_text("Press P to Resume", 40, (255, 255, 255), 320, 320)

        if game_over:

            draw_text("MISSION FAILED", 60, (255, 0, 0), 330, 230)
            draw_text(game_message, 34, (255, 255, 255), 220, 300)
            draw_text("Press R to Restart", 30, (255, 255, 0), 370, 350)

        if game_win:

            draw_text("MISSION COMPLETE", 60, (0, 255, 0), 280, 230)
            draw_text(game_message, 34, (255, 255, 255), 180, 300)
            draw_text("Press R to Play Again", 30, (255, 255, 0), 360, 350)

    pygame.display.flip()

pygame.quit()