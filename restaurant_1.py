# Opdracht 3.2 - Restaurant bestelprogramma
# Naam: Yigit

NAAM_RESTAURANT = "Restaurant Yigit"

# Dictionary met gerechten (keys) en hun prijs (values)
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50,
}


def toon_menu():
    """Toon alle gerechten met hun prijs."""
    print(f"\n--- Menu van {NAAM_RESTAURANT} ---")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<10} EUR {prijs:>6.2f}")
    print("-" * 32)


def doe_bestelling():
    """Vraag om een gerecht en kijk of het op het menu staat."""
    gerecht = input("Wat wilt u bestellen? ").strip().lower()

    if gerecht in menu:
        prijs = menu[gerecht]
        print(f"{gerecht.capitalize()} wordt besteld. De prijs is EUR {prijs:.2f}.")
    else:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")


def main():
    print(f"Welkom bij {NAAM_RESTAURANT}!")

    while True:
        print("\nHoofdmenu")
        print("1 - toon het menu")
        print("2 - doe een bestelling")
        print("3 - rond de bestelling af")

        keuze = input("Kies 1, 2 of 3: ").strip()

        if keuze == "1":
            toon_menu()
        elif keuze == "2":
            doe_bestelling()
        elif keuze == "3":
            print("Bedankt voor uw bestelling. Tot ziens!")
            break
        else:
            print("Ongeldige invoer. Kies 1, 2 of 3.")


if __name__ == "__main__":
    main()
