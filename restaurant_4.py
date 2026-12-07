# Opdracht 4 - Restaurant bestelprogramma met een extra menu-optie
# Naam: Yigit

NAAM_RESTAURANT = "Restaurant Yigit"

menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 7),
    "ijs": (4.50, 2),
}

bestelling = []


def toon_menu():
    """Toon alle gerechten met prijs en bereidingstijd."""
    print(f"\n--- Menu van {NAAM_RESTAURANT} ---")
    for gerecht, (prijs, bereidingstijd) in menu.items():
        print(f"{gerecht.capitalize():<10} EUR {prijs:>6.2f}   ({bereidingstijd} min)")
    print("-" * 38)


def doe_bestelling():
    """Voeg een gerecht toe aan de bestellijst."""
    gerecht = input("Wat wilt u bestellen? ").strip().lower()

    if gerecht in menu:
        prijs, bereidingstijd = menu[gerecht]
        bestelling.append(gerecht)
        print(f"{gerecht.capitalize()} wordt besteld.")
        print(f"Prijs: EUR {prijs:.2f} - bereidingstijd: {bereidingstijd} minuten.")
    else:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")


def toon_bestelling():
    """Toon de bestelling tot nu toe met het totaalbedrag."""
    print("\n--- Bestelling tot nu toe ---")

    if not bestelling:
        print("U heeft nog niets besteld.")
        return

    totaal = 0
    for gerecht in bestelling:
        prijs = menu[gerecht][0]
        totaal += prijs
        print(f"{gerecht.capitalize():<10} EUR {prijs:>6.2f}")

    print("-" * 25)
    print(f"Totaal: EUR {totaal:.2f}")


def main():
    print(f"Welkom bij {NAAM_RESTAURANT}!")

    while True:
        print("\nHoofdmenu")
        print("1 - toon het menu")
        print("2 - doe een bestelling")
        print("3 - toon bestelling tot nu toe")
        print("4 - rond de bestelling af")

        keuze = input("Kies 1, 2, 3 of 4: ").strip()

        if keuze == "1":
            toon_menu()
        elif keuze == "2":
            doe_bestelling()
        elif keuze == "3":
            toon_bestelling()
        elif keuze == "4":
            toon_bestelling()
            print("Bedankt voor uw bestelling. Tot ziens!")
            break
        else:
            print("Ongeldige invoer. Kies 1, 2, 3 of 4.")


if __name__ == "__main__":
    main()
