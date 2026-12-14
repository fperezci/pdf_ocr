from time import perf_counter

from pypdf import PageObject

from pdf_ocr.models.diagnostico_pagina import DiagnosticoPagina
from pdf_ocr.models.estado_pagina import EstadoPagina


class DetectorTexto:
    def __init__(self, minimo_caracteres: int = 50):
        self.minimo_caracteres = minimo_caracteres

    def analizar(
        self,
        pagina: PageObject,
        numero: int,
    ) -> DiagnosticoPagina:
        inicio = perf_counter()

        try:
            texto = pagina.extract_text() or ""

            cantidad_caracteres = len("".join(texto.split()))
            cantidad_imagenes = len(pagina.images)

            estado = self._clasificar(
                cantidad_caracteres,
                cantidad_imagenes,
            )

            return DiagnosticoPagina(
                numero=numero,
                estado=estado,
                cantidad_caracteres=cantidad_caracteres,
                cantidad_imagenes=cantidad_imagenes,
                tiempo_segundos=perf_counter() - inicio,
            )

        except Exception as error:
            return DiagnosticoPagina(
                numero=numero,
                estado=EstadoPagina.ERROR,
                cantidad_caracteres=0,
                cantidad_imagenes=0,
                tiempo_segundos=perf_counter() - inicio,
                error=str(error),
            )

    def _clasificar(
        self,
        caracteres: int,
        imagenes: int,
    ) -> EstadoPagina:

        if caracteres == 0:
            if imagenes > 0:
                return EstadoPagina.REQUIERE_OCR

            return EstadoPagina.SIN_CONTENIDO

        if caracteres < self.minimo_caracteres or imagenes > 0:
            return EstadoPagina.REVISION

        return EstadoPagina.TEXTO_DIGITAL
