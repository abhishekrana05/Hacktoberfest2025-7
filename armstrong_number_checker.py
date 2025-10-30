# ------------------------------------------------------------
# Armstrong Number Checker
# Description:
#   Checks whether a given number is an Armstrong number.
#   Example: 153 = 1³ + 5³ + 3³ = 153
# Author: Abhishek Rana
# ------------------------------------------------------------

def is_armstrong(number):
    digits = [int(d) for d in str(number)]
    power = len(digits)
    return number == sum(d ** power for d in digits)

if __name__ == "__main__":
    num = int(input("Enter a number: "))
    if is_armstrong(num):
        print(f"✅ {num} is an Armstrong number.")
    else:
        print(f"❌ {num} is not an Armstrong number.")
