# **A. Análisis de Identidad Lirical (NLP)**

Ya que no tenemos el "Valence" automático de Spotify, utilizaremos `pysentimiento` para generar nuestra propia métrica emocional basada en los títulos y letras (si se integran).

- Análisis de Sentimiento Custom: Clasificación en Alegría, Tristeza, Ira o Miedo.
- Nubes de Palabras Clave: Identificación de los conceptos recurrentes en el Rock Cajamarquino.

# **B. Análisis de Discografía y Estrategia de Lanzamiento**

Utilizando los métodos de `Albums` y `Artists` que siguen vigentes:

* **Ciclo de Vida del Artista:** Tiempo promedio entre lanzamientos (Singles vs. Álbumes).
* **Análisis de "Clúster de Géneros":** Mapeo de cómo Spotify categoriza a las bandas de Cajamarca mediante el campo `genres` del artista.
* **Concentración de Catálogo:** Porcentaje de la escena que se concentra en bandas con más de 10 tracks vs. artistas emergentes.

# **C. Análisis de Popularidad Relativa**

* **Benchmarking de Popularidad:** Comparar el `popularity_score` (0-100) de los tracks de Cajamarca contra el promedio nacional peruano.
* **Ratio de Seguidores/Popularidad:** Identificar "Bandas de Culto" (pocos seguidores pero alta popularidad) vs. "Bandas Históricas" (muchos seguidores pero baja popularidad actual).

# **D. Análisis de Red de Colaboraciones**

* **Mapeo de "Features":** Identificar qué artistas de Cajamarca están colaborando entre sí analizando el array de `artists` en cada track.
* **Redes de Influencia:** Visualizar quién es el "conector" central de la escena (el artista con más colaboraciones).

# **E. Análisis de Timing y Estacionalidad**

* **Mapa de Lanzamientos Mensual:** Identificar en qué meses del año la escena de Cajamarca está más activa (ej. ¿Hay más rock en época de Carnaval?).
* **Day of Week Analysis:** ¿Las bandas locales publican los viernes (estándar global) o prefieren días aleatorios?
