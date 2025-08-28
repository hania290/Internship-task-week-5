from datetime import date
def next_birthday(month: int, day: int) -> date:
    today = date.today()
    year = today.year
    if month == 2 and day == 29:
        y = year
        if not (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0) and date(y, 2, 29) >= today):
            y += 1
        while not (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)):
            y += 1
        return date(y, 2, 29)
    this_year_bd = date(year, month, day)
    if this_year_bd >= today:
        return this_year_bd
    else:
        return date(year + 1, month, day)
def days_until_birthday(month: int, day: int) -> int:
    today = date.today()
    nb = next_birthday(month, day)
    return (nb - today).days
if __name__ == "__main__":
    try:
        raw = input("Enter your birthday as MM-DD (e.g., 08-25): ").strip()
        month, day = map(int, raw.split("-"))
        d = days_until_birthday(month, day)
        if d == 0:
            print("🎉 Happy Birthday! It's today!")
        else:
            print(f"{d} day(s) until your next birthday.")
    except ValueError:
        print("Please enter a valid date in MM-DD format.")
