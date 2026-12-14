from io import BytesIO

import pytest
from PIL import Image
from pypdf import PdfReader
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

from pdf_ocr.models.estado_pagina import EstadoPagina
from pdf_ocr.services.detector_texto import DetectorTexto


def crear_pagina(texto="", incluir_imagen=False):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)

    if texto:
        pdf.drawString(50, 750, texto)

    if incluir_imagen:
        imagen = Image.new("RGB", (400, 300), color="gray")

        pdf.drawImage(ImageReader(imagen), 50, 300, width=400, height=300)

    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    return PdfReader(buffer).pages[0]


@pytest.fixture
def detector():
    return DetectorTexto()


def test_texto_digital(detector):
    pagina = crear_pagina(
        texto="Este documento contiene suficiente texto digital para ser clasificado."
    )

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.TEXTO_DIGITAL
    assert resultado.cantidad_caracteres >= 50
    assert resultado.cantidad_imagenes == 0


def test_requiere_ocr(detector):
    pagina = crear_pagina(incluir_imagen=True)

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.REQUIERE_OCR
    assert resultado.cantidad_caracteres == 0
    assert resultado.cantidad_imagenes == 1


def test_contenido_mixto(detector):
    pagina = crear_pagina(
        texto="Este documento contiene texto digital y una imagen incorporada.",
        incluir_imagen=True,
    )

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.REVISION


def test_texto_insuficiente(detector):
    pagina = crear_pagina(texto="Anexo 01")

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.REVISION


def test_pagina_vacia(detector):
    pagina = crear_pagina()

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.SIN_CONTENIDO


def test_error_extraccio(detector, monkeypatch):
    pagina = crear_pagina()

    def simular_error():
        raise ValueError("Error simulado")

    monkeypatch.setattr(pagina, "extract_text", simular_error)

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.ERROR
    assert resultado.error == "Error simulado"


def test_umbral_personalizado():
    detector = DetectorTexto(minimo_caracteres=5)
    pagina = crear_pagina(texto="Anexo 01")

    resultado = detector.analizar(pagina, 1)

    assert resultado.estado == EstadoPagina.TEXTO_DIGITAL
