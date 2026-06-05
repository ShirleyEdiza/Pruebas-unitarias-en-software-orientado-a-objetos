from estudiante import Estudiante
import time


def stress_test_estudiante_creation():
    start_time = time.time()

    try:
        estudiantes = []

        for i in range(1_000_000):
            estudiantes.append(
                Estudiante(f"Estudiante {i}", i + 1, i % 120, 3.5)
            )

        print(f"Se crearon {len(estudiantes)} estudiantes correctamente.")

    except Exception as e:
        print(f"La prueba de estrés falló: {e}")

    finally:
        end_time = time.time()
        print(f"Duración de la prueba: {end_time - start_time:.2f} segundos")


if __name__ == "__main__":
    stress_test_estudiante_creation()