def regressionXonY(mX, mY, kXY, dY):
    if dY == 0:
        raise ValueError("D(Y) = 0, регресія не визначена")

    a = kXY / dY
    b = mX - a * mY
    return a, b
