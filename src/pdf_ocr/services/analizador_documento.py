from pathlib import Path
from time import perf_counter

from pypdf import PdfReader
from pypdf.errors import PdfReadError

from pdf_ocr.models.diagnostico_documento import DiagnosticoDocumento
from pdf_ocr.services.detector_texto import DetectorTexto


class AnalizadorDocumento:
    def __init__(self, detector: DetectorTexto):
        self.detector = detector

    def analizar(self, ruta: Path) -> DiagnosticoDocumento:
        inicio = perf_counter()

        self._validar_archivo(ruta)

        try:
            with ruta.open("rb") as archivo:
                lector = PdfReader(archivo)

                if lector.is_encrypted:
                    raise ValueError(f"PDF protegido: {ruta.name}")

                paginas = tuple(
                    self.detector.analizar(pagina, numero)
                    for numero, pagina in enumerate(lector.pages, start=1)
                )

                if not paginas:
                    raise ValueError(f"PDF sin paginas: {ruta.name}")

        except PdfReadError as error:
            raise ValueError(f"PDF invalido: {ruta.name}") from error

        return DiagnosticoDocumento(
            ruta=ruta,
            paginas=paginas,
            tiempo_segundos=perf_counter() - inicio,
        )

    def _validar_archivo(self, ruta: Path) -> None:
        if not ruta.is_file():
            raise FileNotFoundError(f"Archivo no encontrado: {ruta}")

        if ruta.suffix.lower() != ".pdf":
            raise ValueError(f"El archivo no es PDF: {ruta.name}")
