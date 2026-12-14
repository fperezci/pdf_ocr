import argparse
import sys
from pathlib import Path
from time import perf_counter

from pdf_ocr.models.estado_pagina import EstadoPagina
from pdf_ocr.services.analizador_documento import AnalizadorDocumento
from pdf_ocr.services.generador_resumen import GeneradorResumen


class CLI:
    def __init__(
        self,
        analizador: AnalizadorDocumento,
        generador_resumen: GeneradorResumen,
    ):
        self.analizador = analizador
        self.generador_resumen = generador_resumen

    def ejecutar(self) -> int:
        parser = argparse.ArgumentParser(
            description="Diagnostico de documentos PDF candidatos a OCR"
        )

        parser.add_argument(
            "archivos",
            nargs="+",
            type=Path,
            help="Archivos PDF que se desean analizar",
        )

        argumentos = parser.parse_args()

        documentos = []
        errores = 0
        paginas_con_error = 0
        total = len(argumentos.archivos)
        inicio = perf_counter()

        print("Iniciando analisis de documentos...\n")

        for numero, ruta in enumerate(argumentos.archivos, start=1):
            print(f"[{numero}/{total}] Analizando: {ruta.name}", flush=True)

            try:
                documento = self.analizador.analizar(ruta)
                documentos.append(documento)
                paginas_con_error += documento.contar_estado(EstadoPagina.ERROR)

                print(self.generador_resumen.generar_documento(documento))
                print()

            except (ValueError, OSError) as error:
                errores += 1
                print(f"Error: {error}", file=sys.stderr)

        print(self.generador_resumen.generar_general(documentos))
        print(f"Documentos recibidos: {total}")
        print(f"Documentos rechazados: {errores}")
        print(f"Paginas con errores: {paginas_con_error}")
        print(f"Tiempo total de ejecucion: {perf_counter() - inicio:.2f} s")

        return 1 if errores or paginas_con_error else 0
