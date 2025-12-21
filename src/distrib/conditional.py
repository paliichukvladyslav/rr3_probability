def conditionalXgivenY(X, P, PY, j):
    if PY[j] == 0:
        raise ValueError("P(Y) = 0, умовний розподіл не визначений")

    return [P[i][j] / PY[j] for i in range(len(X))]

