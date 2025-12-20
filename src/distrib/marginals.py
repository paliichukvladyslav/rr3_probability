def marginalX(P):
    # Сума по рядках
    # P(X = xi) = sum_j p_ij
    return [sum(row) for row in P]

def marginalY(P):
    # Сума по стовпцях
    # P(Y = yj) = sum_i p_ij
    rows = len(P)
    cols = len(P[0])
    return [sum(P[i][j] for i in range(rows)) for j in range(cols)]
