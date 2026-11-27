from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Estudiante(BaseModel):
    nombre: str
    apellido: str
    curso: str
    edad: int


estudiantes = [
    {"id": 1, "nombre": "Juan", "apellido": "Perez", "curso": "6to 5ta", "edad": 18},
    {"id": 2, "nombre": "Lucia", "apellido": "Gomez", "curso": "6to 5ta", "edad": 17},
]
ultimo_id = 2


def buscar(id):
    for e in estudiantes:
        if e["id"] == id:
            return e
    raise HTTPException(status_code=404, detail="Estudiante no encontrado")


def validar(datos):
    if not datos.nombre or not datos.apellido or not datos.curso or datos.edad < 1:
        raise HTTPException(status_code=400, detail="Datos incompletos o incorrectos")


@app.get("/api/estudiantes")
def listar():
    return estudiantes


@app.get("/api/estudiantes/{id}")
def obtener(id: int):
    return buscar(id)


@app.post("/api/estudiantes", status_code=201)
def registrar(datos: Estudiante):
    global ultimo_id
    validar(datos)
    ultimo_id += 1
    nuevo = {"id": ultimo_id, **datos.model_dump()}
    estudiantes.append(nuevo)
    return {"mensaje": "Estudiante registrado", "estudiante": nuevo}


@app.put("/api/estudiantes/{id}")
def modificar(id: int, datos: Estudiante):
    estudiante = buscar(id)
    validar(datos)
    estudiante.update(datos.model_dump())
    return {"mensaje": "Estudiante actualizado", "estudiante": estudiante}


@app.patch("/api/estudiantes/{id}")
def modificar_parcial(id: int, datos: dict):
    estudiante = buscar(id)

    if not datos:
        raise HTTPException(status_code=400, detail="No se enviaron datos")

    for campo in datos:
        if campo not in ["nombre", "apellido", "curso", "edad"]:
            raise HTTPException(status_code=400, detail="Campo no permitido")

    estudiante.update(datos)
    return {"mensaje": "Dato actualizado", "estudiante": estudiante}


@app.delete("/api/estudiantes/{id}")
def eliminar(id: int):
    estudiante = buscar(id)
    estudiantes.remove(estudiante)
    return {"mensaje": "Estudiante eliminado"}
