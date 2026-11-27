from datetime import date
import calendar

def add_months(dob, months):

    month_index = dob.month - 1 + months

    year = dob.year + month_index // 12
    month = month_index % 12 + 1
    last_day = calendar.monthrange(year, month)[1]
    day = min(dob.day, last_day)
    return date(year, month, day)
def calculate_age(dob):

    today = date.today()
    total_months = (
        (today.year - dob.year) * 12
        + today.month - dob.month
    )

    while add_months(dob, total_months) > today:
        total_months -= 1

    while add_months(dob, total_months + 1) <= today:
        total_months += 1

    years, months = divmod(total_months, 12)
    last_birthday = add_months(dob, total_months)
    days = (today - last_birthday).days
    return years, months, days

def get_dob():
    while True:

        user_input = input(
            "\nEnter your Date of Birth (YYYY-MM-DD): "
        ).strip()

        try:
            dob = date.fromisoformat(user_input)

            if user_input != dob.isoformat():
                print("Invalid format! Use YYYY-MM-DD.")
                continue

            if dob > date.today():
                print("Error! Future date is not allowed.")
                continue

            return dob

        except ValueError:

            print("Invalid DOB! Please enter a valid date.")
def display_age(dob):

    years, months, days = calculate_age(dob)

    print("\n" + "=" * 40)
    print("          AGE CALCULATOR RESULT")
    print("=" * 40)
    print(f"Date of Birth : {dob}")
    print(f"Years         : {years}")
    print(f"Months        : {months}")
    print(f"Days          : {days}")
    print("-" * 40)
    print(
        f"Your Exact Age is: "
        f"{years} Years, {months} Months, {days} Days")
    
    print("=" * 40)
def main():

    print("=" * 40)
    print("          WELCOME TO AGE CALCULATOR")
    print("=" * 40)

    while True:

        dob = get_dob()

        display_age(dob)

        choice = input(
            "\nDo you want to calculate again? (yes/no): "
        ).strip().lower()

        if choice not in ("yes", "y"):

            print("\nThank you for using Age Calculator!")
            break
if __name__ == "__main__":
    main()
