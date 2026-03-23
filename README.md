# Proyecto: Arqueología galáctica con Gaia DR3

## Descripción

Este proyecto construye un pipeline reproducible que descarga datos fotométricos del DR3 de Gaia, los almacena en una base de datos SQLite y genera un diagrama HR con el fin de analizar propiedades físicas de las estrellas.

## Estructura del Proyecto

- pipeline.sh: Automatiza todo el flujo de trabajo
- constructor_db.py: Procesa el archivo CSV y crea la base de datos en SQLite
- analisis_visual.py: Genera el diagrama HR
- resultado.png: Imagen final generada

## Datos usados

Se utilizaron datos fotométricos incluyendo magnitudes de unas 50 000 estrellas en bandas BP, RP y G. Estos datos permiten estimar el color estelar definido como (BP-RP) donde BP corresponde a la banda azul y RP a la roja del espectro, El color estelar es el indicador de temperatura superficial de la estrella, esto porque se pueden aproximar a cuerpos negros por su manera de radiar energía. 

Aplicando el módulo de distancia es posible calcular la magnitud absoluta en banda G, la cual está directamente relacionada con la luminosidad intrínseca de la estrella.

## Resultado

![Diagrama HR](resultado.png)


## Análisis físico

En la gráfica es posible observar la Secuencia Principal de estrellas, donde aquellas más calientes y luminosas están en la parte superior izquierda (menor BP-RP). A medida que las estrellas se enfrían se desplazan hacia la parte inferior derecha.

El diagrama muestra dos ramas en la parte superior de la secuencia principal, donde la derecha corresponde a las Gigantes Rojas caracterizadas por una menor temperatura superficial pero muy luminosas.

Se puede visualizar también una gran poblacion en la parte inferior de la gráfica que corresponden a estrellas poco luminosas pero con múltiples valores de temperatura superficial yendo desde enanas blancas (aquellas mas a la izquierda) hasta Enanas Rojas.

Finalmente a partir de la distribución de estrellas se puede concluir que la muestra tomada reproduce bien la secuencia principal. Además deducir que en la población estudiada las estrellas gigantes y super gigantes no son tan comunes tal como lo predice el modelo de evolución estelar.   

