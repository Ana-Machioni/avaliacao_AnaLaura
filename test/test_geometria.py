import pytest
from geometria import classificar_triangulo

# classificacao
def test_triangulo_equilatero():
    assert classificar_triangulo(5, 5, 5) == "Equilátero"


def test_triangulo_isosceles():
    assert classificar_triangulo(5, 5, 3) == "Isósceles"


def test_triangulo_escaleno():
    assert classificar_triangulo(3, 4, 5) == "Escaleno"


def test_triangulo_decimal():
    assert classificar_triangulo(2.5, 2.5, 2.5) == "Equilátero"


# erro
def test_lado_texto():
    with pytest.raises(TypeError, match="Lados devem ser números"):
        classificar_triangulo("cinco", 5, 5)

def test_nao_forma_triangulo():
    with pytest.raises(ValueError, match="Lados não formam um triângulo"):
        classificar_triangulo(1, 2, 5)