"""
loop demo from Automate the Boring Stuff
"""
# Get name input
# Get pw input
# Print response

def get_input(prompt: str, error_msg: str) -> str:
    """
    Prompts user for input and ensures it is not empty.

    :param prompt: Text to display to the user.
    :param error_msg: Text to display if input is empty.
    :return: The validated user input.
    :rtype: str
    """
    while True:
        print(prompt)
        response = input(">")
        if not response:
            print(error_msg)
            continue
        return response

def main():
    """ Main program code"""
    username = get_input("Please enter user name:", "Please use at least one letter character.")
    password_ = get_input("Please enter password:", "Please use at least one letter.")
    print(f"Your username is: {username},"
          f"\nyour password is: {password_}.")

if __name__ == "__main__":
    main()
# EOF
