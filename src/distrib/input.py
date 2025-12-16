from distrib.findP import findInferredP

def inputDistribution():
    print("Введіть значення X через пробіл:")
    X = list(map(float, input().split()))

    print("Введіть значення Y через пробіл:")
    Y = list(map(float, input().split()))

    P = []
    unknown_pos = None
    total = 0.0

    print("Введіть матрицю ймовірностей (рядки відповідають X):")
    print("Одне значення може бути p")

    for i in range(len(X)):
        print(f"Рядок для X = {X[i]}:")
        row_tokens = input().split()

        if len(row_tokens) != len(Y):
            raise ValueError("Кількість елементів у рядку не дорівнює кількості Y.")

        row = []
        for j in range(len(Y)):
            token = row_tokens[j]
            if token.lower() == "p":
                if unknown_pos is not None:
                    raise ValueError("Допускається лише одне невідоме p.")
                unknown_pos = (i, j)
                row.append(None)
            else:
                value = float(token)
                if value < 0:
                    raise ValueError("Ймовірності не можуть бути від’ємними.")
                total += value
                row.append(value)

        P.append(row)

    if unknown_pos is not None:
        inferred = 1 - total
        if inferred < 0:
            raise ValueError("Обчислене p є від’ємним.")
        i, j = unknown_pos
        P[i][j] = inferred
        print(f"Невідоме p = {inferred}")
        total += inferred

    if abs(total - 1) > 0.001:
        raise ValueError(f"Сума ймовірностей = {total}, а повинна дорівнювати 1.")

    return X, Y, P


