import os
import re
from pathlib import Path
import shutil

# Ruta de la carpeta con los archivos
carpeta = Path(r"C:/Users/Pedro/OneDrive/Documentos/pythonCursoPowerBi/reportes_ventas_servidor")

# Carpeta de salida
carpeta_normalizada = carpeta / "normalizados"
carpeta_normalizada.mkdir(exist_ok=True)

# Expresiones regulares para varios formatos de fecha
patrones_fecha = [
    re.compile(r"(20\d{2}-\d{2}-\d{2})"),     # YYYY-MM-DD
    re.compile(r"(20\d{2}\.\d{2}\.\d{2})"),   # YYYY.MM.DD
    re.compile(r"(\d{2}-\d{2}-20\d{2})"),     # DD-MM-YYYY
    re.compile(r"(20\d{2}_\d{2}_\d{2})"),     # YYYY_MM_DD
]

def extraer_fecha(nombre):
    for patron in patrones_fecha:
        match = patron.search(nombre)
        if match:
            fecha = match.group(1)
            # Normalizar formatos diferentes
            fecha = fecha.replace(".", "-").replace("_", "-")
            # Si está en formato DD-MM-YYYY → convertir a YYYY-MM-DD
            partes = fecha.split("-")
            if len(partes) == 3 and len(partes[0]) == 2:  # DD-MM-YYYY
                fecha = f"{partes[2]}-{partes[1]}-{partes[0]}"
            return fecha
    return None

# Procesar archivos
for archivo in carpeta.iterdir():
    if archivo.is_file():
        nombre = archivo.name
        fecha = extraer_fecha(nombre)

        if fecha:
            nuevo_nombre = f"Reporte_Ventas_{fecha}.xlsx"
        else:
            # Archivos sin fecha → mantener parte del nombre original
            nuevo_nombre = f"Reporte_Ventas_sin_fecha_{archivo.stem}.xlsx"

        destino = carpeta_normalizada / nuevo_nombre
        shutil.copy2(archivo, destino)
        print(f"✅ {nombre} → {nuevo_nombre}")