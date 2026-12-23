def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:

    row_a = len(a)
    col_a = len(a[0])

    row_b = len(b)


    if col_a!= row_b:
        return -1
    
    c = [0 for _ in range(row_a)]

    for i in range(row_a):
        for j in range(col_a):
                c[i]+= a[i][j] * b[j]
    
    return c


    
