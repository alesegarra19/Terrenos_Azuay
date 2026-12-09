# Terrenos Azuay: guía paso a paso

## 1. Abrir la página

1. Descarga el ZIP y haz clic derecho sobre él. Selecciona **Extraer todo** y luego **Extraer**.
2. Entra a la carpeta extraída `Terrenos_Azuay`.
3. Haz doble clic en `index.html`. La página se abrirá en tu navegador. No necesitas instalar Python ni un servidor para abrirla.
4. Para que aparezcan las calles del mapa necesitas internet. Los límites, las funciones, los datos, Leaflet y Chart.js están incluidos en los archivos. Sin internet el fondo de calles no se descargará, pero los polígonos deberían seguir visibles.

## 2. Qué hace cada archivo

- `index.html`: portada y enlaces principales.
- `explorar.html` y `explorar.js`: mapa, filtros, catálogo y selección de terrenos.
- `comparador.html` y `comparador.js`: tabla, gráficos de precios y superficie, y comparación de los terrenos seleccionados.
- `estadistica.html`: análisis con pestañas internas, gráficos, regresión, residuos y función de costo. Lee la misma base `data/terrenos.js` que las otras páginas.
- `estilos.css`: estilos compartidos por Exploración y el comparador; la portada y Estadística también tienen estilos dentro de sus archivos.
- `app.js`: archivo de una versión anterior; las páginas actuales no lo cargan.
- `data/terrenos.js`: copia de los registros que utiliza la página, en formato JavaScript. El campo «Valor por m2» proviene del Excel y no se recalcula al abrir.
- `data/base_original.xlsx`: copia del Excel recibido. La aplicación utiliza `terrenos.js`, no lee automáticamente este Excel.
- `data/limites.js`: polígonos geográficos y nombres preparados para el mapa.
- `vendor/leaflet.js` y `vendor/leaflet.css`: biblioteca de mapas Leaflet 1.9.4.
- `vendor/chart.umd.js`: biblioteca Chart.js 4.4.7 utilizada por el comparador. Estadística incluye una copia de Chart.js en su HTML; sus cajas se generan con SVG y JavaScript.
- `actualizar_base.py`: utilidad opcional para convertir un Excel nuevo a `data/terrenos.js`; no es necesaria para ver la página.
- `INSTRUCCIONES.md`: esta guía.

## 3. Editar en Visual Studio Code

1. Abre Visual Studio Code.
2. Selecciona **Archivo > Abrir carpeta** y elige `Terrenos_Azuay`.
3. En el panel izquierdo abre `index.html` para la portada; `explorar.html` y `explorar.js` para el mapa y los filtros; `comparador.html` y `comparador.js` para la comparación; o `estadistica.html` para los gráficos y el análisis.
4. Guarda con **Ctrl + S**.
5. Vuelve al navegador y pulsa **F5** para ver los cambios.
6. Para que se vean en la página publicada, sube también los archivos modificados a GitHub.

## 4. Subir a GitHub Pages

1. Entra a https://github.com e inicia sesión. Pulsa el signo **+** y **New repository**.
2. Escribe un nombre, por ejemplo `terrenos-azuay`. Selecciona **Public** si quieres que cualquier persona pueda ver el sitio y el código, y pulsa **Create repository**.
3. En el repositorio, selecciona **Add file > Upload files**. En algunos repositorios nuevos aparece primero **uploading an existing file**.
4. Abre la carpeta `Terrenos_Azuay` en tu computadora. Selecciona **su contenido**, incluyendo `index.html`, `explorar.html`, `explorar.js`, `comparador.html`, `comparador.js`, `estadistica.html`, `estilos.css`, las carpetas `data` y `vendor`, y los demás archivos. Arrástralos al área de GitHub. No subas solamente la carpeta que los contiene: `index.html` debe quedar visible en la raíz del repositorio. Si tu navegador no admite arrastrar carpetas, usa GitHub Desktop o sube los archivos respetando las rutas `data/` y `vendor/`.
5. Pulsa **Commit changes** y espera a que termine la carga.
6. En el repositorio entra en **Settings > Pages**.
7. En **Build and deployment > Source**, elige **Deploy from a branch**.
8. En **Branch**, elige `main` y la carpeta **/(root)**. Pulsa **Save**.
9. Espera unos minutos y vuelve a **Settings > Pages**. Cuando termine, aparecerá la dirección del sitio. Habitualmente tendrá esta forma: `https://TU-USUARIO.github.io/terrenos-azuay/`.
10. Si aún no aparece, revisa la pestaña **Actions** para ver si el proceso terminó o mostró un error. Comprueba que `index.html` esté en la raíz y que elegiste la rama correcta.

GitHub explica el proceso en https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site.

**Al publicar un repositorio público, cualquiera podrá acceder a los archivos publicados, incluidos el Excel, los nombres, enlaces y datos que contenga.** Comprueba que quieres compartirlos antes de subirlo.

## 5. Actualizar la base con un Excel

La página no cambia automáticamente al modificar `base_original.xlsx`. Para actualizarla:

