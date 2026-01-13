"""
Working with lists and a loop
Planning a dinner at a restaurant
"""

def invite_list(how_many: int) -> list[str]:
    """Collects names of guests from user input."""
    invitees = []
    print("Who would you like to invite?")
    for i in range(1, how_many + 1):
        guest = input(f"Guest {i}: ")
        invitees.append(guest)
    return invitees

def send_invitations(invited_list: list[str]) -> None:
    """Prints an invitation message for each guest."""
    for invitee in invited_list:
        print(f"Hi {invitee}, would you like to join me for dinner?")

if __name__ == "__main__":
    print("Let's plan dinner at a local restaurant.")
    while True:
        try:
            number_of_guests = input("Please enter up to 5 people or we will never get a table.\n"
                                     "How many guests are there?: ")
            guests = int(number_of_guests)
            if 1 <= guests <= 5:
                break
            print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    invitees = invite_list(guests)

    send_invitations(invitees)
