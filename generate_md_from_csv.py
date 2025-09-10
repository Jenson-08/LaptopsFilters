#!/usr/bin/env python3
# generate_md_from_csv.py
# Uso: python generate_md_from_csv.py path/to/laptops.csv
# Genera archivos markdown en content/laptops/

import csv
import os
import sys
import re
from pathlib import Path
import unicodedata

def slugify(value):
    # slug simple: elimina tildes, minúsculas, reemplaza no-alfa por guiones
    value = str(value)
    value = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode('ascii')
    value = value.lower()
    value = re.sub(r'[^a-z0-9]+', '-', value).strip('-')
    return value or 'item'

def normalize_key(k):
    # normaliza nombre de columna a key YAML: minúsculas y guiones bajos
    return re.sub(r'\s+', '_', k.strip().lower())

def safe_value(v):
    if v is None:
        return ''
    return v.strip()

def should_ignore(header):
    """Devuelve True si la columna parece ser numérica (num, número, no, etc.)"""
    h = unicodedata.normalize('NFKD', header).encode('ascii','ignore').decode('ascii')  # quita tildes
    h = h.strip().lower()
    return "num" in h or h in {"no", "n"}  # atrapa "num", "numero", "número", "no", "n"

def main(csv_path):
    csv_path = Path(csv_path)
    if not csv_path.exists():
        print("CSV file not found:", csv_path)
        return

    out_dir = Path('content/laptops')
    out_dir.mkdir(parents=True, exist_ok=True)

    with csv_path.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        # filtrar encabezados válidos
        headers = [h for h in reader.fieldnames if not should_ignore(h)]
        header_map = {h: normalize_key(h) for h in headers}

        for row in reader:
            data = {}
            for orig_k in headers:
                nk = header_map[orig_k]
                data[nk] = safe_value(row[orig_k])

            # slug: prefer model or combination brand+model
            preferred = data.get('model') or data.get('name') or (data.get('brand','') + '-' + data.get('model',''))
            slug_base = slugify(preferred)
            outfile = out_dir / f"{slug_base}.md"
            count = 1
            while outfile.exists():
                outfile = out_dir / f"{slug_base}-{count}.md"
                count += 1

            # front-matter YAML
            fm_lines = ['---']
            for k, v in data.items():
                safe = str(v).replace('"', '\\"')
                fm_lines.append(f'{k}: "{safe}"')
            fm_lines.append('---\n')

            # cuerpo: tabla con info
            body_lines = []
            body_lines.append(f"# {data.get('title') or data.get('model') or data.get('name') or 'Laptop'}\n")
            body_lines.append("## Especificaciones\n")
            for k, v in data.items():
                if v:
                    body_lines.append(f"- **{k.replace('_',' ').title()}**: {v}")
            body_lines.append("\n---\n")
            body_lines.append("Descripción breve:\n\n")
            body_lines.append(data.get('description','') or "Sin descripción.")

            # escribir archivo
            with outfile.open('w', encoding='utf-8') as out:
                out.write("\n".join(fm_lines))
                out.write("\n".join(body_lines))

            print("Generado:", outfile)

    print("Proceso finalizado. Archivos creados en:", out_dir.resolve())

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python generate_md_from_csv.py path/to/laptops.csv")
    else:
        main(sys.argv[1])
