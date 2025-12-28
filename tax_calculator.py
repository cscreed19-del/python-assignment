# Personal Income Tax Calculator

user_name = input("Enter full name (surname first): ").strip()
print("Welcome", user_name)
print("This program computes your personal income tax.")

status_code = int(input(
    "Choose filing status:\n"
    "0 - Single\n"
    "1 - Married Joint / Widow(er)\n"
    "2 - Married Separate\n"
    "3 - Head of Household\n"
    "Enter option: "
))

annual_income = int(input("Enter taxable income amount: "))

total_tax = 0

if status_code == 0:        # Single filer
    if annual_income <= 8350:
        total_tax = annual_income * 0.10
    elif annual_income <= 33950:
        total_tax = 8350 * 0.10 + (annual_income - 8350) * 0.15
    elif annual_income <= 82250:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (annual_income - 33950) * 0.25
        )
    elif annual_income <= 171550:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (82250 - 33950) * 0.25 +
            (annual_income - 82250) * 0.28
        )
    elif annual_income <= 372950:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (82250 - 33950) * 0.25 +
            (171550 - 82250) * 0.28 +
            (annual_income - 171550) * 0.33
        )
    else:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (82250 - 33950) * 0.25 +
            (171550 - 82250) * 0.28 +
            (372950 - 171550) * 0.33 +
            (annual_income - 372950) * 0.35
        )

elif status_code == 1:      # Married filing jointly
    if annual_income <= 16700:
        total_tax = annual_income * 0.10
    elif annual_income <= 67900:
        total_tax = 16700 * 0.10 + (annual_income - 16700) * 0.15
    elif annual_income <= 137050:
        total_tax = (
            16700 * 0.10 +
            (67900 - 16700) * 0.15 +
            (annual_income - 67900) * 0.25
        )
    elif annual_income <= 208850:
        total_tax = (
            16700 * 0.10 +
            (67900 - 16700) * 0.15 +
            (137050 - 67900) * 0.25 +
            (annual_income - 137050) * 0.28
        )
    elif annual_income <= 372950:
        total_tax = (
            16700 * 0.10 +
            (67900 - 16700) * 0.15 +
            (137050 - 67900) * 0.25 +
            (208850 - 137050) * 0.28 +
            (annual_income - 208850) * 0.33
        )
    else:
        total_tax = (
            16700 * 0.10 +
            (67900 - 16700) * 0.15 +
            (137050 - 67900) * 0.25 +
            (208850 - 137050) * 0.28 +
            (372950 - 208850) * 0.33 +
            (annual_income - 372950) * 0.35
        )

elif status_code == 2:      # Married filing separately
    if annual_income <= 8350:
        total_tax = annual_income * 0.10
    elif annual_income <= 33950:
        total_tax = 8350 * 0.10 + (annual_income - 8350) * 0.15
    elif annual_income <= 68525:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (annual_income - 33950) * 0.25
        )
    elif annual_income <= 104425:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (68525 - 33950) * 0.25 +
            (annual_income - 68525) * 0.28
        )
    elif annual_income <= 186475:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (68525 - 33950) * 0.25 +
            (104425 - 68525) * 0.28 +
            (annual_income - 104425) * 0.33
        )
    else:
        total_tax = (
            8350 * 0.10 +
            (33950 - 8350) * 0.15 +
            (68525 - 33950) * 0.25 +
            (104425 - 68525) * 0.28 +
            (186475 - 104425) * 0.33 +
            (annual_income - 186475) * 0.35
        )

elif status_code == 3:      # Head of household
    if annual_income <= 11950:
        total_tax = annual_income * 0.10
    elif annual_income <= 45500:
        total_tax = 11950 * 0.10 + (annual_income - 11950) * 0.15
    elif annual_income <= 117450:
        total_tax = (
            11950 * 0.10 +
            (45500 - 11950) * 0.15 +
            (annual_income - 45500) * 0.25
        )
    elif annual_income <= 190200:
        total_tax = (
            11950 * 0.10 +
            (45500 - 11950) * 0.15 +
            (117450 - 45500) * 0.25 +
            (annual_income - 117450) * 0.28
        )
    elif annual_income <= 372950:
        total_tax = (
            11950 * 0.10 +
            (45500 - 11950) * 0.15 +
            (117450 - 45500) * 0.25 +
            (190200 - 117450) * 0.28 +
            (annual_income - 190200) * 0.33
        )
    else:
        total_tax = (
            11950 * 0.10 +
            (45500 - 11950) * 0.15 +
            (117450 - 45500) * 0.25 +
            (190200 - 117450) * 0.28 +
            (372950 - 190200) * 0.33 +
            (annual_income - 372950) * 0.35
        )

else:
    print("Error: invalid filing status selected.")

print("Total personal income tax:", round(total_tax, 2))
