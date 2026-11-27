import httpx

URL = "http://127.0.0.1:8000/api/estudiantes"


respuesta = httpx.get(URL)
print("GET todos:", respuesta.status_code, respuesta.json())

nuevo = {"nombre": "Pedro", "apellido": "Lopez", "curso": "6to 5ta", "edad": 18}
respuesta = httpx.post(URL, json=nuevo)
print("POST:", respuesta.status_code, respuesta.json())

respuesta = httpx.get(URL + "/1")
print("GET id 1:", respuesta.status_code, respuesta.json())

respuesta = httpx.patch(URL + "/1", json={"curso": "6to 4ta"})
print("PATCH id 1:", respuesta.status_code, respuesta.json())

respuesta = httpx.delete(URL + "/2")
print("DELETE id 2:", respuesta.status_code, respuesta.json())

respuesta = httpx.get(URL + "/99")
print("GET id 99:", respuesta.status_code, respuesta.json())
