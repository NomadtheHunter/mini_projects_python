secret_word = "Cinos"
guess = ""
guess_count = 0
guess_limit = 5

print("""Welcome to the secret word Game
You got 5 tries to guess the word!""")

while guess != secret_word:
    guess = input("Guess the word: ")
    guess_count += 1

    if guess == secret_word:
        print("Correct!")
        break

    if guess_count >= guess_limit:
        print(f"Game over! The word was {secret_word}")
        break
    elif guess in secret_word:
        print("This letter is in the word!")
    else:
        print("Sorry, try again!")

    print(f"Attempts left: {guess_limit - guess_count}")

    if guess_count == 1:
        print("Hint: Famous video game character, spelled backwards.")
    if guess_count == 2:
        print("Hint: This character was borned in the 90`s as a mascot for the Sega Genesis/Mega Drive.")
    if guess_count == 4:
        print("Final Hint: It wears red shoes and most recently got his 3rd movie with Jim Carrey in the cast.")