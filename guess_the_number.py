"""
A twist on the guess_the_number game.
Here we have the computer guess the mystery number.
"""

def get_secret_number() -> int:
    """establish bounds"""
    print("What is the maximum number in our game?")
    while True:
        try:
            maximum = int(input("Max: "))
            if maximum > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a valid integer.")

    print(f"\nThink of a number between 1 and {maximum} for the computer to guess.")

    return maximum

def machine_guess(lower_bound: int, upper_bound: int) -> int:
    """cpu guess"""
    guess = (lower_bound + upper_bound) // 2
    return guess

def main():
    """Main loop"""
    maximum = get_secret_number()
    lower_bound, upper_bound = 1, maximum
    guess_count = 0

    while lower_bound <= upper_bound:
        guess_count += 1
        if guess_count == 1:
            count = "1st"
        elif guess_count == 2:
            count = "2nd"
        elif guess_count == 3:
            count = "3rd"
        else:
            count = str(guess_count) + "th"

        guess = machine_guess(lower_bound, upper_bound)

        print(f"Computer's {count} guess is: {guess}.")
        print("Is the guess too low(l), high(h) or correct(c)?")

        result = input("l, h, c > ").lower()
        while result not in ['l', 'h', 'c']:
            result = input("Please enter l, h, c or q to quit> ").lower()

        if result == "q":
            break
        if result == "l":
            lower_bound = guess + 1
        elif result == "h":
            upper_bound = guess - 1
        elif result == "c":
            print(f"The computer found it in {guess_count} tries. The number was {guess}.")
            return

    print("The responses given were inconsistent. Unable to guess the number.")

if __name__ == "__main__":
    main()

# EOF
