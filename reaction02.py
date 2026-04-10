# Import necessary libraries for GPIO control, time operations, and random number generation
from gpiozero import LED, Button
from time import sleep, time
from random import uniform

# -------------------------- Hardware Configuration --------------------------
# Define GPIO pins for LED and buttons (match the circuit wiring)
led = LED(4)                # LED connected to GPIO pin 4
left_button = Button(14)    # Left player button connected to GPIO pin 14
right_button = Button(15)   # Right player button connected to GPIO pin 15

# -------------------------- Game Score Initialization -----------------------
# Initialize scores for two players, starting at 0
left_score = 0
right_score = 0

# -------------------------- Game Core Functions -----------------------------
def reset_game():
    """Reset the LED and prepare for the next round"""
    print("\n--- Next Round Starting ---")
    print(f"Current Score: {left_name} {left_score} | {right_name} {right_score}")
    # Turn on LED to indicate game preparation
    led.on()
    # Random delay between 5-10 seconds to increase game difficulty
    sleep(uniform(5, 10))
    # Turn off LED, start the reaction test
    led.off()
    print("LED OFF! Press your button NOW!")

def declare_winner(button):
    """Determine the winner, update the score, and restart the game"""
    global left_score, right_score
    # Check which button was pressed and update the score
    if button.pin.number == 14:
        left_score += 1
        print(f"\n{left_name} WINS THIS ROUND!")
    else:
        right_score += 1
        print(f"\n{right_name} WINS THIS ROUND!")
    
    # Display the latest total scores
    print(f"Total Score: {left_name} {left_score} | {right_name} {right_score}")
    # Restart the game automatically for the next round
    reset_game()

# -------------------------- Game Startup ------------------------------------
# Get player names from user input
left_name = input("Enter Left Player Name: ")
right_name = input("Enter Right Player Name: ")

# Print game welcome message and initial score
print("\n===== Reaction Game Started =====")
print(f"Players: {left_name} VS {right_name}")
print(f"Initial Score: {left_name} 0 | {right_name} 0")

# Bind button press events to the winner function
left_button.when_pressed = declare_winner
right_button.when_pressed = declare_winner

# Start the first round of the game
reset_game()
