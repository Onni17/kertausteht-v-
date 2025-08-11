import random

OPTIONS = {
    '1': 'kivi', 'k': 'kivi', 'kivi': 'kivi',
    '2': 'paperi', 'p': 'paperi', 'paperi': 'paperi',
    '3': 'sakset', 's': 'sakset', 'sakset': 'sakset',
    '4': 'lopeta', 'l': 'lopeta', 'lopeta': 'lopeta'
}

WINNING_MOVES = {
    'kivi': 'sakset',
    'sakset': 'paperi',
    'paperi': 'kivi'
}

def get_user_choice():
    while True:
        choice = input(
            "\nValitse:\n"
            " 1) Kivi (K)\n"
            " 2) Paperi (P)\n"
            " 3) Sakset (S)\n"
            " 4) Lopeta (L)\n"
            "Syöte: "
        ).strip().lower()
        if choice in OPTIONS:
            return OPTIONS[choice]
        print("Virheellinen syöte, yritä uudelleen.")

def play():
    print("Tervetuloa kivi paperi sakset peliin!")
    while True:
        user = get_user_choice()
        if user == 'lopeta':
            print("Kiitos pelaamisesta!")
            break
        computer = random.choice(['kivi', 'paperi', 'sakset'])
        print(f"Sinä: {user}  —  Tietokone: {computer}")

        if user == computer:
            print("Tasapeli!")
        elif WINNING_MOVES[user] == computer:
            print("Voitit!")
        else:
            print("Hävisit.")

if __name__ == "__main__":
    play()
