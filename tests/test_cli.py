import sys

import pytest
from reportlab.pdfgen import canvas

from pdf_ocr.main import main
from pdf_ocr.services.detector_texto import DetectorTexto


def crear_pdf(ruta):
    pdf = canvas.Canvas(str(ruta))
    pdf.drawString(50, 750, "Documento con suficiente texto digital para analizar correctamente.")
    pdf.showPage()
    pdf.save()


def test_cli_ejecucion_exitosa(tmp_path, monkeypatch, capsys):
    ruta = tmp_path / "documento.pdf"
    crear_pdf(ruta)

    monkeypatch.setattr(sys, "argv", ["pdf-ocr", str(ruta)])

    resultado = main()
    captura = capsys.readouterr()

    assert resultado == 0
    assert "Documentos analizados: 1" in captura.out
    assert "Documentos rechazados: 0" in captura.out
    assert "Paginas con errores: 0" in captura.out


def test_cli_archivo_inexistente(tmp_path, monkeypatch, capsys):
    ruta = tmp_path / "inexistente.pdf"

    monkeypatch.setattr(sys, "argv", ["pdf-ocr", str(ruta)])

    resultado = main()
    captura = capsys.readouterr()

    assert resultado == 1
    assert "Archivo no encontrado" in captura.err
    assert "Documentos rechazados: 1" in captura.out


def test_cli_procesamiento_parcial(tmp_path, monkeypatch, capsys):
    valido = tmp_path / "valido.pdf"
    invalido = tmp_path / "invalido.pdf"

    crear_pdf(valido)

    monkeypatch.setattr(sys, "argv", ["pdf-ocr", str(invalido), str(valido)])

    resultado = main()
    captura = capsys.readouterr()

    assert resultado == 1
    assert "Documentos analizados: 1" in captura.out
    assert "Documentos recibidos: 2" in captura.out
    assert "Documentos rechazados: 1" in captura.out


def test_cli_error_por_pagina(tmp_path, monkeypatch, capsys):
    ruta = tmp_path / "documento.pdf"
    crear_pdf(ruta)

    def simular_error(self, caracteres, imagenes):
        raise ValueError("Error simulado")

    monkeypatch.setattr(DetectorTexto, "_clasificar", simular_error)

    monkeypatch.setattr(sys, "argv", ["pdf-ocr", str(ruta)])

    resultado = main()
    captura = capsys.readouterr()

    assert resultado == 1
    assert "Documentos rechazados: 0" in captura.out
    assert "Paginas con errores: 1" in captura.out


def test_cli_sin_argumentos(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["pdf-ocr"])

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
