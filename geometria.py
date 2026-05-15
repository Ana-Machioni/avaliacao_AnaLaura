def classificar_triangulo(a, b, c):
    """
    Classifica um triângulo com base no comprimento de seus três lados.
    
    Regras:
    - Lados devem ser numéricos (int ou float).
    - Lados devem ser maiores que zero.
    - A soma de dois lados deve ser sempre maior que o terceiro.
    """
    
    # 1. Validação de Tipo (TypeError)
    for lado in [a, b, c]:
        if not isinstance(lado, (int, float)):
            raise TypeError("Lados devem ser números, int ou float")

    # 2. Validação de Lados Positivos (ValueError)
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Lados devem ser positivos")

    # 3. Condição de Existência (ValueError)
    # A soma de dois lados deve ser maior que o terceiro
    if not (a + b > c and a + c > b and b + c > a):
        raise ValueError("Lados não formam um triângulo")

    # 4. Classificação
    if a == b == c:
        return "Equilátero"
    elif a == b or a == c or b == c:
        return "Isósceles"
    else:
        return "Escaleno"