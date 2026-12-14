from pathlib import Path

import pytest
from pypdf import PdfWriter
from reportlab.pdfgen import canvas

from pdf_ocr.models.estado_pagina import EstadoPagina
from pdf_ocr.services.analizador_documento import AnalizadorDocumento
from pdf_ocr.services.detector_texto import DetectorTexto


@pytest.fixture
def analizador():
    return AnalizadorDocumento(DetectorTexto())


def test_analizar_documento(tmp_path, analizador):
    ruta = tmp_path / "documento.pdf"

    pdf = canvas.Canvas(str(ruta))

    pdf.drawString(50, 750, "Documento con suficiente texto digital para analizar correctamente.")
    pdf.showPage()

    pdf.showPage()
    pdf.save()

    resultado = analizador.analizar(ruta)

    assert resultado.nombre == "documento.pdf"
    assert resultado.total_paginas == 2
    assert resultado.ruta == ruta
    assert resultado.tiempo_segundos > 0

    assert resultado.paginas[0].numero == 1
    assert resultado.paginas[1].numero == 2

    assert resultado.contar_estado(EstadoPagina.TEXTO_DIGITAL) == 1
    assert resultado.contar_estado(EstadoPagina.SIN_CONTENIDO) == 1


def test_archivo_inexistente(analizador):
    with pytest.raises(FileNotFoundError):
        analizador.analizar(Path("inexistente.pdf"))


def test_extension_invalida(tmp_path, analizador):
    ruta = tmp_path / "documento.txt"
    ruta.touch()

    with pytest.raises(ValueError, match="El archivo no es PDF"):
        analizador.analizar(ruta)


def test_pdf_corrupto(tmp_path, analizador):
    ruta = tmp_path / "corrupto.pdf"
    ruta.write_bytes(b"Contenido invalido")

    with pytest.raises(ValueError, match="PDF invalido"):
        analizador.analizar(ruta)


def test_pdf_protegido(tmp_path, analizador):
    ruta = tmp_path / "protegido.pdf"

    escritor = PdfWriter()
    escritor.add_blank_page(width=595, height=842)
    escritor.encrypt("123456")
    escritor.write(ruta)
    escritor.close()

    with pytest.raises(ValueError, match="PDF protegido"):
        analizador.analizar(ruta)


def test_pdf_sin_paginas(tmp_path, analizador):
    ruta = tmp_path / "vacio.pdf"

    escritor = PdfWriter()
    escritor.write(ruta)
    escritor.close()

    with pytest.raises(ValueError, match="PDF sin paginas"):
        analizador.analizar(ruta)
