def covariance(X, Y, P, MX, MY):
    s = 0.0
    for i in range(len(X)):
        for j in range(len(Y)):
            s += X[i] * Y[j] * P[i][j]
    return s - MX * MY


def correlation(KXY, sigmaX, sigmaY):
    if sigmaX == 0 or sigmaY == 0:
        return 0.0
    return KXY / (sigmaX * sigmaY)

