from datetime import date
from utils import add, subtract, multiply

def main():
    print("Name: Sifat Mahmood")
    print("Today's Date:", date.today())

    a, b = 10, 5
    print("Add:", add(a, b))
    print("Subtract:", subtract(a, b))
    print("Multiply:", multiply(a, b))

if __name__ == "__main__":
    main()