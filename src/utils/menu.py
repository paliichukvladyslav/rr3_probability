from distrib.polygon import plotPolygonShow, plotPolygonSave
from distrib.cdf import computeCdf, plotCdfShow, plotCdfSave
from distrib.stats import computeCharacteristics

def menu(X, Y, P):
    while True:
        print("\nМеню:")
        print("[1] Показати значення X")
        print("[2] Показати значення Y")
        print("[3] Показати матрицю розподілу P(X,Y)")
        print("[0] Вийти")

        choice = input("Ваш вибір: ")

        if choice == "1":
            print("X =", X)

        elif choice == "2":
            print("Y =", Y)

        elif choice == "3":
            print("Матриця P(X,Y):")
            for i, row in enumerate(P):
                print(f"X = {X[i]} : {row}")

        elif choice == "0":
            print("Завершення роботи.")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")

