from dataclasses import dataclass

from pdf_ocr.models.estado_pagina import EstadoPagina


@dataclass(frozen=True)
class DiagnosticoPagina:
    numero: int
    estado: EstadoPagina
    cantidad_caracteres: int
    cantidad_imagenes: int
    tiempo_segundos: float
    error: str | None = None
