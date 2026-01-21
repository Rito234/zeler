def zellers_congruence(day, month, year):   
    if month == 1 or month == 2:
        month += 12
        year -= 1

    K = year % 100
    J = year // 100

    h = (day + (13 * (month + 1)) // 5 + K + (K // 4) + (J // 4) - 2 * J) % 7
    return h

if __name__ == "__main__":
    try:
        day = int(input("Zadajte deň: "))
        month = int(input("Zadajte mesiac: "))
        year = int(input("Zadajte rok: "))

        result = zellers_congruence(day, month, year)
        days_of_week = ["Sobota", "Nedeľa", "Pondelok", "Utorok", "Streda", "Štvrtok", "Piatok"]

        print(f"{day}.{month}.{year} je {days_of_week[result]}.")
    except ValueError:
        print("Zadali ste neplatný dátum. Skúste znova.")