import random

# =========================
# Excepciones personalizadas
# =========================

class IncidentError(Exception):
    pass

class ValidationError(IncidentError):
    pass

class TechnicianUnavailableError(IncidentError):
    pass

class DatabaseError(IncidentError):
    pass


# =========================
# Clase Incidencia
# =========================

class Incidencia:

    def __init__(self, id, titulo, descripcion, prioridad):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.estado = "Nueva"
        self.tecnico = None


# =========================
# Función de validación
# =========================

def validar_incidencia(incidencia):

    if len(incidencia.titulo) < 5:
        raise ValidationError("El título de la incidencia es demasiado corto")

    if len(incidencia.descripcion) < 10:
        raise ValidationError("La descripción es demasiado corta")


# =========================
# Simulación de técnicos
# =========================

def asignar_tecnico():

    tecnicos = ["Ana", "Luis", "Carlos", "María"]

    if random.random() < 0.3:
        raise TechnicianUnavailableError("No hay técnicos disponibles")

    return random.choice(tecnicos)


# =========================
# Simulación de base de datos
# =========================

def guardar_incidencia(incidencia):

    if random.random() < 0.2:
        raise DatabaseError("Error al guardar la incidencia en la base de datos")

    print("Incidencia guardada correctamente")


# =========================
# Procesamiento de incidencia
# =========================

def procesar_incidencia(incidencia):

    try:

        print("\nProcesando incidencia:", incidencia.titulo)

        validar_incidencia(incidencia)

        tecnico = asignar_tecnico()

        incidencia.tecnico = tecnico
        incidencia.estado = "Asignada"

        guardar_incidencia(incidencia)

        print("Incidencia asignada a:", tecnico)

    except ValidationError as e:

        print("Error de validación:", e)

    except TechnicianUnavailableError as e:

        incidencia.estado = "Pendiente"
        print("Error de asignación:", e)

    except DatabaseError as e:

        print("Error de base de datos:", e)

    except Exception as e:

        print("Error inesperado:", e)


# =========================
# Programa principal
# =========================

def main():

    incidencias = [

        Incidencia(1, "Outlook no abre", "El usuario no puede iniciar Outlook", "Media"),

        Incidencia(2, "VPN caída", "No se puede conectar a la red corporativa", "Alta"),

        Incidencia(3, "WiFi", "Malo", "Baja")

    ]

    for i in incidencias:
        procesar_incidencia(i)


if __name__ == "__main__":
    main()