1. En Excel edita una copia de tu archivo. Conserva el nombre de la hoja `TERRENOSFINAL4` y los encabezados originales exactamente como están.
2. Conserva un ID único por registro. Usa las mismas ubicaciones originales: `El Batan`, `El Valle`, `Ricaurte`, `San Joaquin`, `Santa Isabel`, `Tarqui` y `Turi`. Para nuevas ubicaciones será necesario ampliar el código, los colores y la cartografía.
3. Para las columnas de servicios y alcantarillado escribe `Si` o `No`; en topografía, `Plano` o `Irregular`; en zona, `Rural` o `Urbano`. Los datos faltantes pueden quedar vacíos.
4. Revisa la columna `Valor por m2`: si utilizas fórmulas, vuelve a calcular en Excel y guarda el libro. El conversor usa los resultados guardados de las fórmulas. Comprueba que coincidan con `Valor / Metraje` cuando corresponda.
5. Instala Python y, solo la primera vez, abre la terminal de VS Code y ejecuta `python -m pip install openpyxl` (en Windows, prueba `py -m pip install openpyxl` si `python` no funciona).
6. Guarda el Excel nuevo dentro de la carpeta del proyecto con el nombre sencillo `nueva_base.xlsx`.
7. Con la carpeta del proyecto abierta en VS Code, selecciona **Terminal > Nuevo terminal** y ejecuta `python actualizar_base.py nueva_base.xlsx` (o `py actualizar_base.py nueva_base.xlsx`).
8. Si aparece un error, corrige lo que indica y vuelve a ejecutar el comando. Si termina correctamente, habrá actualizado `data/terrenos.js` sin modificar tu Excel.
9. Abre o recarga `index.html`, Explora terrenos, el comparador y Estadística para comprobar filtros y cantidades. Para actualizar la página publicada, sube el nuevo `data/terrenos.js` a la misma ruta de GitHub y realiza un commit. Si quieres que el Excel de respaldo también cambie, reemplázalo por separado en `data/base_original.xlsx`.

## 6. Cómo se calculan los resultados

- Los filtros de Explora terrenos se combinan: cada resultado debe cumplir todas las condiciones activas. Los filtros se conservan durante la sesión y afectan al comparador y a Estadística.
- Pulsa «Comparar» en las tarjetas y abre el comparador. Puedes añadir otros registros de la base. Los seleccionados que no cumplen los filtros quedan guardados, pero no entran en la tabla, el gráfico ni las conclusiones hasta que vuelvan a cumplirlos.
- El comparador muestra gráficos de precio total y superficie, la tabla y una conclusión automática. Calcula las diferencias de precio y superficie entre cada pareja de terrenos; si hay muchas parejas, se consultan por páginas. El texto utiliza los filtros y los terrenos elegidos, e incluye ubicación, zona, servicios, alcantarillado y topografía. Si hay empates, se muestran todos; los valores faltantes no se inventan.
- Las medianas y cuartiles usan los datos numéricos disponibles y la interpolación lineal. En el boxplot los bigotes llegan al dato más extremo dentro de 1,5 veces el rango intercuartílico; los puntos exteriores son posibles valores atípicos.
- En Estadística, el estudio principal utiliza metraje (X) y valor (Y). Las pestañas internas organizan variación, relación y residuos, error medio cuadrático, residuos y predicción, ajuste y gráficos por ubicación. Las variables se eligen en Relación y residuos; los indicadores de error están en Error medio cuadrático. Los dos gráficos por ubicación responden a los filtros; las variables X/Y y θ no los modifican.
- La varianza, desviación estándar y covarianza son muestrales y usan n − 1. El coeficiente de variación requiere al menos dos datos y una media positiva. Pearson y la regresión utilizan pares completos.
- EMC es el promedio de los residuos al cuadrado; la función de costo es J = EMC / 2. Las barras ajustan la misma recta y el botón de mejor modelo minimiza J para las variables y filtros elegidos.
- La prueba predictiva está en la sección desplegable de Relación y residuos. Divide los pares reproduciblemente en grupos de ajuste y prueba, manteniendo juntos los registros con el mismo enlace de anuncio. Es una sola división y no garantiza la precisión para futuros terrenos.
- Favoritos se guardan en el navegador y dispositivo utilizados; los filtros y la selección para comparar duran la sesión, si el navegador permite el almacenamiento.

## 7. Fuentes y limitaciones del mapa

- Las parroquias rurales y las partes que conforman el cantón Santa Isabel se obtuvieron de la capa «Parroquias del Ecuador», que declara como origen cartografía del INEC: https://services7.arcgis.com/iFGeGXTAJXnjq0YN/ArcGIS/rest/services/Parroquias_del_Ecuador/FeatureServer/0. Se han redondeado las coordenadas a cuatro decimales. La capa excluye parroquias urbanas de las principales ciudades.
- Para El Batán se utilizó la geometría de `raw/parraquias_urbanas.geojson` del proyecto https://github.com/wf-farez/poblacion-cuenca. El repositorio describe ese archivo como límites de las 15 parroquias urbanas. El Ayuntamiento de Cuenca identifica a El Batán como parroquia urbana: https://www.cuenca.gob.ec/node/8780. No se ha podido verificar una licencia explícita para esa geometría; verifica los permisos de reutilización antes de una publicación pública.
- Las calles de fondo se obtienen de OpenStreetMap: https://www.openstreetmap.org/copyright. Requieren internet y dependen de la disponibilidad del servicio.
- Las capas pueden tener fechas, escala y precisión diferentes. Son una referencia visual, no prueban linderos legales ni delimitan cada propiedad. En Santa Isabel se agrupan sus polígonos a nivel cantonal sin asignar una parroquia a los anuncios. En el Excel no hay coordenadas, por lo que no se muestran puntos de terrenos.
- Los anuncios, precios y características provienen de la base proporcionada y pueden cambiar o contener errores; verifica la información con el anunciante.

- La pestaña «Residuos y predicción» muestra la recta actual, una prueba independiente con terrenos reservados y una conclusión general. La prueba ajusta una recta propia, no usa los parámetros manuales, y mantiene juntos los anuncios con el mismo enlace.
