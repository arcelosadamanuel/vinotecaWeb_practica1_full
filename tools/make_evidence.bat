@echo off
setlocal EnableExtensions

REM Create folders
mkdir docs 2>nul
mkdir docs\evidencias_xml 2>nul
mkdir docs\evidencias_json 2>nul

REM Valid cases
py tools\validate_xml.py  > docs\evidencias_xml\valid_OK.txt   2>&1
py tools\validate_json.py > docs\evidencias_json\valid_OK.txt  2>&1

REM Invalid cases (assumes files exist)
py tools\validate_xml.py xml\sample_vinoteca_invalid.xml xml\vinotecaWeb.xsd > docs\evidencias_xml\invalid_DUPLICATE_grape.txt 2>&1
py tools\validate_xml.py xml\sample_vinoteca_invalid_fk.xml xml\vinotecaWeb.xsd > docs\evidencias_xml\invalid_FK_winery.txt 2>&1
py tools\validate_json.py json\sample_vinoteca_invalid.json json\vinotecaWeb.schema.json > docs\evidencias_json\invalid_DUPLICATE_grape.txt 2>&1

echo.
echo Evidencias generadas en la carpeta 'docs\'.
endlocal
