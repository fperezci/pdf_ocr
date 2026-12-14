from pdf_ocr.interfaces.cli import CLI
from pdf_ocr.services.analizador_documento import AnalizadorDocumento
from pdf_ocr.services.detector_texto import DetectorTexto
from pdf_ocr.services.generador_resumen import GeneradorResumen


def main() -> int:
    detector = DetectorTexto()
    analizador = AnalizadorDocumento(detector)
    generador_resumen = GeneradorResumen()

    cli = CLI(analizador, generador_resumen)

    return cli.ejecutar()


if __name__ == "__main__":
    raise SystemExit(main())
