from distrib.polygon import plotPolygonShow, plotPolygonSave
from distrib.cdf import computeCdf, plotCdfShow, plotCdfSave
from distrib.stats import computeCharacteristics
from distrib.marginals import marginalX, marginalY
from distrib.correlation import covariance, correlation
from distrib.conditional import conditionalXgivenY
from distrib.regression import regressionXonY

def menu(X, Y, P):
    while True:
        print("\nМеню:")
        print("[1] Показати значення X")
        print("[2] Показати значення Y")
        print("[3] Показати матрицю розподілу P(X,Y)")
        print("[4] Безумовні розподіли X та Y")
        print("[5] Числові характеристики X та Y")
        print("[6] Ковариація та кореляція X і Y")
        print("[7] Умовний розподіл X | Y та M(X|Y)")
        print("[8] Лінія регресії X від Y")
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

        elif choice == "6":
            PX = marginalX(P)
            PY = marginalY(P)

            MX, DX, sigmaX, _ = computeCharacteristics(X, PX)
            MY, DY, sigmaY, _ = computeCharacteristics(Y, PY)

            KXY = covariance(X, Y, P, MX, MY)
            rXY = correlation(KXY, sigmaX, sigmaY)

            print(f"K_XY = {KXY}")
            print(f"r_XY = {rXY}")

            if rXY > 0:
                corr_type = "пряма"
            elif rXY < 0:
                corr_type = "обернена"
            else:
                corr_type = "відсутня"

            abs_r = abs(rXY)
            if abs_r < 0.3:
                strength = "слабка"
            elif abs_r < 0.7:
                strength = "середня"
            else:
                strength = "тісна"

            print(f"Тип кореляції: {corr_type}")
            print(f"Тіснота зв’язку: {strength}")

        elif choice == "7":
            pY = marginalY(P)

            print("Доступні значення Y:")
            print(Y)

            try:
                yValue = float(input("Введіть значення Y для умови: "))
                j = Y.index(yValue)
            except ValueError:
                print("Такого значення Y не існує")
                continue

            pXgivenY = conditionalXgivenY(X, P, pY, j)
            mXgivenY = sum(X[i] * pXgivenY[i] for i in range(len(X)))

            print(f"\nУмовний розподіл X | Y = {yValue}:")
            for i in range(len(X)):
                print(f"P(X = {X[i]} | Y = {yValue}) = {pXgivenY[i]}")

            print(f"\nM(X | Y = {yValue}) = {mXgivenY}")

        elif choice == "8":
            pX = marginalX(P)
            pY = marginalY(P)

            mX, _, _, _ = computeCharacteristics(X, pX)
            mY, dY, _, _ = computeCharacteristics(Y, pY)

            kXY = covariance(X, Y, P, mX, mY)
            a, b = regressionXonY(mX, mY, kXY, dY)

            print("Лінія регресії X по Y:")
            print(f"X = {a} * Y + {b}")

        elif choice == "0":
            print("Завершення роботи.")
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")

