# Author: Anora Dennis
# Date: June 17 2024
# Purpose: To create a program which allows a user to play a game of pong with either an another player or a computer.

# Import libraries 
import pgzrun
import pygame
import random

# Open a window on the screen
WIDTH = 900
HEIGHT = 600

# Define some colours 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GRAY = (200, 200, 200)

# Initliaze the fonts 
pygame.font.init()
# Create a font object with the default system font and a size of 40
font = pygame.font.SysFont(None, 40)
# Create another font object with the default system font and a size of 20, to be used for buttons
button_font = pygame.font.SysFont(None, 20)

# Set the radio button variables if they are chosen or not
player_vs_player_selected = True 
player_vs_computer_selected = False
easy_selected = True
medium_selected = False
hard_selected = False
show_radio_buttons = True

# Set the welcome message and win message to be not displayed and have nothing in the string
welcome_message = ""
welcome_message_displayed = False
win_message = ""
show_win_message = False
show_start_message = False


def draw_radio_button(text, pos, selected):
    # Determine the color of the circle based on whether the radio button is selected
    circle_color = WHITE if selected else WHITE
    # Draw the circle for the radio button 
    pygame.draw.circle(screen.surface, circle_color, pos, 10, 0 if selected else 2)
    # Render the text to be next to the appropiate radio button with the colour red 
    text_surface = font.render(text, True, RED)
    # Draw the text surface on the screen next to the radio button
    screen.surface.blit(text_surface, (pos[0] + 20, pos[1] - 10))
    

def check_click(pos, mouse_pos):
    # Calculate the distance between the center of the radio button and the mouse click position
    dx = pos[0] - mouse_pos[0]
    dy = pos[1] - mouse_pos[1]
    distance = (dx**2 + dy**2) **0.5
    return distance <= 10

# Draw the pongs of the game (2 for the hard level)
alien = Actor('pong')
alien.topleft = (1, 10)

alien2 = Actor('pong')
alien2.topleft = (850, 10)

# Make the new height and width so that the pongs will become smaller  
newWidth=alien.width*.06
newHeight=alien.height*.06

# Resize the pongs to the new height and width
alien._surf = pygame.transform.scale(alien._surf, (newWidth, newHeight))
alien._update_pos()

alien2._surf = pygame.transform.scale(alien2._surf, (newWidth, newHeight))
alien2._update_pos()

# The paddles
line_p1 = Actor('line')
line_p1.topleft = (50,0)

line_p2 = Actor('line')
line_p2.topleft = (850,0)

# Initialize an empty list to store the middle lines
middle_lines = []
# Define positions where the middle lines should be placed
middle_positions = [(450,0), (450, 150), (450, 300), (450, 450)]

# Loop through each position in middle_positions
for pos in middle_positions:
    line = Actor('line')
    line.topleft = pos
    line._surf = pygame.transform.scale(line._surf, (line.width//2, line.height))
    middle_lines.append(line)

# Make two obstacles 
obstacle1 = Actor('obstacle')
obstacle2 = Actor('obstacle')

# Make new size for the obstacles 
newHeightObstacle = obstacle1.height*.1
newWidthObstacle = obstacle1.width*.1

# Update it 
obstacle1._surf = pygame.transform.scale(obstacle1._surf, (newWidthObstacle, newHeightObstacle))
obstacle1._update_pos()

obstacle2._surf = pygame.transform.scale(obstacle2._surf, (newWidthObstacle, newHeightObstacle))
obstacle2._update_pos()

# Make the obsatcles visibile to false 
obstacle1_visible = False
obstacle2_visible = False

# Randomly place obstacles within the screen, ensuring it's not too close to the edges
def place_obstacles():
    obstacle1.pos = (random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50))
    obstacle2.pos = (random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50))

place_obstacles()

# Set the initial timer to 0 
obstacle1_timer = 0
obstacle2_timer = 0


# Define all global variables 
dy = 6
dx = 6
dy2 = 6
dx2 = 6
dy_line = 6
dy_line1 = -dy_line 
move_down = False
move_up = False
move_down1 = False
move_up1 = False
player1_score = 0
player2_score = 0
pong_moving = False 
speed1 = 6
speed2 = 7

# If the pong is not moving do all of the following
if not pong_moving:
  dx = 0 
  dy = 0
  dx2 = 0 
  dy2 = 0
  alien.topleft = 450, 250
  alien2.topleft = 450, 350
    
# Define a border inside the screen for the actual game 
border = Rect((0, 0), (900, 549))

