# Consume nuestra propia API desde la terminal (hace lo mismo que fetch en JavaScript)
import httpx

URL = "http://127.0.0.1:8000/api/estudiantes"


# CONSULTAR todos
respuesta = httpx.get(URL)
print("GET todos:", respuesta.status_code, respuesta.json())

# ENVIAR un estudiante nuevo
nuevo = {"nombre": "Pedro", "apellido": "Lopez", "curso": "6to 5ta", "edad": 18}
respuesta = httpx.post(URL, json=nuevo)
print("POST:", respuesta.status_code, respuesta.json())

# BUSCAR por id
respuesta = httpx.get(URL + "/1")
print("GET id 1:", respuesta.status_code, respuesta.json())

# MODIFICAR (solo el curso)
respuesta = httpx.patch(URL + "/1", json={"curso": "6to 4ta"})
print("PATCH id 1:", respuesta.status_code, respuesta.json())

# ELIMINAR
respuesta = httpx.delete(URL + "/2")
print("DELETE id 2:", respuesta.status_code, respuesta.json())

# ERROR: buscar uno que no existe
respuesta = httpx.get(URL + "/99")
print("GET id 99:", respuesta.status_code, respuesta.json())
