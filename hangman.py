import random


words = ["Python", "developer", "Тестировщик", "hangman", "Дистрибутив", "Требования", "Клавиатура"]

def choose_word(word):
    my_word = random.choice(word)
    return my_word




def show_word(word):
    display = "_ " * len(word)
    return display


def main():
    word = choose_word(words)
    secret_word = show_word(word)
    print(f"Word: {secret_word}")


if __name__ == "__main__":
    main()