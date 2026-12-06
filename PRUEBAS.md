# Pruebas realizadas

Se comparó la hoja individual `TERRENOSFINAL4` con los datos integrados y se verificaron 195 registros: 163 rurales y 32 urbanos. Sus siete ubicaciones coinciden con las indicadas. En esta base, todos los valores de la columna `Valor por m2` concuerdan con precio / superficie con una tolerancia de 0,05 USD/m². Las medianas independientes son: precio 140.000 USD, superficie 1.436 m² y precio por m² 81,40 USD.

Se ejecutaron pruebas de interacción y cálculos en un entorno DOM simulado, usando sustitutos de las bibliotecas del mapa y gráficos:

- Selección de Turi y El Valle: 50 registros.
- Añadiendo zona urbana, servicios y terreno plano: un registro, ID 153, que coincide con el Excel.
- Un mínimo de precio demasiado alto: cero resultados y guion como mediana.
- Búsqueda rural, presupuesto de hasta 100.000 USD, servicios, alcantarillado y terreno plano: 20 registros, comprobando cada requisito y puntuación.
- Añadir dos terrenos al comparador y retirar uno; favoritos, paginación y botón de escala.
- Preparación de datos de dispersión (195 registros sin filtros) y tabla de cuartiles (siete ubicaciones); reducción de datos en el gráfico cuando se filtra.
- Conversión de la copia del Excel mediante `actualizar_base.py` y comprobación de sintaxis del JavaScript.

Limitación: el entorno no disponía de navegador gráfico y el intento de instalarlo fue rechazado por el servidor de descarga. Por ello no se verificaron visualmente la disposición en escritorio o celular, la interacción real con Leaflet, las descargas de calles de OpenStreetMap, ni el dibujo final de los gráficos en un navegador. Tampoco se creó ni publicó un repositorio real de GitHub Pages. Conviene abrir `index.html` en Chrome o Firefox y comprobar estas funciones antes de entregar el enlace.
