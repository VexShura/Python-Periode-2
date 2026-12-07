# Opdracht 6 - Restaurant bestelprogramma met uitverkochte gerechten
# Naam: Yigit
#
# Een set is een verzameling zonder dubbele waarden en zonder vaste volgorde.
# We gebruiken een set voor de gerechten die uitverkocht zijn:
# elk gerecht staat er hoogstens een keer in.

NAAM_RESTAURANT = "Restaurant Yigit"

menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 7),
    "ijs": (4.50, 2),
}

uitverkocht = {"soep", "ijs"}

bestelling = {}


def toon_menu():
    """Toon alle gerechten, met een melding bij uitverkochte gerechten."""
    print(f"\n--- Menu van {NAAM_RESTAURANT} ---")
    for gerecht, (prijs, bereidingstijd) in menu.items():
        if gerecht in uitverkocht:
            print(f"{gerecht.capitalize():<10} EUR {prijs:>6.2f}   -- UITVERKOCHT")
        else:
            print(f"{gerecht.capitalize():<10} EUR {prijs:>6.2f}   ({bereidingstijd} min)")
    print("-" * 42)


def doe_bestelling():
    """Vraag een gerecht en het aantal porties, en sla dit op."""
    gerecht = input("Wat wilt u bestellen? ").strip().lower()

    if gerecht not in menu:
        print(f"Sorry, '{gerecht}' staat niet op het menu.")
        return

    if gerecht in uitverkocht:
        print(f"Let op: {gerecht.capitalize()} is helaas uitverkocht.")
        return

    try:
        aantal = int(input(f"Hoeveel porties van {gerecht} wilt u? "))
    except ValueError:
        print("Ongeldig aantal. Vul een heel getal in.")
        return

    if aantal <= 0:
        print("Het aantal porties moet groter dan 0 zijn.")
        return

    if gerecht in bestelling:
        bestelling[gerecht] += aantal
    else:
        bestelling[gerecht] = aantal

    prijs, bereidingstijd = menu[gerecht]
    print(f"{aantal}x {gerecht.capitalize()} wordt besteld.")
    print(f"Prijs: EUR {prijs * aantal:.2f} - bereidingstijd: {bereidingstijd} minuten.")


def toon_bestelling():
    """Toon de bestelling tot nu toe met het totaalbedrag."""
    print("\n--- Bestelling tot nu toe ---")

    if not bestelling:
        print("U heeft nog niets besteld.")
        return

    totaal = 0
    for gerecht, aantal in bestelling.items():
        prijs = menu[gerecht][0] * aantal
        totaal += prijs
        print(f"{aantal}x {gerecht.capitalize():<10} EUR {prijs:>6.2f}")

    print("-" * 30)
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
