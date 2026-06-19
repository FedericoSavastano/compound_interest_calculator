def format_currency(value):
    return f"${value:,.2f}"


def calculate_compound_interest(principal, annual_rate, years, compounding):
    """
    Formula: A = P * (1 + r/n)^(n*t)
      P = initial principal
      r = annual rate (decimal)
      n = times compounded per year
      t = years
    """
    r = annual_rate / 100
    n = compounding
    t = years

    final_amount = principal * (1 + r / n) ** (n * t)
    interest_earned = final_amount - principal

    return final_amount, interest_earned


def growth_table(principal, annual_rate, years, compounding):
    r = annual_rate / 100
    n = compounding
    rows = []

    for t in range(1, years + 1):
        amount = principal * (1 + r / n) ** (n * t)
        interest = amount - principal
        rows.append((t, amount, interest))

    return rows


def ask_float(message, minimum=0):
    while True:
        try:
            value = float(input(message))
            if value <= minimum:
                print(f"  ⚠  Please enter a value greater than {minimum}.")
            else:
                return value
        except ValueError:
            print("  ⚠  Please enter a valid number.")


def ask_int(message, options=None):
    while True:
        try:
            value = int(input(message))
            if options and value not in options:
                print(f"  ⚠  Valid options: {options}")
            elif value <= 0:
                print("  ⚠  Please enter a positive value.")
            else:
                return value
        except ValueError:
            print("  ⚠  Please enter a whole number.")


def main():
    print("=" * 48)
    print("     COMPOUND INTEREST CALCULATOR")
    print("=" * 48)

    principal = ask_float("\n Initial principal ($): ")
    rate = ask_float(" Annual interest rate (%): ")
    years = ask_int(" Time period (years): ")

    print("\n Compounding frequency:")
    print("   1 → Annually")
    print("   2 → Semi-annually")
    print("   4 → Quarterly")
    print("  12 → Monthly")
    compounding = ask_int(" Choose an option: ", options=[1, 2, 4, 12])

    final_amount, interest = calculate_compound_interest(principal, rate, years, compounding)

    print("\n" + "=" * 48)
    print("  RESULTS")
    print("=" * 48)
    print(f"  Initial principal  : {format_currency(principal)}")
    print(f"  Annual rate        : {rate}%")
    print(f"  Time period        : {years} year(s)")
    print(f"  Interest earned    : {format_currency(interest)}")
    print(f"  Final amount       : {format_currency(final_amount)}")
    print(f"  Growth             : x{final_amount / principal:.2f} your original capital")

    see_table = input("\n Would you like to see the year-by-year breakdown? (y/n): ").strip().lower()
    if see_table == "y":
        print("\n" + "-" * 48)
        print(f"  {'Year':<6} {'Amount':<18} {'Accumulated Interest'}")
        print("-" * 48)
        for year, amount, accumulated in growth_table(principal, rate, years, compounding):
            print(f"  {year:<6} {format_currency(amount):<18} {format_currency(accumulated)}")
        print("-" * 48)

    print("\n Goodbye!\n")


if __name__ == "__main__":
    main()