# Everything that needs to be drawn on the screen
def draw():
    # Call needed global variables 
    global show_radio_buttons,player_vs_computer_selected,player_vs_player_selected,hard_selected,medium_selected,easy_selected, player1_score, player2_score, dy_line1, show_start_message
    screen.clear()
    screen.draw.rect(border, "white")
    
    # Draw paddles 
    line_p1.draw()
    line_p2.draw()
    # Draw radio buttons and everything else only if you are in home page 
    if show_radio_buttons:     
        draw_radio_button("Player vs Player", (200, 100), player_vs_player_selected)
        draw_radio_button("Player vs Computer", (500, 100), player_vs_computer_selected)
        draw_radio_button("Easy", (250, 300), easy_selected)
        draw_radio_button("Medium", (450, 300), medium_selected)
        draw_radio_button("Hard", (700, 300), hard_selected)
        # Draw middle lines 
        for line in middle_lines:
           line.draw()
            # Draw the enter button 
        draw_enter_button()
        # If not in the home page draw everything else 
    if not show_radio_buttons: 
        # Draw the pongs
        alien.draw()
        # Draw buttons and middle lines
        for line in middle_lines:
               line.draw()
        draw_home_button()
        draw_play_button()
        # If in medium draw the obstacles 
        if medium_selected:
            obstacle1.draw()
            obstacle2.draw()
            # If in hard draw the the second pong 
        if hard_selected:
            alien2.draw()
        # Draw the scores 
    screen.draw.text(f"{player1_score}", (500, 20), color="white", fontsize = 60)
    screen.draw.text(f"{player2_score}", (400, 20), color="white", fontsize = 60)

        # Draw the win message when needed with these attributes 
    if show_win_message:
         screen.draw.text(win_message, (350, 200), color="red", fontsize=50)
        
        # Draw the welcome message when needed with these attributes 
    if welcome_message_displayed:
         screen.draw.text(welcome_message, (250, 200), color="white", fontsize=25)

        # Draw the win message when needed with these attributes 
    if show_start_message:
         screen.draw.text("Click anywhere start the pong!", (200, 200), color="red", fontsize=50)

