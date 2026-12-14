from enum import StrEnum


class EstadoPagina(StrEnum):
    TEXTO_DIGITAL = "texto_digital"
    REQUIERE_OCR = "requiere_ocr"
    REVISION = "revision"
    SIN_CONTENIDO = "sin_contenido"
    ERROR = "error"
