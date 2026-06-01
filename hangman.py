import random


words = ["Python", "developer", "Тестировщик", "hangman", "Дистрибутив", "Требования", "Клавиатура"]

def choose_word(word):
    my_word = random.choice(word)
    return my_word




def show_word(word, guessed=[]):
    
    result = ""
    for letter in word:
        if letter in guessed:
            result += letter + " "
        else:
            result += "_ "

    return result


def main():
    guessed = []
    word = choose_word(words)

    attempts = 6
    print(f"Word: {show_word(word, guessed)}")

    while attempts > 0:
        
        text = input("Введите букву: ")
        guessed.append(text)
        if text in word:
            print("Отлично! Такая буква есть!")
            
        else:
            print("Очень жаль( Такой буквы нет...")
            attempts -= 1
            print(f"Осталось попыток: {attempts}")

        my_str = show_word(word, guessed)
        print(my_str)

        if "_" not in my_str:
            print("Поздравляю! Вы выиграли!")
            print(f"Ваше слово: {my_str.replace(" ", "")}")
            break
        else:
            print(" ")

    if "_" in my_str:
        print("Вы проиграли...")

    


if __name__ == "__main__":
    main()