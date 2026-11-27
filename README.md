# API de Estudiantes

### Alumno: Enzo Benjamin Romero
### Curso: 6to 5ta

---

## 2. Investigación teórica

**¿Qué es una API y para qué se utiliza?**
Es la forma en que dos programas se comunican: uno pide algo y el otro responde. Sirve para pedir o guardar datos en un servidor.

**¿Qué diferencia hay entre una API y una API REST?**
API es cualquier comunicación entre programas. Una API REST usa HTTP, cada cosa tiene su URL (`/api/estudiantes`), usa los métodos GET, POST, etc. y manda los datos en JSON.

**¿Qué función cumple HTTP?**
Es el idioma con el que se hablan el cliente y el servidor: cómo se manda un pedido y cómo vuelve la respuesta.

**¿Qué es JSON y por qué se usa?**
Es un formato de texto con pares `"clave": valor`, por ejemplo `{"nombre": "Juan", "edad": 18}`. Se usa porque es liviano y lo entiende cualquier lenguaje.

**Diferencia entre GET, POST, PUT, PATCH y DELETE**
* GET: consultar.
* POST: crear.
* PUT: modificar todo.
* PATCH: modificar una parte.
* DELETE: eliminar.

**¿Qué diferencia hay entre cliente y servidor?**
El cliente pide (en este trabajo, `cliente.py`). El servidor recibe el pedido, lo procesa y responde (`main.py`).

**¿Qué significa que una API sea Stateless?**
Que el servidor no recuerda los pedidos anteriores: cada pedido trae todo lo necesario.

**Códigos HTTP**
* 200: salió bien.
* 201: se creó algo nuevo.
* 400: los datos vinieron mal.
* 401: no autorizado.
* 404: no se encontró.
* 500: error del servidor.

**¿Qué es un endpoint? Tres ejemplos.**
Es una dirección de la API que hace una tarea:
* `GET /api/estudiantes`: lista los estudiantes.
* `POST /api/estudiantes`: registra uno.
* `DELETE /api/estudiantes/1`: elimina el estudiante 1.

**¿Qué es CRUD?**
Crear (POST), Leer (GET), Actualizar (PUT/PATCH) y Borrar (DELETE).

---

## 3. Situación problemática

Una escuela necesita registrar, consultar, modificar y eliminar estudiantes. Hice una API REST que maneja esos datos.

```
cliente.py  →  HTTP + JSON  →  main.py (API)  →  lista en memoria
```

---

## 4. Crear el servidor y la API

Lo hice en **Python con FastAPI** (el PDF usa Node.js, pero la idea es la misma).

```bash
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
fastapi dev main.py
```

La API queda en `http://127.0.0.1:8000/api/estudiantes`.

| Operación | Método | Endpoint |
|---|---|---|
| Consultar todos | GET | `/api/estudiantes` |
| Consultar uno | GET | `/api/estudiantes/1` |
| Crear | POST | `/api/estudiantes` |
| Modificar completo | PUT | `/api/estudiantes/1` |
| Modificar parcial | PATCH | `/api/estudiantes/1` |
| Eliminar | DELETE | `/api/estudiantes/1` |

Si falta un campo o viene con otro tipo (por ejemplo edad en texto), FastAPI responde solo con **422**. Si un campo viene vacío o la edad es menor a 1, la API responde **400**. Si el id no existe, **404**.

Los datos se guardan en memoria: si se apaga el servidor, se pierden.

---

## 5. Consumir nuestra propia API

Con la API corriendo, en otra terminal:

```bash
env\Scripts\activate
python cliente.py
```

`cliente.py` hace un pedido de cada tipo (consultar, crear, buscar, modificar, eliminar y uno con error) y muestra lo que responde la API.
