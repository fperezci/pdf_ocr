# PDF OCR

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Version](https://img.shields.io/badge/version-0.1.1-green)
![Tests](https://img.shields.io/badge/tests-22%20passed-brightgreen)
![Code Quality](https://img.shields.io/badge/code%20quality-Ruff-orange)

## 1. Descripción

PDF OCR es una herramienta de línea de comandos (CLI) desarrollada en Python, orientada al diagnóstico automático de documentos PDF para identificar páginas candidatas a reconocimiento óptico de caracteres (OCR).

Su objetivo es facilitar el procesamiento masivo de documentos, identificando cuáles contienen texto extraíble, imágenes escaneadas o contenido mixto.

Actualmente, la aplicación realiza exclusivamente el diagnóstico de documentos, sin ejecutar OCR ni modificar los archivos originales.

## 2. Objetivos

- Automatizar la identificación de documentos escaneados.
- Evitar la revisión manual de grandes cantidades de archivos.
- Identificar páginas candidatas a OCR.
- Reducir el procesamiento innecesario.
- Obtener métricas de rendimiento.
- Preparar documentos para futuros procesos de extracción y análisis de información.

## 3. Características

- Procesamiento de múltiples documentos PDF.
- Diagnóstico individual por página.
- Detección de texto extraíble.
- Detección de imágenes.
- Identificación de contenido potencialmente mixto.
- Resumen individual por documento.
- Resumen general de procesamiento.
- Identificación de páginas candidatas a OCR.
- Detalle de páginas que requieren revisión.
- Medición de tiempos de procesamiento.
- Manejo de errores sin interrumpir el procesamiento completo.
- Procesamiento local.
- Conservación de documentos originales.

## 4. Stack tecnológico

| Tecnología | Versión | Propósito |
|---|---|---|
| Python | 3.14.4 | Lenguaje de programación |
| pypdf | 7.3.1 | Lectura y análisis de PDF |
| ReportLab | 5.1.3 | Generación de documentos de prueba |
| Pillow | 13.0.0 | Generación de imágenes de prueba |
| pytest | 9.2.0 | Pruebas automatizadas |
| Ruff | 0.17.7 | Calidad y formato del código |
| setuptools | — | Empaquetado e instalación |
| Git | — | Control de versiones |

## 5. Requisitos previos

- Python 3.14 o superior.
- pip.
- Soporte para entornos virtuales.
- Git.

Entorno de desarrollo utilizado:

- Windows 11.
- WSL2.
- Ubuntu.
- Visual Studio Code.

## 6. Estructura del proyecto

```text
pdf-ocr/
├── src/
│   └── pdf_ocr/
│       ├── __init__.py
│       ├── main.py
│       ├── models/
│       │   ├── __init__.py
│       │   ├── estado_pagina.py
│       │   ├── diagnostico_pagina.py
│       │   └── diagnostico_documento.py
│       ├── services/
│       │   ├── __init__.py
│       │   ├── detector_texto.py
│       │   ├── analizador_documento.py
│       │   └── generador_resumen.py
│       └── interfaces/
│           ├── __init__.py
│           └── cli.py
├── tests/
│   ├── test_detector_texto.py
│   ├── test_analizador_documento.py
│   ├── test_generador_resumen.py
│   └── test_cli.py
├── docs/
├── samples/
│   ├── input/
│   └── output/
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## 7. Arquitectura

La aplicación utiliza una arquitectura modular con separación de responsabilidades.

```mermaid
flowchart TD
    A[Usuario] --> B[CLI]
    B --> C[AnalizadorDocumento]
    C --> D[DetectorTexto]
    D --> E[pypdf]
    D --> F[DiagnosticoPagina]
    C --> G[DiagnosticoDocumento]
    B --> H[GeneradorResumen]
    H --> I[Resultados]
```

### Responsabilidades

| Componente | Responsabilidad |
|---|---|
| EstadoPagina | Definir los estados de clasificación. |
| DiagnosticoPagina | Representar el diagnóstico individual. |
| DiagnosticoDocumento | Agrupar diagnósticos y obtener estadísticas. |
| DetectorTexto | Analizar y clasificar páginas. |
| AnalizadorDocumento | Coordinar el análisis de un documento. |
| GeneradorResumen | Consolidar estadísticas y generar informes. |
| CLI | Gestionar argumentos y presentar resultados. |
| main.py | Centralizar la creación e inyección de dependencias. |

### Principios de diseño

- Responsabilidad única (SRP).
- Separación de responsabilidades.
- Inyección de dependencias.
- Composition Root.
- Inmutabilidad de los modelos.
- Alta cohesión y bajo acoplamiento.
- Arquitectura incremental.
- Evitar sobreingeniería (YAGNI).

## 8. Reglas de clasificación

El diagnóstico se realiza individualmente por página.

| Estado | Descripción |
|---|---|
| TEXTO_DIGITAL | Contiene suficiente texto extraíble y no se detectan imágenes. |
| REQUIERE_OCR | Contiene imágenes, pero no texto extraíble. |
| REVISION | Contiene poco texto o combina texto con imágenes. |
| SIN_CONTENIDO | No se detecta texto ni imágenes. |
| ERROR | No fue posible analizar la página. |

### Matriz de clasificación

| Caracteres extraíbles | Imágenes | Estado |
|---|---|---|
| 0 | No | SIN_CONTENIDO |
| 0 | Sí | REQUIERE_OCR |
| 1 a 49 | Cualquiera | REVISION |
| 50 o más | No | TEXTO_DIGITAL |
| 50 o más | Sí | REVISION |

El umbral predeterminado es de 50 caracteres, excluyendo espacios y saltos de línea.

Las reglas son heurísticas y no garantizan que una página contenga texto completamente legible.

El umbral puede configurarse mediante el constructor de `DetectorTexto`.

## 9. Instalación

Crear un entorno virtual:

```bash
python3 -m venv .venv
```

Activarlo en Linux o WSL2:

```bash
source .venv/bin/activate
```

### Instalación para usuarios

```bash
pip install .
```

### Instalación para desarrolladores

```bash
pip install -e ".[dev]"
```

### Verificar instalación

```bash
pip check
pdf-ocr --help
```

## 10. Uso

### Analizar un documento

```bash
pdf-ocr documento.pdf
```

### Analizar múltiples documentos

```bash
pdf-ocr documento1.pdf documento2.pdf documento3.pdf
```

### Analizar todos los PDF de una carpeta

```bash
pdf-ocr samples/input/*.pdf
```

### Medir el tiempo de ejecución

```bash
time pdf-ocr samples/input/*.pdf
```

### Guardar el resultado

```bash
pdf-ocr samples/input/*.pdf > diagnostico.txt
```

### Visualizar y guardar simultáneamente

```bash
pdf-ocr samples/input/*.pdf | tee diagnostico.txt
```

### Guardar resultados y errores

```bash
pdf-ocr samples/input/*.pdf 2>&1 | tee diagnostico.txt
```

### Ejecutar como módulo Python

```bash
python -m pdf_ocr.main --help
```

## 11. Ejemplo de diagnóstico

```text
---------------------------------------------
RESUMEN GENERAL
---------------------------------------------
Documentos analizados: 2
Paginas analizadas: 133
texto_digital: 19
requiere_ocr: 102
revision: 12
sin_contenido: 0
error: 0
Tiempo acumulado: 1.14 s
Porcentaje candidato OCR: 76.69%
---------------------------------------------
Documentos recibidos: 2
Documentos rechazados: 0
Paginas con errores: 0
Tiempo total de ejecucion: 1.14 s
```

## 12. Rendimiento

Las primeras pruebas se realizaron utilizando un ThinkPad X280 con WSL2.

| Documentos | Páginas | Tiempo |
|---:|---:|---:|
| 1 | 52 | 0,14 segundos |
| 2 | 133 | 1,17 segundos |

En la segunda medición se obtuvo un rendimiento aproximado de 114 páginas por segundo.

Una extrapolación de dicho rendimiento permite estimar aproximadamente 22 segundos para diagnosticar 2.500 páginas.

Estos resultados son referenciales y no incluyen procesamiento OCR.

El rendimiento depende de:

- Complejidad de los documentos.
- Cantidad de páginas.
- Estructura interna del PDF.
- Cantidad de imágenes.
- Cantidad de texto.
- Recursos del equipo.

Actualmente, el procesamiento es secuencial.

## 13. Manejo de errores

La aplicación contempla los siguientes escenarios:

- Archivo inexistente.
- Extensión incorrecta.
- PDF corrupto.
- PDF cifrado.
- PDF sin páginas.
- Error individual durante el análisis.
- Ausencia de argumentos obligatorios.

Un documento rechazado no impide analizar los documentos restantes.

### Códigos de salida

| Código | Significado |
|---|---|
| 0 | Procesamiento exitoso. |
| 1 | Documentos rechazados o páginas con errores. |
| 2 | Argumentos incorrectos o incompletos. |

Los resultados se informan mediante `stdout` y los errores de documentos mediante `stderr`.

## 14. Seguridad y privacidad

- El procesamiento se realiza localmente.
- No se utilizan servicios externos.
- Los archivos originales no se modifican.
- El texto extraído no se almacena.
- Los documentos utilizados como muestras quedan excluidos de Git.
- No se almacenan credenciales ni información sensible.

## 15. Pruebas automatizadas

El proyecto utiliza pytest para realizar pruebas unitarias y de integración.

Actualmente dispone de 22 pruebas automatizadas.

### Ejecutar todas las pruebas

```bash
pytest -v
```

### Ejecutar en modo resumido

```bash
pytest -q
```

### Ejecutar un archivo específico

```bash
pytest tests/test_detector_texto.py -v
```

### Ejecutar una prueba específica

```bash
pytest tests/test_detector_texto.py::test_requiere_ocr -v
```

### Ejecutar pruebas por coincidencia

```bash
pytest -k "ocr" -v
```

### Ejecutar pruebas fallidas

```bash
pytest --lf
```

### Listar pruebas disponibles

```bash
pytest --collect-only -q
```

### Identificar pruebas lentas

```bash
pytest --durations=5
```

## 16. Calidad de código

```bash
ruff check .
```

Corregir problemas automáticamente:

```bash
ruff check . --fix
```

Formatear código:

```bash
ruff format .
```

Verificar formato:

```bash
ruff format --check .
```

## 17. Gestión de dependencias

| Archivo | Responsabilidad |
|---|---|
| pyproject.toml | Configuración y empaquetado. |
| requirements.txt | Dependencias de producción. |
| requirements-dev.txt | Dependencias de desarrollo. |

Pillow y ReportLab se utilizan directamente en las pruebas automatizadas.

Las versiones de las dependencias directas deben mantenerse sincronizadas.

## 18. Control de versiones

El proyecto utiliza Git, Conventional Commits y versionado semántico.

### Historial de versiones

| Versión | Descripción |
|---|---|
| v0.1.0 | Diagnóstico automático de documentos PDF. |
| v0.1.1 | Estabilización, manejo de errores, pruebas CLI y documentación. |
| v0.2.0 | Procesamiento OCR automático (planificado). |

### Convenciones de commits

| Prefijo | Propósito |
|---|---|
| feat | Nueva funcionalidad. |
| fix | Corrección de errores. |
| docs | Documentación. |
| test | Pruebas automatizadas. |
| refactor | Reestructuración del código. |
| chore | Configuración y mantenimiento. |
| perf | Optimización de rendimiento. |

## 19. Limitaciones conocidas

- No ejecuta OCR en su versión actual.
- No interpreta el contenido semántico de las imágenes.
- No distingue automáticamente logotipos de diagramas.
- Una imagen no necesariamente contiene texto.
- El texto extraíble no garantiza que sea correcto o legible.
- No detecta de manera fiable texto convertido en gráficos vectoriales.
- No calcula la superficie ocupada por imágenes.
- No admite documentos cifrados.
- No incorpora procesamiento paralelo.
- No dispone de exportación estructurada en JSON.
- No garantiza la detección de todas las páginas que necesitan OCR.
- Las dependencias transitivas no se encuentran completamente bloqueadas.

## 20. Hoja de ruta

### v0.1.x — Diagnóstico

- [x] Arquitectura modular.
- [x] Detección de texto.
- [x] Detección de imágenes.
- [x] Clasificación por página.
- [x] Diagnóstico de documentos completos.
- [x] Resumen general.
- [x] Identificación de páginas candidatas.
- [x] Métricas de rendimiento.
- [x] Interfaz CLI.
- [x] Manejo de errores.
- [x] Pruebas automatizadas.
- [x] Documentación.
- [ ] Verificación de instalación limpia de v0.1.1.
- [ ] Publicación de v0.1.1.

### v0.2.0 — Procesamiento OCR

- [ ] Integración con Tesseract.
- [ ] Integración con OCRmyPDF.
- [ ] Procesamiento automático por página.
- [ ] Reconocimiento de contenido mixto.
- [ ] Soporte para español e inglés.
- [ ] Conservación de texto digital existente.
- [ ] Generación segura de documentos procesados.
- [ ] Validación posterior al OCR.
- [ ] Métricas de procesamiento OCR.
- [ ] Pruebas automatizadas.
- [ ] Actualización de documentación.

### Versiones futuras

- [ ] Exportación de diagnósticos a JSON y CSV.
- [ ] Procesamiento paralelo.
- [ ] Estimación de tiempos de OCR.
- [ ] Integración con PDF Merger.
- [ ] Interfaz gráfica.
- [ ] API REST.
- [ ] GitHub Actions.
- [ ] Contenerización mediante Docker.

## 21. Proyectos relacionados

**PDF Merger:** aplicación independiente destinada a unificar documentos PDF, generar índices y crear marcadores de navegación.

Ambas herramientas mantienen responsabilidades y dependencias independientes, permitiendo su futura integración.

## 22. Autor

Felipe Pérez — Desarrollador de software.

## 23. Licencia

Pendiente de definición.