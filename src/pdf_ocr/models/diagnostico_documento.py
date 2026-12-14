from dataclasses import dataclass
from pathlib import Path

from pdf_ocr.models.diagnostico_pagina import DiagnosticoPagina
from pdf_ocr.models.estado_pagina import EstadoPagina


@dataclass(frozen=True)
class DiagnosticoDocumento:
    ruta: Path
    paginas: tuple[DiagnosticoPagina, ...]
    tiempo_segundos: float

    @property
    def nombre(self) -> str:
        return self.ruta.name

    @property
    def total_paginas(self) -> int:
        return len(self.paginas)

    def contar_estado(self, estado: EstadoPagina) -> int:
        return sum(1 for pagina in self.paginas if pagina.estado == estado)

    def obtener_paginas(self, estado: EstadoPagina) -> list[int]:
        return [pagina.numero for pagina in self.paginas if pagina.estado == estado]
