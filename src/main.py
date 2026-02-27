from datetime import date
from utils import add, subtract, multiply, divide

def main():
    print("Name: Sifat Mahmood")
    print("Today's Date:", date.today())
    print("------------------------")

    a, b = 10, 5

    print("Add:", add(a, b))
    print("Subtract:", subtract(a, b))
    print("Multiply:", multiply(a, b))

    # Division with error handling
    try:
        print("Divide:", divide(a, 0))  # intentionally dividing by 0
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()