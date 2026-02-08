# File Organizer CLI

Herramienta en Python para ordenar archivos de una carpeta según su extensión. Diseñada para practicar manejo de archivos y una CLI clara y segura.

## Funcionalidades
- Lee archivos de una carpeta (no entra en subcarpetas).
- Clasifica por extensión (imágenes, documentos, código, etc.).
- Crea carpetas destino si no existen.
- Modo `--dry-run` para previsualizar sin mover nada.

## Requisitos
- Python 3.8+
- Librería estándar: `argparse`, `pathlib`, `collections`

## Uso
```bash
# Vista previa (no mueve archivos)
python organizer.py --path "C:\\Users\\tu_usuario\\Downloads" --dry-run

# Ejecutar el movimiento
python organizer.py --path "C:\\Users\\tu_usuario\\Downloads"
```

Argumentos:
- `--path`: carpeta a ordenar (por defecto, la carpeta actual).
- `--dry-run`: muestra las acciones sin mover archivos.

## Estructura
```
file-organizer-cli/
├── organizer.py
└── README.md
```

## Decisiones técnicas
- `pathlib` para rutas multiplataforma y operaciones seguras.
- Separación de utilidades para categorías y destino único.

## Qué aprendí
- Diseñar una CLI mínima con mensajes claros.
- Manejo de colisiones y creación de carpetas.
- Validación de rutas y casos límite comunes.

## Ideas de mejora
- Tests unitarios para `get_category` y `unique_destination`.
- Soporte opcional de subcarpetas.
- Configuración de categorías vía JSON.

## Notas
- El script solo organiza archivos en la carpeta indicada (no procesa subcarpetas).

## Licencia
MIT. Ver LICENSE.