ai_correct_moves = 0
ai_total_moves = 0
def update():
    # Call needed global variables
    global dy, dx, dx2, dy2, dy_line, move_down, move_up1,  move_down1, move_up, pong_moving, player1_score, player2_score,show_radio_buttons,player_vs_computer_selected,player_vs_player_selected,hard_selected,medium_selected,easy_selected, player1_score, player2_score, dy_line1, show_play_button, show_home_button, speed1, speed2, obstacle1_timer, obstacle2_timer, obstacle1_visible, obstacle2_visible, show_win_message, win_message, show_start_message,ai_correct_moves, ai_total_moves

        # Do the followiing when one of the players wins 
    if player1_score == 5 or player2_score == 5:
        accuracy = ai_correct_moves / ai_total_moves * 100 if ai_total_moves > 0 else 0
        print(f"AI Tracking Accuracy: {accuracy:.2f}%")
        show_start_message = False 
        show_win_message = True 
        show_home_button = True 
        show_play_button = True
        # Draw the win message on the screen depending on who won
        if player2_score == 5 and player_vs_player_selected:
            win_message = "Player 1 wins!"
        elif player2_score == 5 and player_vs_computer_selected:
            win_message = "You win!"
        elif player1_score == 5 and player_vs_player_selected:
            win_message = "Player 2 wins!"
        elif player1_score == 5 and player_vs_computer_selected:
            win_message = "Computer wins!"
        return

        # If in the home page then do this:
    if show_radio_buttons:
        # Depending on the radio buttons selected do the following
            if pygame.mouse.get_pressed()[0]:
                    if check_click((200,100), pygame.mouse.get_pos()):
                        player_vs_player_selected = True 
                        player_vs_computer_selected = False
                    elif check_click((500,100), pygame.mouse.get_pos()):
                        player_vs_computer_selected = True
                        player_vs_player_selected = False
                    elif check_click((250,300), pygame.mouse.get_pos()):
                        easy_selected = True 
                        medium_selected = False
                        hard_selected = False
                    elif check_click((450,300), pygame.mouse.get_pos()):
                        easy_selected = False 
                        medium_selected = True
                        hard_selected = False
                    elif check_click((700,300), pygame.mouse.get_pos()):
                        easy_selected = False 
                        medium_selected = False
                        hard_selected = True

            # Randomly move the paddles up and down in the home page for nice GUI
            line_p1.y += speed1
            line_p2.y -= speed2

            if line_p1.y < 0 or line_p1.y > 510:
                speed1 *= -1 
                  
            if line_p2.y < 0 or line_p2.y > 510:
                speed2 *= -1 
              
    
    else:
        # The code of the actual game 

        # Make sure the paddle is within the range no matter what 
        if move_down1 and line_p1.bottom < 547:
            line_p1.top += 6
        if move_up1 and line_p1.top > 0:
            line_p1.top -= 6

        # Set the obstacle timers if medium is selected 
        if medium_selected:
            obstacle1_timer -= 1
            obstacle2_timer -= 1

            # The code of the obstacles to randomly appear and reaper every 3-5 seconds 
            if obstacle1_timer <= 0:
                obstacle1_visible = not obstacle1_visible
                if obstacle1_visible:
                    place_obstacles()
                obstacle1_timer = random.randint(180, 300)

            # Same code of obstcale number 2 
            if obstacle2_timer <= 0:
                obstacle2_visible = not obstacle2_visible
                if obstacle2_visible:
                    place_obstacles()
                obstacle2_timer = random.randint(180, 300)

            # If the pong collides with the obstacles then change directions 
            if alien.colliderect(obstacle1) or alien.colliderect(obstacle2):
                dx = -dx
                dy = -dy

                # If in hard draw the second pong and mske it randomly move  within border 
        if hard_selected:
            alien2.left += dx2
            # If it hits the paddle change the direction
            if alien2.colliderect(line_p2):
                dx2 = -dx2
                # If not add points 
            elif alien2.right >= WIDTH:
                pong_moving = False
                player2_score += 1
                
                # Make sure the pongs stop
                dx2 = 0
                dy2 = 0
                dx = 0
                dy = 0
                alien2.topleft = 450, 350 
                alien.topleft = 450, 250 
                show_start_message = True 
                # Do the same with if it hits the other paddle 
            if alien2.colliderect(line_p1):
                dx2 = -dx2
            elif alien2.right <= 0:
                pong_moving = False
                player1_score += 1
                
                dx2 = 0
                dy2 = 0
                dx = 0
                dy = 0
                alien2.topleft = 450, 350
                alien.topleft = 450, 250 
                show_start_message = True 
            # Have the y value be consistent and within border
            alien2.top += dy2
            if alien2.bottom > 547:
                dy2 = -dy2
            if alien2.top < 0:
                dy2 = -dy2

            # The computer logic:
        if player_vs_computer_selected:
            ai_total_moves += 1  # Always increment on every decision

            # Determine what the correct direction would be
            if alien.centery > line_p2.centery:
                correct_direction = "down"
            elif alien.centery < line_p2.centery:
                correct_direction = "up"
            else:
                correct_direction = "none"

            # Now move the paddle based on difficulty
            actual_direction = None

            if easy_selected:
                mynumber = random.randrange(0, 4, 2)
                if alien.top > line_p2.top:
                    line_p2.top += mynumber
                    actual_direction = "down"
                elif alien.bottom < line_p2.bottom:
                    line_p2.top -= mynumber
                    actual_direction = "up"

            elif medium_selected:
                mynumber = random.randrange(0, 10, 2)
                if alien.top > line_p2.top:
                    line_p2.top += mynumber
                    actual_direction = "down"
                elif alien.bottom < line_p2.bottom:
                    line_p2.top -= mynumber
                    actual_direction = "up"

            elif hard_selected:
                if alien.top > line_p2.top + line_p2.height // 2:
                    line_p2.top += 8
                    actual_direction = "down"
                elif alien.bottom < line_p2.bottom + line_p2.height // 2:
                    line_p2.top -= 8
                    actual_direction = "up"

            # Check if the actual move was in the correct direction
            if actual_direction == correct_direction:
                ai_correct_moves += 1



            
        elif player_vs_player_selected:
            # If its player vs player then simply follow the same logic as the other paddle 
            if move_down and line_p2.bottom < 547:
                line_p2.top += 6
            if move_up and line_p2.top > 0:
                line_p2.top -= 6

            # The code of the pong moving 
        alien.left += dx
        # If it hits the paddle change the direction
        if alien.colliderect(line_p2):
            dx = -dx
        elif alien.right >= WIDTH:
            pong_moving = False
            player2_score += 1
            
            dx = 0
            dy = 0
            dx2 = 0
            dy2 = 0
            alien.topleft = 450, 250
            alien2.topleft = 450, 350
            show_start_message = True 
    # If it hits the other paddle change direction 
        if alien.colliderect(line_p1):
            dx = -dx
        elif alien.right <= 0:
            pong_moving = False
            player1_score += 1 
            dx = 0
            dy = 0
            dx2 = 0
            dy2 = 0
            alien.topleft = 450, 250
            alien2.topleft = 450, 350
            show_start_message = True
        # If either of the hits make the pong go off border then reset to the middle 
        alien.top += dy
        # The up and down movements of the pong 
        if alien.bottom > 547:
            dy = -dy
        if alien.top < 0:
            dy = -dy
   
        
        
