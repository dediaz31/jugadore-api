# API de jugadores de futbol - version 1.0
from fastapi import FastAPI
from enum import Enum, auto
from pydantic import BaseModel

# 1. ENUM - Las posiciones posibles de un jugador
class PosicionFutbol(Enum):
    PORTERO = auto()
    DEFENSA = auto()
    MEDIOCAMPISTA = auto()
    DELANTERO = auto()
    EXTREMO = auto()

# 2. MODELO - Como es un Jugador
class Jugador(BaseModel):
    id: int
    name: str
    dorsal: int
    fecha_nacimiento: str
    altura: float
    posicion: PosicionFutbol
    equipo: str

# 3. Arrancamos la app
app = FastAPI()

# 4. Lista donde guardamos los jugadores
jugadores = []

# 5. Mapa de endpoints
@app.get("/")
def mapa():
    return {
        "endpoints": {
            "POST /jugadores": "Crear jugador",
            "GET /jugadores/{id}": "Ver un jugador",
            "GET /equipo/{nombre}": "Ver jugadores de un equipo",
            "GET /comparar?id1=1&id2=2": "Comparar dos jugadores"
        }
    }

# 6. Crear jugador
@app.post("/jugadores")
def crear_jugador(jugador: Jugador):
    jugadores.append(jugador)
    return jugador

# 7. show_one_player
def show_one_player(id: int, id2: int) -> Jugador:
    for j in jugadores:
        if j.id == id:
            return j
    return None

@app.get("/jugadores/{id}")
def get_jugador(id: int):
    jugador = show_one_player(id, id)
    if jugador is None:
        return {"error": "Jugador no encontrado"}
    return jugador

# 8. compare_two_players
def compare_two_players(id1: int, id2: int) -> Jugador:
    j1 = show_one_player(id1, id1)
    j2 = show_one_player(id2, id2)
    if j1 and j2:
        if j1.altura >= j2.altura:
            return j1
        return j2
    return None

@app.get("/comparar")
def comparar(id1: int, id2: int):
    resultado = compare_two_players(id1, id2)
    if resultado is None:
        return {"error": "Jugador(es) no encontrado(s)"}
    return resultado

# 9. show_equipo
def show_equipo(jugador: Jugador, jugador2: str) -> str:
    return jugador.equipo

@app.get("/equipo/{nombre}")
def get_equipo(nombre: str):
    return [j for j in jugadores if j.equipo == nombre]