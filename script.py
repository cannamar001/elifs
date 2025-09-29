# grade = 85
#
# if grade >= 90:
#     print("A")
# elif grade >= 80:
#     print("B")
# elif grade >= 70:
#     print("C")
# elif grade >= 60:
#     print("D")
# else:
#     print("F")
#
# year = 2025
# if year % 4 != 0:
#     print(f"{year} is not a leap year")
# elif year % 400 == 0:
#     print(f"{year} is a leap year")
# elif year % 100 == 0:
#     print(f"{year} is a leap year")
# else :
#     print(f"{year} is not a leap year")

grade = 85
if grade >= 93:
    print("  A: 93 or above")
elif grade >= 90:
    print("  A-: 90 or above")
if grade >= 80:
    print("  B: 80 or above")
elif grade >= 87:
    print("  B+: 87 or above")
if grade >= 83:
    print("  B: 83 or above")
elif grade >= 80:
    print("  B-: 80 or above")
if grade >= 77:
    print("  C+: 77 or above")
elif grade >= 73:
    print("  C: 73 or above")
if grade >= 70:
    print("  C-: 70 or above")
elif grade >= 67:
    print("  D+: 67 or above")
if grade >= 63:
    print("  D: 63 or above")
elif grade >= 60:
    print("  D-: 60 or above")
if grade <= 59:
    print("  F:  well its the only left hint hint else")

# do not use nesting.  use if/elif/else

temperature = 80
is_raining = False
is_snowing = True

if temperature > 75 and not is_raining:
    print("Wear shorts and a t-shirt")
if temperature <= 32 or is_snowing:
     print("Wear a heavy coat and boots")
elif temperature > 32 and is_snowing:
    print("Wear a heavy coat and boots")
else:
     print("Wear a heavy coat and boots")