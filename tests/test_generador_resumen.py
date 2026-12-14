from pathlib import Path

import pytest

from pdf_ocr.models.diagnostico_documento import DiagnosticoDocumento
from pdf_ocr.models.diagnostico_pagina import DiagnosticoPagina
from pdf_ocr.models.estado_pagina import EstadoPagina
from pdf_ocr.services.generador_resumen import GeneradorResumen


@pytest.fixture
def generador():
    return GeneradorResumen()


def crear_documento(nombre, estados, tiempo=1.0):
    paginas = tuple(
        DiagnosticoPagina(
            numero=numero,
            estado=estado,
            cantidad_caracteres=0,
            cantidad_imagenes=0,
            tiempo_segundos=0.1,
        )
        for numero, estado in enumerate(estados, start=1)
    )

    return DiagnosticoDocumento(
        ruta=Path(nombre),
        paginas=paginas,
        tiempo_segundos=tiempo,
    )


def test_resumen_documento(generador):
    documento = crear_documento(
        "documento.pdf",
        [
            EstadoPagina.TEXTO_DIGITAL,
            EstadoPagina.REQUIERE_OCR,
            EstadoPagina.REVISION,
        ],
    )

    resultado = generador.generar_documento(documento)

    assert "Documento: documento.pdf" in resultado
    assert "Total paginas: 3" in resultado
    assert "texto_digital: 1" in resultado
    assert "requiere_ocr: 1" in resultado
    assert "revision: 1" in resultado
    assert "Tiempo de analisis: 1.00 s" in resultado


def test_resumen_general(generador):
    documento1 = crear_documento(
        "documento1.pdf",
        [
            EstadoPagina.TEXTO_DIGITAL,
            EstadoPagina.REQUIERE_OCR,
        ],
        tiempo=1.5,
    )

    documento2 = crear_documento(
        "documento2.pdf",
        [
            EstadoPagina.REQUIERE_OCR,
            EstadoPagina.SIN_CONTENIDO,
        ],
        tiempo=2.5,
    )

    resultado = generador.generar_general([documento1, documento2])

    assert "Documentos analizados: 2" in resultado
    assert "Paginas analizadas: 4" in resultado
    assert "texto_digital: 1" in resultado
    assert "requiere_ocr: 2" in resultado
    assert "sin_contenido: 1" in resultado
    assert "Tiempo acumulado: 4.00 s" in resultado
    assert "Porcentaje candidato OCR: 50.00%" in resultado


def test_resumen_sin_documentos(generador):
    resultado = generador.generar_general([])

    assert "Documentos analizados: 0" in resultado
    assert "Paginas analizadas: 0" in resultado
    assert "Porcentaje candidato OCR: 0.00%" in resultado


def test_resumen_con_errores(generador):
    documento = crear_documento(
        "documento.pdf",
        [
            EstadoPagina.ERROR,
            EstadoPagina.REVISION,
        ],
    )

    resultado = generador.generar_general([documento])

    assert "error: 1" in resultado
    assert "revision: 1" in resultado
    assert "Porcentaje candidato OCR: 0.00%" in resultado
