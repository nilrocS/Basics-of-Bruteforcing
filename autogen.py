import random
import time
import itertools

def password_creator(password_length, psw):
    return ''.join(random.choices(psw, k=password_length))

while True:
    try:
        # Get user inputs
        password_length = int(input("\nEnter the length of your password: "))
        print(f"\033[03m\033[33mSet the password length to {password_length}\033[00m")

        number = int(input("How many passwords do you want to generate? : "))
        print("\n\033[33mWhat should your password contain? \033[00m")

        while True:
            try:
                decision = int(input("1. ONLY WORDS \n2. ONLY NUMBERS \n3. BOTH ALPHANUMERIC PASSWORD: "))
                if decision in [1, 2, 3]:
                    break
                print("\033[31mInvalid option! Please enter 1, 2, or 3.\033[00m")
            except ValueError:
                print("\033[31mInvalid input! Please enter a number.\033[00m")

        print("\n\033[32m\033[03mCreating passwords...\n")
        password_list = []

        # Define character sets based on user choice
        if decision == 1:
            psw = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            print("\033[33mSet the password type to [ONLY WORDS]\033[00m")
        elif decision == 2:
            psw = '0123456789'
            print("\n\033[33mSet the password type to [ONLY NUMBERS]\n\033[00m")
        else:
            psw = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            print("\n\033[33mSet the password type to [BOTH NUMBERS AND LETTERS]\n\033[00m")

        # Generate passwords
        for i in range(number):
            generated_password = password_creator(password_length, psw)
            password_list.append(generated_password)
            print(f"{i + 1}. {generated_password}")
            time.sleep(0.05)

        # Select a password
        while True:
            try:
                selected_index = int(input(f"\nPlease select a password (1 - {number}): "))
                if 1 <= selected_index <= number:
                    selected_password = password_list[selected_index - 1]
                    print(f"\033[33mYour password is set to {selected_password} ✅\033[00m")
                    break
                print("\033[31mInvalid selection! Try again.\033[00m")
            except ValueError:
                print("\033[31mInvalid input! Please enter a number.\033[00m")

        # Ask if the user wants to crack the password
        crack_choice = input("\nDo you want to crack it? [Yes '1' / No '2']: ")

        if crack_choice == "1":
            if selected_password.isdigit():  # Can only crack numeric passwords
                print("\033[33mStarting brute-force cracking...\033[00m")
                start_time = time.time()
                for attempt in range(10**password_length):
                    if attempt %4 ==0:
                        print(attempt)
                    if str(attempt).zfill(password_length) == selected_password:
                        print(f"\033[32mPassword cracked: {attempt} ✅\033[00m")
                        break
                end_time = time.time()
                print(f"Executed in {end_time - start_time:.2f} seconds")
           # else:
            #    print("\033[31mPassword is not numeric! Brute-force not possible.\033[00m")

            elif selected_password.isalpha():
                print("\033[33mStarting brute-force cracking...\033[00m")
                start_time = time.time()
                for cnt,combo in enumerate(itertools.product(psw, repeat = password_length), start = 1):
                    guess = "".join(combo)
                    if cnt % (password_length)*8**(password_length)==0:
                        print(guess)
                    if guess == selected_password:
                        print(f"\033[32mPassword cracked: {guess} ✅\033[00m")
                        break
                end_time = time.time()
                print(f"Executed in {end_time - start_time:.2f} seconds")

            else :
                print("\033[33mStarting brute-force cracking...\033[00m")
                start_time = time.time()
                for cnt,combo in enumerate(itertools.product(psw, repeat = password_length), start = 1):
                    guess = "".join(combo)
                    if cnt %(password_length)*2**36**(password_length) == 0:
                        print(guess)
                    if guess.zfill(password_length) == selected_password:
                        print(f"\033[32mPassword cracked: {guess} ✅\033[00m")
                        break
                end_time = time.time()


        else:
            print("\033[32mCracking sequence terminated!\033[00m")

        # Ask if the user wants to continue
        continue_choice = input("\nDo you want to generate another password? [Yes '1' / No '2']: ")
        if continue_choice != "1":
            print("\033[34mExiting program. Goodbye! 👋\033[00m")
            break

    except ValueError:
        print("\033[31mInvalid input! Please enter a valid number.\033[00m")
