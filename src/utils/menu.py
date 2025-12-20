from distrib.polygon import plotPolygonShow, plotPolygonSave
from distrib.cdf import computeCdf, plotCdfShow, plotCdfSave
from distrib.stats import computeCharacteristics
from distrib.marginals import marginalX, marginalY

def menu(X, Y, P):
    while True:
        print("\nМеню:")
        print("[1] Показати значення X")
        print("[2] Показати значення Y")
        print("[3] Показати матрицю розподілу P(X,Y)")
        print("[4] Безумовні розподіли X та Y")
        print("[5] Числові характеристики X та Y")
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
        
        elif choice == "4":
            PX = marginalX(P)
            PY = marginalY(P)

            print("P(X):")
            for i in range(len(X)):
                print(f"P(X={X[i]}) = {PX[i]}")

            print("P(Y):")
            for j in range(len(Y)):
                print(f"P(Y={Y[j]}) = {PY[j]}")

        elif choice == "5":
            PX = marginalX(P)
            PY = marginalY(P)
            MX, DX, sigmaX, _ = computeCharacteristics(X, PX)
            MY, DY, sigmaY, _ = computeCharacteristics(Y, PY)

            print("Для X:")
            print(f"M(X) = {MX}")
            print(f"D(X) = {DX}")
            print(f"σ(X) = {sigmaX}")

            print("\nДля Y:")
            print(f"M(Y) = {MY}")
            print(f"D(Y) = {DY}")
            print(f"σ(Y) = {sigmaY}")


        elif choice == "0":
            print("Завершення роботи.")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")

