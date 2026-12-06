"""Convierte la hoja individual de un Excel en data/terrenos.js.
Uso: python actualizar_base.py archivo.xlsx
Requiere: pip install openpyxl. El archivo Excel de entrada no se modifica.
"""
import json, sys, math
from pathlib import Path
from openpyxl import load_workbook

if len(sys.argv) != 2:
    sys.exit('Uso: python actualizar_base.py archivo.xlsx')
source = Path(sys.argv[1])
w = load_workbook(source, data_only=True, read_only=True)
if 'TERRENOSFINAL4' not in w.sheetnames:
    sys.exit('No existe la hoja TERRENOSFINAL4. Conserva ese nombre en Excel.')
rows = w['TERRENOSFINAL4'].iter_rows(values_only=True)
headers = list(next(rows))
required = ['ID','Nombre','Metraje','Valor','Rural- Urbano','Alcantarillado','Servicios Basicos','Plano - Irregular','Parroquia','Valor por m2','URL']
missing = [h for h in required if h not in headers]
if missing:
    sys.exit('Faltan columnas: '+', '.join(missing))
records=[]; ids=set()
allowed={'El Batan','El Valle','Ricaurte','San Joaquin','Santa Isabel','Tarqui','Turi'}
for row in rows:
    r=dict(zip(headers,row)); ident=r.get('ID')
    if ident is None: continue
    if str(ident) in ids: sys.exit(f'ID duplicado: {ident}')
    ids.add(str(ident))
    if r.get('Parroquia') not in allowed: sys.exit(f"Ubicación desconocida en ID {ident}: {r.get('Parroquia')}. Actualiza el código del sitio antes de añadirla.")
    for key in ['Metraje','Valor','Valor por m2']:
        v=r.get(key)
        if v is not None and (not isinstance(v,(int,float)) or not math.isfinite(v) or v<0):
            sys.exit(f'Valor no numérico o negativo en ID {ident}, columna {key}: {v}')
    for key,allowed_values in [('Rural- Urbano',{'Rural','Urbano'}),('Alcantarillado',{'Si','No'}),('Servicios Basicos',{'Si','No'}),('Plano - Irregular',{'Plano','Irregular'})]:
        if r.get(key) not in allowed_values and r.get(key) is not None:
            sys.exit(f"Valor no reconocido en ID {ident}, columna {key}: {r.get(key)}")
    records.append({k:r.get(k) for k in required})
if not records: sys.exit('La hoja no contiene registros con ID.')
out=Path(__file__).parent/'data'/'terrenos.js'
out.write_text('window.TERRENOS = '+json.dumps(records,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
print(f'Listo: {len(records)} registros guardados en {out}. El Excel de origen no fue modificado.')
