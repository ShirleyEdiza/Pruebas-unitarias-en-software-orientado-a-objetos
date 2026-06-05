import pytest
from estudiante import Estudiante


# Caso 1: Creación exitosa
def test_creacion_exitosa():
    estudiante = Estudiante("Shirley Chela", 1001, 21, 3.8)

    assert estudiante.nombre == "Shirley Chela"
    assert estudiante.id_estudiante == 1001
    assert estudiante.edad == 21
    assert estudiante.promedio == 3.8


# Caso 2: Nombre inválido
def test_nombre_nulo():
    with pytest.raises(ValueError, match="El nombre debe ser una cadena de texto válida"):
        Estudiante(None, 1001, 21, 3.8)


def test_nombre_no_es_cadena():
    with pytest.raises(ValueError, match="El nombre debe ser una cadena de texto válida"):
        Estudiante(123, 1001, 21, 3.8)


def test_nombre_vacio():
    with pytest.raises(ValueError, match="El nombre debe ser una cadena de texto válida"):
        Estudiante("", 1001, 21, 3.8)


# Caso 3: ID de estudiante inválido
def test_id_negativo():
    with pytest.raises(ValueError, match="El ID del estudiante debe ser un número entero positivo"):
        Estudiante("Shirley Chela", -5, 21, 3.8)


def test_id_cero():
    with pytest.raises(ValueError, match="El ID del estudiante debe ser un número entero positivo"):
        Estudiante("Shirley Chela", 0, 21, 3.8)


def test_id_no_entero():
    with pytest.raises(ValueError, match="El ID del estudiante debe ser un número entero positivo"):
        Estudiante("Shirley Chela", "1001", 21, 3.8)


# Caso 4: Edad fuera de rango
def test_edad_negativa():
    with pytest.raises(ValueError, match="La edad debe estar entre 0 y 120 años"):
        Estudiante("Shirley Chela", 1001, -1, 3.8)


def test_edad_mayor_a_120():
    with pytest.raises(ValueError, match="La edad debe estar entre 0 y 120 años"):
        Estudiante("Shirley Chela", 1001, 121, 3.8)


def test_edad_no_entera():
    with pytest.raises(ValueError, match="La edad debe estar entre 0 y 120 años"):
        Estudiante("Shirley Chela", 1001, "21", 3.8)


# Caso 5: Promedio inválido
def test_promedio_menor_a_cero():
    with pytest.raises(ValueError, match="El promedio debe estar entre 0.0 y 4.0"):
        Estudiante("Shirley Chela", 1001, 21, -0.5)


def test_promedio_mayor_a_cuatro():
    with pytest.raises(ValueError, match="El promedio debe estar entre 0.0 y 4.0"):
        Estudiante("Shirley Chela", 1001, 21, 4.5)


def test_promedio_no_numerico():
    with pytest.raises(ValueError, match="El promedio debe ser un número"):
        Estudiante("Shirley Chela", 1001, 21, "3.8")