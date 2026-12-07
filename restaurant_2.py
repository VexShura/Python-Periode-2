# Opdracht 2 - Restaurant bestelprogramma met tuples
# Naam: Yigit
#
# Een tuple is een rij waarden tussen haakjes, bijvoorbeeld (12.50, 15).
# Een tuple kan je na het aanmaken niet meer aanpassen (immutable),
# anders dan een lijst. Per gerecht bewaren we nu een tuple:
# (prijs, bereidingstijd in minuten).

NAAM_RESTAURANT = "Restaurant Yigit"

menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 7),
    "ijs": (4.50, 2),
}


def toon_menu():
    """Toon alle gerechten met prijs en bereidingstijd."""
    print(f"\n--- Menu van {NAAM_RESTAURANT} ---")
    for gerecht, (prijs, bereidingstijd) in menu.items():
        print(f"{gerecht.capitalize():<10} EUR {prijs:>6.2f}   ({bereidingstijd} min)")
    print("-" * 38)


def doe_bestelling():
    """Vraag om een gerecht en toon prijs en bereidingstijd."""
    gerecht = input("Wat wilt u bestellen? ").strip().lower()

    if gerecht in menu:
        prijs, bereidingstijd = menu[gerecht]
        print(f"{gerecht.capitalize()} wordt besteld.")
        print(f"Prijs: EUR {prijs:.2f} - bereidingstijd: {bereidingstijd} minuten.")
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
