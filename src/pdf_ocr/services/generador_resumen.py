from pdf_ocr.models.diagnostico_documento import DiagnosticoDocumento
from pdf_ocr.models.estado_pagina import EstadoPagina


class GeneradorResumen:
    def generar_documento(self, documento: DiagnosticoDocumento) -> str:
        lineas = [
            f"Documento: {documento.nombre}",
            f"Total paginas: {documento.total_paginas}",
        ]

        for estado in EstadoPagina:
            cantidad = documento.contar_estado(estado)
            lineas.append(f"{estado.value}: {cantidad}")

        for estado in (
            EstadoPagina.REQUIERE_OCR,
            EstadoPagina.REVISION,
            EstadoPagina.ERROR,
        ):
            paginas = documento.obtener_paginas(estado)

            if paginas:
                numeros = ", ".join(map(str, paginas))
                lineas.append(f"Paginas {estado.value}: {numeros}")

        paginas_revision = [
            pagina for pagina in documento.paginas if pagina.estado == EstadoPagina.REVISION
        ]

        if paginas_revision:
            lineas.append("\nDetalle de paginas en revision:")

            for pagina in paginas_revision:
                lineas.append(
                    f" Pagina {pagina.numero:>3} | "
                    f"Caracteres: {pagina.cantidad_caracteres:>5} | "
                    f"Imagenes: {pagina.cantidad_imagenes:>3}"
                )

        lineas.append(f"Tiempo de analisis: {documento.tiempo_segundos:.2f} s")

        return "\n".join(lineas)

    def generar_general(
        self,
        documentos: list[DiagnosticoDocumento],
    ) -> str:

        total_paginas = sum(documento.total_paginas for documento in documentos)

        tiempo_total = sum(documento.tiempo_segundos for documento in documentos)

        estadisticas = {
            estado: sum(documento.contar_estado(estado) for documento in documentos)
            for estado in EstadoPagina
        }

        candidatos_ocr = estadisticas[EstadoPagina.REQUIERE_OCR]

        porcentaje_ocr = candidatos_ocr / total_paginas * 100 if total_paginas > 0 else 0

        lineas = [
            "-" * 45,
            "RESUMEN GENERAL",
            "-" * 45,
            f"Documentos analizados: {len(documentos)}",
            f"Paginas analizadas: {total_paginas}",
        ]

        for estado, cantidad in estadisticas.items():
            lineas.append(f"{estado.value}: {cantidad}")

        lineas.extend(
            [
                f"Tiempo acumulado: {tiempo_total:.2f} s",
                f"Porcentaje candidato OCR: {porcentaje_ocr:.2f}%",
                "-" * 45,
            ]
        )

        return "\n".join(lineas)
