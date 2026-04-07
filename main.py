from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Base de datos simulada
libros_db = {
    0: "El principito",
    1: "Cien años de soledad"
}

# GET básico
@app.get("/libros")
def obtener_libros():
    return {"mensaje": "Lista de libros", "data": libros_db}


# GET con ID (puede fallar)
@app.get("/libro/{id_libro}")
def obtener_libro(id_libro: int):
    return {"libro": libros_db[id_libro]}


# GET con validación (404)
@app.get("/libro-validado/{id_libro}")
def obtener_libro_validado(id_libro: int):
    if id_libro in libros_db:
        return {"libro": libros_db[id_libro]}
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "id": id_libro,
                "mensaje": "Libro no encontrado"
            }
        )


# POST con parámetros
@app.post("/agregar-libro")
def agregar_libro(nombre_libro: str):
    nuevo_id = len(libros_db)
    libros_db[nuevo_id] = nombre_libro
    return {"id": nuevo_id, "nombre": nombre_libro}


# Modelo
class LibroRespuesta(BaseModel):
    id: int
    nombre: str
    disponible: bool


# POST con modelo
@app.post("/crear-libro-modelo", response_model=LibroRespuesta, status_code=201)
def crear_libro_modelo(nombre_libro: str):
    nuevo_id = len(libros_db)
    libros_db[nuevo_id] = nombre_libro
    return {"id": nuevo_id, "nombre": nombre_libro, "disponible": True}


# Modelo con validación
class LibroValidado(BaseModel):
    id: int = Field(ge=0)
    nombre: str = Field(min_length=3)


# Entrada JSON
class LibroEntrada(BaseModel):
    nombre: str
    cantidad: int


# POST con JSON
@app.post("/crear-libro-json", response_model=LibroValidado, status_code=201)
def crear_libro_json(libro: LibroEntrada):
    nuevo_id = len(libros_db)
    libros_db[nuevo_id] = libro.nombre
    return {"id": nuevo_id, "nombre": libro.nombre}