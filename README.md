# Práctica 1 — XML y JSON Schema (vinotecaWeb)

## Estructura
```
/xml
  ├─ vinotecaWeb.xsd                    # XSD (con xs:key/xs:keyref y xs:unique)
  ├─ sample_vinoteca.xml               # XML válido
  ├─ sample_vinoteca_invalid.xml       # XML inválido (uvas duplicadas en un vino)
  └─ sample_vinoteca_invalid_fk.xml    # XML inválido (wineryId inexistente, FK rota)

/json
  ├─ vinotecaWeb.schema.json           # JSON Schema (Draft 2020-12)
  ├─ sample_vinoteca.json              # JSON válido
  └─ sample_vinoteca_invalid.json      # JSON inválido (grapeIds duplicados)

/tools
  ├─ validate_xml.py                   # Valida XML→XSD (lxml)
  ├─ validate_json.py                  # Valida JSON→Schema (puede mostrar DeprecationWarning)
  ├─ validate_json_noref.py            # Valida JSON→Schema (sin RefResolver; sin warning)
  ├─ run_all_validation.py             # Lanza validaciones por defecto (XML y JSON)
  └─ make_evidence.bat                 # Windows: genera evidencias en /docs

/docs
  /evidencias_xml
    └─ README.txt
  /evidencias_json
    └─ README.txt
requirements.txt
```

## Requisitos
- Python 3.9+
- Instalar dependencias:
  ```bat
  py -m pip install -r requirements.txt
  ```

## Validación rápida
```bat
py tools\run_all_validation.py
```
Salida esperada:
```
XML válido ✓
JSON válido ✓
Finished with exit code 0
```

## Generar evidencias para la memoria (Windows)
```bat
py tools\make_evidence.bat
```
Esto creará en `/docs/`:
```
evidencias_xml\valid_OK.txt
evidencias_xml\invalid_DUPLICATE_grape.txt
evidencias_xml\invalid_FK_winery.txt
evidencias_json\valid_OK.txt
evidencias_json\invalid_DUPLICATE_grape.txt
```

> Si quieres evitar el aviso de `RefResolver`:
```bat
py tools\validate_json_noref.py > docs\evidencias_json\valid_OK.txt 2>&1
```
