#!/bin/bash

echo "Descargando datos de Gaia, cargando..."

wget "https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync?request=doQuery&lang=ADQL&format=csv&query=SELECT+TOP+50000+Source,Plx,Gmag,BPmag,RPmag+FROM+%22I/355/gaiadr3%22+WHERE+Plx%3E5" -O gaia.csv

echo "Construyendo base de datos..."

python3 constructor_db.py

echo "Generando diagrama HR..."

python3 analisis_visual.py

echo "Proceso completo. Imagen en resultado.png"