def on_mouse_down(pos):
    global dy, dx, pong_moving, dx2, dy2, welcome_message_displayed, show_start_message
    # If the user clicks on the screen then make the pong move according to the level 
    if border.collidepoint(pos) and not show_home_button:
        if not pong_moving and not show_radio_buttons:
            if easy_selected:
                dx = 3
                dy = 3
            elif medium_selected:
                dx = 6
                dy = 6
            elif hard_selected:
                dx = 8
                dy = 8
                dx2 = -6
                dy2 = 6
            dx = random.choice([-dx, dy])
            dy = random.choice([-dx, dy])
            if dx == -dx:
                dx2 = dx2
            if dx == dx:
                dx2 = -dx2

            # Set pong moving to true 
            pong_moving = True
            if pong_moving :
                show_start_message = False
#when the mouse is released
def on_mouse_up(pos):
    global show_home_button, show_enter_button, show_radio_buttons, pong_moving, dx, dy, show_play_button, player2_score, player1_score, show_win_message, welcome_message_displayed, welcome_message
    if show_home_button:
        # If home button is pressed then go back to home and make sure to reset the scores so that when the user returns it is not as the same before 
        if home_button.collidepoint(pos):
            show_home_button = False
            show_play_button = False 
            show_radio_buttons = True
            player2_score = 0 
            player1_score = 0
            show_win_message = False
            # Play again function is put here when they press the play again button
        if play_button.collidepoint(pos):
            show_radio_buttons = False
            show_home_button = False
            show_play_button = False 
            # Set game score to equal again 
            player2_score = 0 
            player1_score = 0 
            show_win_message = False 
            # When enteresing the game set the welcome message to true 
    if enter_button.collidepoint(pos):
        show_radio_buttons = False
        show_home_button = False
        show_play_button = False 
        welcome_message_displayed = True 
        # If the game ended then make sure that the welcome message doesnt pop up again 
        if player1_score == 5 or player2_score == 5:
            welcome_message_displayed = False 

        # Draw welcome button depedning on the level
        if hard_selected:
            welcome_message = "Welcome!\nPlayer 2 controls its paddle with the up and down arrow.\n Player 1 controls its paddle with the W and S key.\nThere will be two pongs in this level!\nFirst to 5 points win!\nClick anywhere on the screen to start the game!"
        if medium_selected:
            welcome_message = "Welcome!\nPlayer 2 controls its paddle with the up and down arrow.\nPlayer 2 controls its paddle with the W and S key.\nThere will be two obstacles in this level,\nwhich will change the direction of the pong!\nFirst to 5 points win!\nClick anywhere on the screen to start the game!"
        if easy_selected:
            welcome_message = "Welcome!\nPlayer 1 controls its paddle with the up and down arrow.\nPlayer 2 controls its paddle with the W and S key.\nFirst to 5 points win!\nClick anywhere on the screen to start the game!"
    if pong_moving:
        welcome_message_displayed = False
        
   
# The keys that are pressed should do this: 

def on_key_down(key):
    global move_down, move_up,  move_down1, move_up1
    if key == keys.DOWN:
        move_down = True 
    if key == keys.UP:
        move_up = True

    if key == keys.S:
        move_down1 = True 
    if key == keys.W:
        move_up1 = True

def on_key_up(key):
    global move_down, move_up,  move_down1, move_up1
    if key == keys.DOWN:
        move_down = False
    if key == keys.UP:
        move_up = False
        
    if key == keys.S:
        move_down1 = False
    if key == keys.W:
        move_up1 = False


#Globals
show_home_button = False

#set the location of the button & the default background to blue
home_button = Rect((20, 560), (200, 20))
home_buttonbg = 'white'

def draw_home_button():
    global show_home_button
    if show_home_button:
        #draw the rectangle
        screen.draw.filled_rect(home_button, home_buttonbg)
        #align the center of the text with the center of the rectangle
        screen.draw.text("Home", center=home_button.center, color="red")


# Globals
show_enter_button = True

#set the location of the button & the default background to white
enter_button = Rect((400, 400), (100, 40))
enter_buttonbg = 'white'

def draw_enter_button():
    global show_enter_button
    if show_enter_button:
        #draw the rectangle
        screen.draw.filled_rect(enter_button, enter_buttonbg)
        #align the center of the text with the center of the rectangle
        screen.draw.text("Enter Game", center=enter_button.center, color="red")



show_play_button = False
#set the location of the button & the default background to blue
play_button = Rect((600, 560), (200, 20))
play_buttonbg = 'white'

def draw_play_button():
    global show_play_button
    if show_play_button:
        #draw the rectangle
        screen.draw.filled_rect(play_button, play_buttonbg)
        #align the center of the text with the center of the rectangle
        screen.draw.text("Play Again", center=play_button.center, color="red")

  
    
#start the program *** ESSENTIAL ***
pgzrun.go()

