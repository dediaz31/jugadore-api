from fastapi import FastAPI
from enum import Enum, auto
from pydantic import BaseModel

class PosicionFutbol(Enum):
    PORTERO = auto()
    DEFENSA = auto()
    MEDIOCAMPISTA = auto()
    DELANTERO = auto()
    EXTREMO = auto()