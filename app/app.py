import os
import datetime
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from pysentimiento import create_analyzer

# =================================================
# Paths
# =================================================

# PATH_NB = os.path.join(os.getcwd(), '')
# TEMP = os.path.join(PATH_NB, '..')
# os.chdir(TEMP)
PATH_ROOT = os.path.join(os.getcwd(), '')

PATH_DATA = os.path.join(PATH_ROOT, 'data')
PATH_DATA_PROCESSED = os.path.join(PATH_DATA, 'processed')

PATH_FIGURES = os.path.join(PATH_ROOT, 'reports', 'figures')

PATH_APP = os.path.join(PATH_ROOT, 'app')
PATH_APP_IMG = os.path.join(PATH_APP, 'images')

# =================================================
# Datos
# =================================================

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_artistas_id.csv')
df_artistas_id = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_artistas.csv')
df_artistas = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_tipo_produccion_playlist.csv')
df_tipo_produccion_playlist = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_tracks_playlist.csv')
df_tracks_playlist = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_producciones.csv')
df_producciones = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_albums.csv')
df_albums = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_album_tracks.csv')
df_album_tracks = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_tracks.csv')
df_tracks = pd.read_csv(ruta_archivo)

ruta_archivo = os.path.join(PATH_DATA_PROCESSED, 'df_top10_tracks.csv')
df_top10_tracks = pd.read_csv(ruta_archivo)

# =================================================
# Feature Engineering
# =================================================

df_producciones['album_release_date_dt'] = pd.to_datetime(
    df_producciones['album_release_date'], 
    errors='coerce'
)

df_tracks['release_date_dt'] = pd.to_datetime(
    df_tracks['release_date'], 
    errors='coerce'
)
# Aseguramos que la duración esté en minutos
df_tracks['duration_min'] = df_tracks['duration_ms'] / 60000

# Corrección de Nombre: SOLO SI NO SE AGREGÓ EN DATA
LIMITE_CANCIONES_EP = 7
df_albums['artist_name'] = df_albums['artist_name'].str.title()
# Corrección de album
df_albums['album_type_correccion'] = np.where(df_albums['album_total_tracks'] == 1, 'single',
    np.where(df_albums['album_total_tracks'] <= LIMITE_CANCIONES_EP, 'ep', 'album')) # actualizar

# =================================================
# Variables
# =================================================

# Fecha de Actualización
FECHA_PROCESO = df_artistas['fecha_proceso'][0]
FECHA_PROCESO = datetime.datetime.strptime(FECHA_PROCESO, '%Y-%m-%d')
# Formatear
FECHA_ACTUALIZACION = FECHA_PROCESO.strftime('%d/%m/%Y')

# Fechas Análisis
FECHA_ANALISIS_INICIO = '2025-01-01'  # Actualizar
FECHA_ANALISIS_FIN = '2025-12-31'  # Actualizar
ANHO_ANALISIS = '2025'  # Actualizar

# =================================================
# Filtrar Datasets
# =================================================

# Se utilizan en varios procesos

df_tracks_anho = df_tracks[
    (df_tracks['release_date_dt']>=FECHA_ANALISIS_INICIO) &
    (df_tracks['release_date_dt']<=FECHA_ANALISIS_FIN)
]

# =================================================
# Configurar Página
# =================================================

st.set_page_config(
    page_title="Cajamarca Rock | Todos los sonidos, todos los estilos",
    page_icon="🎸",
    # layout="wide",
    # initial_sidebar_state="expanded",
    menu_items={
        'About': "Dashboard interactivo de la escena rockera en Cajamarca.",
        'Report a bug': "https://www.instagram.com/dieforthis_."
    }
)

# =================================================
# Cabecera
# =================================================

if os.path.exists(os.path.join(PATH_APP_IMG, 'cajamarca_rock_20251231.PNG')):
    st.image(os.path.join(PATH_APP_IMG, 'cajamarca_rock_20251231.PNG'))
else:
    st.warning(f"No se encontró la imagen en: {os.path.join(PATH_APP_IMG, 'cajamarca_rock_20251231.PNG')}")
st.write("\n")

# st.markdown("## 🎸 El Dato al Servicio del Talento")
# st.info("""
#     **¿Eres músico?** Este dashboard es para ti. \n 
#     Hemos procesado miles de puntos de datos para que puedas ver el impacto de la música desde una perspectiva nueva. 
# """)

# =================================================
# Intro
# =================================================

# st.markdown("## La Escena como nunca la habías visto")
with st.expander("Lee más sobre este proyecto", expanded=False):
    st.write("""
    Bienvenido al **Dashboard Analítico de Cajamarca Rock**, la primera plataforma 
    dedicada a transformar los sonidos de Cajamarca en datos.
    """)

st.write("\n")

# =================================================
# Títulos
# =================================================

# # Título Principal
# st.title("Cajamarca Rock")
# st.markdown("---")

# # Subtítulo personalizado (Equivalente a un subtítulo estilizado)
# # Usamos un tamaño de 20px para que sea legible pero más pequeño que el título
# st.markdown(
#     """
#     <style>
#     .subtitle-custom {
#         font-size: 18px !important;
#         color: #1DB954; /* El verde característico de Spotify */
#         font-weight: 500;
#         margin-top: -20px; /* Acerca el subtítulo al título */
#         margin-bottom: 20px;
#     }
#     </style>
#     <p class="subtitle-custom">Todos los sonidos. Todos los estilos</p>
#     """, 
#     unsafe_allow_html=True
# )

st.write(f"**Fecha de Actualización:** {FECHA_ACTUALIZACION}")
st.write("\n")

# Línea divisoria
# st.markdown("---")

# =================================================
# Sidebar
# =================================================

with st.sidebar:
    # st.image("logo_playlist.png", width=150) # Si tienes el logo de la playlist
    st.title("🎛 Panel de Control")
    st.markdown("---")
    
    # Selector de secciones
    seccion = st.radio(
        "Ir a:",
        [
            "Resumen de la Playlist",
            "Seguidores",
            "Ranking de Popularidad",
            "Producciones",
            "Duración de las Canciones",
            "Popularidad",
            "Estructura de Tracks",
            "Crew"
        ]
    )
    
    # st.markdown("---")
    # st.info(f"Analizando: {len(df_artistas_final)} Bandas")

    # Sponsors

    st.markdown("---")
    st.caption("Presentado por:")
    col_sp1, col_sp2 = st.columns(2)
    with col_sp1:
        st.image(os.path.join(PATH_APP_IMG, 'dft.png'), use_container_width=False, width="content")
    with col_sp2:
        st.image(os.path.join(PATH_APP_IMG, 'aguante.png'), output_format='PNG', use_container_width=True, width="stretch")

# =================================================
# Resumen de la Playlist
# =================================================

if seccion == "Resumen de la Playlist":

    st.markdown("# Resumen de la Playlist")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")
    # st.markdown("---") # Reemplazo del subheader manual por algo más limpio

    # Unificar
    pd_summary = df_tracks_playlist.merge(
        df_tracks[['track_name', 'duration_ms']],
        on='track_name',
        how='left'
    )

    # Cálculos
    total_bandas = pd_summary['artist_name'].nunique()
    total_canciones_count = pd_summary['track_name'].nunique()

    total_ms = pd_summary['duration_ms'].sum()
    minutos_totales = int(total_ms // 60000)
    segundos_restantes = int((total_ms % 60000) // 1000)

    idx_min = pd_summary['duration_ms'].idxmin()
    idx_max = pd_summary['duration_ms'].idxmax()

    # Diseño de "Cards" para métricas extensas
    # Dividimos en dos filas: Métricas numéricas arriba, Tracks abajo
    col_n1, col_n2 = st.columns(2)

    with col_n1:
        st.metric("Total Canciones", f"{total_canciones_count}", help=f"Interpretadas por {total_bandas} bandas")
    with col_n2:
        st.metric("Duración Total", f"{minutos_totales}m {segundos_restantes}s")

    st.write("") # Espaciador vertical

    # Secciones para los tracks con nombres completos
    col_t1, col_t2 = st.columns(2)

    with col_t1:
        st.markdown(
            f"""
            <div style="background-color: #1e1e1e; padding: 15px; border-left: 5px solid #1DB954; border-radius: 5px;">
                <p style="margin:0; font-size: 14px; color: #888;"> Track más Breve</p>            <p style="margin:0; font-size: 18px; font-weight: bold; color: white;">{pd_summary.loc[idx_min, 'track_name']}</p>
                <p style="margin:0; font-size: 14px; color: #1DB954;">{pd_summary.loc[idx_min, 'artist_name']}</p>
            </div>
            """, 
            unsafe_allow_html=True
        )

    with col_t2:
        st.markdown(
            f"""
            <div style="background-color: #1e1e1e; padding: 15px; border-left: 5px solid #535353; border-radius: 5px;">
                <p style="margin:0; font-size: 14px; color: #888;">Track más Extenso</p>
                <p style="margin:0; font-size: 18px; font-weight: bold; color: white;">{pd_summary.loc[idx_max, 'track_name']}</p>
                <p style="margin:0; font-size: 14px; color: #1DB954;">{pd_summary.loc[idx_max, 'artist_name']}</p>
            </div>
            """, 
            unsafe_allow_html=True
        )

    st.write("\n")

# =================================================
# Followers
# =================================================

elif seccion == "Seguidores":

    st.markdown("# Seguidores")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")

    pd_followers = df_artistas[['artist_name',
        'artist_followers']][
            df_artistas['artist_name']!='Various Artists'
        ].sort_values('artist_followers', ascending=False).head(20)

    # Preparación de datos (Ordenar de mayor a menor)
    pd_followers = pd_followers.sort_values(by='artist_followers', ascending=True)

    # Creación del gráfico con Graph Objects
    fig_followers = go.Figure()

    fig_followers.add_trace(go.Bar(
        y=pd_followers['artist_name'],
        x=pd_followers['artist_followers'],
        orientation='h',
        marker=dict(
            color=pd_followers['artist_followers'],
            colorscale='Viridis',
            line=dict(color='rgba(255, 255, 255, 0.5)', width=1)
        ),
        hovertemplate="<b>%{y}</b><br>Seguidores: %{x}<extra></extra>"
    ))

    # Personalización estética del Layout
    fig_followers.update_layout(
        title="Ranking de Seguidores por Artista",
        xaxis_title="Número de Seguidores",
        yaxis_title="Artista",
        template="plotly_dark",
        height=max(400, len(pd_followers) * 25),  # Ajuste dinámico de altura
        margin=dict(l=150, r=20, t=50, b=50),
        xaxis=dict(showgrid=True, gridcolor='rgba(255, 255, 255, 0.1)'),
        yaxis=dict(showgrid=False)
    )

    # Renderizado en Streamlit
    st.plotly_chart(fig_followers)
    st.write("\n")

# =================================================
# Popularity
# =================================================
# Popularidad en la playlist

elif seccion == "Ranking de Popularidad":

    st.markdown("# Ranking de Popularidad")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")

    pd_popularity = df_artistas[['artist_name',
        'artist_popularity_pl']][
            df_artistas['artist_name']!='Various Artists'
        ].sort_values('artist_popularity_pl',ascending=False).head(15)

    # Preparación de datos (Ordenar por popularidad de mayor a menor)
    pd_popularity = pd_popularity.sort_values(by='artist_popularity_pl', ascending=True)

    # Creación del gráfico de barras horizontales
    fig_popularity = go.Figure()

    fig_popularity.add_trace(go.Bar(
        y=pd_popularity['artist_name'],
        x=pd_popularity['artist_popularity_pl'],
        orientation='h',
        marker=dict(
            color=pd_popularity['artist_popularity_pl'],
            colorscale='Hot', # Escala de colores cálidos para resaltar popularidad
            line=dict(color='white', width=0.5)
        ),
        hovertemplate="<b>%{y}</b><br>Popularidad: %{x}/100<extra></extra>"
    ))

    # Personalización del diseño
    N_RANGE_MAX = 15  # actualizar
    fig_popularity.update_layout(
        title="Popularidad del Artista",
        xaxis=dict(
            title=f"Popularidad (0-{N_RANGE_MAX})",
            range=[0, N_RANGE_MAX], # La popularidad de Spotify siempre es sobre 100
            gridcolor='rgba(255, 255, 255, 0.1)'
        ),
        yaxis_title="Artista",
        template="plotly_dark",
        height=max(400, len(pd_popularity) * 25),
        margin=dict(l=150, r=20, t=50, b=50)
    )

    # Mostrar en Streamlit
    st.plotly_chart(fig_popularity)
    st.write("\n")

# =================================================
# Producciones 2025
# =================================================

elif seccion == "Producciones":
    st.markdown("# Producciones")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")

    df_albums_anho = df_albums[
        (df_albums['album_release_date']>=FECHA_ANALISIS_INICIO) &
        (df_albums['album_release_date']<=FECHA_ANALISIS_FIN)
    ]

    # Eliminar
    df_albums_anho = df_albums_anho[df_albums_anho['artist_name']!='Yugo']

    # ============================ Tipo de Producciones

    st.write("\n")
    st.write("##### ¿Cómo publican música en Cajamarca?")
    st.write('Año: 2025')

    # Preparación y Limpieza (Evitar que el gráfico reciba datos vacíos)
    conteo_tipos = df_albums_anho['album_type_correccion'].value_counts()

    if not conteo_tipos.empty:
        # Creación del objeto gráfico de forma segura
        fig_pie = go.Figure()

        fig_pie.add_trace(go.Pie(
            labels=conteo_tipos.index.tolist(), 
            values=conteo_tipos.values.tolist(), 
            hole=.4,
            marker=dict(
                colors=['#1DB954', '#212121', '#535353', '#B3B3B3'],
                line=dict(color='#FFFFFF', width=2) # Aquí se define el borde
            )
        ))

        # Configuración del Layout
        fig_pie.update_layout(
            title_text="Distribución de Producciones (Álbumes vs EPs vs Singles)",
            template="plotly_dark",
            annotations=[dict(text='Formatos', x=0.5, y=0.5, font_size=14, showarrow=False)],
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5)
        )

        # Renderizado en Streamlit
        st.plotly_chart(fig_pie)
    else:
        st.warning("No hay datos disponibles para mostrar la distribución de producción.")

    # ============================  Línea de Tiempo

    # Ordenamos por fecha para que la línea de tiempo sea coherente
    pd_timeline = df_producciones[
            (df_producciones['album_release_date']>=FECHA_ANALISIS_INICIO) &
            (df_producciones['album_release_date']<=FECHA_ANALISIS_FIN)
        ][[
        'artist_name', 'nro_produccion',
        'album_type_correccion', 'album_total_tracks',
        'album_name', 'album_release_date_dt',
        # 'track_name'
    ]].sort_values(['artist_name', 'album_release_date_dt'], ascending=True)

    # Eliminar
    pd_timeline = pd_timeline[pd_timeline['artist_name']!='Yugo']

    if not pd_timeline.empty:
        fig_time = go.Figure()
        # Añadimos los puntos de lanzamientos
        fig_time.add_trace(go.Scatter(
            x=pd_timeline['album_release_date_dt'],
            y=pd_timeline['album_total_tracks'],
            mode='markers',
            marker=dict(
                size=12,
                color=pd_timeline['album_total_tracks'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Canciones")
            ),
            text=pd_timeline['artist_name'] + " - " + pd_timeline['album_name'],
            hovertemplate=(
                "<b>%{text}</b><br>" +
                "Fecha: %{x}<br>" +
                "Canciones: %{y}<extra></extra>"
            )
        ))

        # 2. Configuración del Layout
        fig_time.update_layout(
            title="Línea de Tiempo: Evolución de Lanzamientos en Cajamarca",
            xaxis_title="Mes de Lanzamiento",
            yaxis_title="Cantidad de Canciones",
            template="plotly_dark",
            xaxis=dict(
                showgrid=True, 
                gridcolor='rgba(255, 255, 255, 0.1)',
                # Rango dinámico que llega hasta la fecha actual
                range=[pd_timeline['album_release_date_dt'].min(), pd.Timestamp.now()]
            ),
            yaxis=dict(showgrid=True, gridcolor='rgba(255, 255, 255, 0.1)',
                range=[pd_timeline['album_total_tracks'].min()-1, pd_timeline['album_total_tracks'].max()+1]),
            height=500
        )

        # 3. Mostrar en Streamlit
        st.plotly_chart(fig_time)
    else:
        st.warning("No hay datos de fechas válidos para generar la línea de tiempo.")

    # ============================  Lista de Lanzamientos 2025 (detalle)

    st.write("##### **Lista de Lanzamientos**")

    st.dataframe(
        pd_timeline.drop('nro_produccion', axis=1),
        column_config={
            "artist_name": "Artista",
            # "nro_produccion": "Nro de Lanzamiento",
            "album_type_correccion": "Tipo",
            "album_name": "Nombre del Lanzamiento",
            "album_total_tracks": "Número de Tracks",
            "album_release_date_dt": st.column_config.DateColumn("Fecha de Lanzamiento", format="DD/MM/YYYY")
        },
        hide_index=True,
        width='stretch'
    )

    # ============================ Total Tracks 2025

    # Eliminar
    df_tracks_anho = df_tracks_anho[df_tracks_anho['artist_name']!='Yugo']

    # Preparar datos: Contar cuántos tracks tiene cada artista
    df_counts = df_tracks_anho.groupby('artist_name').agg(
        cantidad = ('track_name', 'nunique')
    ).reset_index()

    fig_tree = go.Figure(go.Treemap(
        labels=df_counts['artist_name'],
        parents=[""] * len(df_counts), # Todos cuelgan de la raíz
        values=df_counts['cantidad'],
        marker=dict(colorscale='Viridis'),
        textinfo="label+value+percent root",
        hovertemplate='<b>%{label}</b><br>Canciones: %{value}<extra></extra>'
    ))

    fig_tree.update_layout(
        title="Líderes de Producción: Tracks por Artista",
        template="plotly_dark",
        margin=dict(t=50, l=10, r=10, b=10)
    )

    st.plotly_chart(fig_tree)
    st.write("\n")

# =================================================
# Duración
# =================================================
# Total tracks 2025

elif seccion == "Duración de las Canciones":

    st.markdown("# Duración de las Canciones")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")

    pd_duration = df_tracks_anho.copy()
    pd_duration = pd_duration[~pd_duration['duration_ms'].isna()]

    fig_hist = go.Figure(data=[go.Histogram(
        x=pd_duration['duration_min'],
        nbinsx=10, # Ajusta la cantidad de barras
        marker_color='#1DB954',
        opacity=0.75,
        # line=dict(color='white', width=1)
    )])

    fig_hist.update_layout(
        title="Distribución de Duración de las Canciones",
        xaxis_title="Duración (minutos)",
        yaxis_title="Cantidad de Canciones",
        template="plotly_dark",
        bargap=0.1
    )

    # Línea de referencia del promedio de duración
    promedio_min = pd_duration['duration_min'].mean()
    fig_hist.add_vline(
        x=promedio_min, line_dash="dash", line_color="whitesmoke", 
        annotation_text="Duración Promedio", annotation_position="top right"
    )

    st.plotly_chart(fig_hist)

    st.info(f"En promedio, las canciones del año {ANHO_ANALISIS} duran **{promedio_min:.2f} minutos**.")

# =================================================
# Popularidad
# =================================================
# De los tracks lanzados en el año de análisis
# track_popularity: del total de canciones del artista

elif seccion == "Popularidad":

    st.markdown("# Popularidad")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")

    # Periodo de análisis y con populariddad
    pd_tracks_anho_popularity = df_tracks[
        (df_tracks['release_date_dt'] >= FECHA_ANALISIS_INICIO) &
        (df_tracks['release_date_dt'] <= FECHA_ANALISIS_FIN) &
        (df_tracks['track_popularity'] > 0)
    ][
        df_tracks['artist_name']!='Yugo'
    ].groupby(['artist_name', 'track_name']).agg(
        track_popularity = ('track_popularity', 'max'),
        duration_min = ('duration_min', 'max')
    ).sort_values('track_popularity', ascending=False).reset_index()

    # ============================ Duración y Popularidad: último anho

    fig_corr = go.Figure()

    fig_corr.add_trace(go.Scatter(
        x=pd_tracks_anho_popularity['duration_min'],
        y=pd_tracks_anho_popularity['track_popularity'],
        mode='markers',
        marker=dict(
            size=12,
            color=pd_tracks_anho_popularity['track_popularity'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Popularidad"),
            line=dict(width=1, color='White')
        ),
        text=pd_tracks_anho_popularity['track_name'] + "<br>" + pd_tracks_anho_popularity['artist_name'],
        hovertemplate="<b>%{text}</b><br>Duración: %{x:.2f} min<br>Popularidad: %{y}<extra></extra>"
    ))

    fig_corr.update_layout(
        title="¿Influye la duración de las canciones en la popularidad?",
        xaxis_title="Duración de la canción (minutos)",
        yaxis_title="Popularidad (0-100)",
        template="plotly_dark",
        height=600,
        hovermode='closest'
    )

    # Línea de referencia del promedio de duración
    promedio_duracion = pd_tracks_anho_popularity['duration_min'].mean()
    fig_corr.add_vline(
        x=promedio_duracion, line_dash="dash", line_color="red", 
        annotation_text="Duración Promedio", annotation_position="top right"
    )

    st.plotly_chart(fig_corr)

    # Explicación

    correlacion = pd_tracks_anho_popularity['duration_min'].corr(pd_tracks_anho_popularity['track_popularity'])

    if abs(correlacion) < 0.2:
        st.info("No existe una relación clara entre la duración y el éxito. El público valora la canción por su calidad.")
    elif correlacion > 0:
        st.info("Curiosamente, las canciones más largas tienden a ser algo más populares en la playlist.")
    else:
        st.info("Existe una ligera tendencia: las canciones más cortas logran mayor popularidad.")

    # ============================ Top 10 Producciones por mayor Alcance

    df_album_reach = df_tracks[
        (df_tracks['release_date_dt'] >= FECHA_ANALISIS_INICIO) &
        (df_tracks['release_date_dt'] <= FECHA_ANALISIS_FIN) &
        (df_tracks['track_popularity'] > 0)
    ]

    # Eliminar
    df_album_reach = df_album_reach[df_album_reach['artist_name']!='Yugo']

    # Agrupación por Producción
    df_alcance = df_album_reach.groupby(['artist_name', 'album_name']).agg({
        'track_popularity': 'mean',
        'track_name': 'count',
        'release_date': 'first'
    }).reset_index()

    df_alcance.columns = ['Artista', 'Álbum', 'Popularidad_Media', 'Num_Tracks', 'Fecha']
    df_alcance = df_alcance.sort_values(by='Popularidad_Media', ascending=True).tail(10)

    # Gráfico de Barras con gradiente
    fig_album = go.Figure(go.Bar(
        y=df_alcance['Álbum'],
        x=df_alcance['Popularidad_Media'],
        orientation='h',
        marker=dict(
            color=df_alcance['Popularidad_Media'],
            colorscale='GnBu', # Escala de verde a azul
            line=dict(width=1, color='white')
        ),
        text=df_alcance['Artista'],
        hovertemplate="<b>%{y}</b><br>Artista: %{text}<br>Popularidad Media: %{x:.1f}<extra></extra>"
    ))

    fig_album.update_layout(
        title="Top 10 Producciones por mayor Alcance",
        xaxis_title="Popularidad Promedio de sus Canciones",
        template="plotly_dark",
        margin=dict(l=150)
    )

    st.plotly_chart(fig_album)

    # ============================ Matriz de Eficiencia

    # Agrupar por artista para calcular el ratio
    df_eficiencia = pd_tracks_anho_popularity.groupby('artist_name').agg({
        'track_popularity': 'mean',
        'track_name': 'count'
    }).reset_index()

    df_eficiencia.columns = ['Artista', 'Popularidad_Promedio', 'Total_Canciones']

    # Cálculo del Ratio: Popularidad por cada canción aportada
    df_eficiencia['Ratio_Exito'] = df_eficiencia['Popularidad_Promedio'] / df_eficiencia['Total_Canciones']

    # Gráfico de Dispersión: Eficiencia vs Volumen
    fig_ratio = go.Figure()

    fig_ratio.add_trace(go.Scatter(
        x=df_eficiencia['Total_Canciones'],
        y=df_eficiencia['Popularidad_Promedio'],
        mode='markers+text',
        text=df_eficiencia['Artista'],
        textposition="top center",
        marker=dict(
            size=df_eficiencia['Ratio_Exito'] * 10, # Tamaño basado en eficiencia        color=df_eficiencia['Ratio_Exito'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Ratio de Éxito")
        ),
        hovertemplate="<b>%{text}</b><br>Canciones: %{x}<br>Popu. Promedio: %{y:.1f}<extra></extra>"
    ))

    fig_ratio.update_layout(
        title="Matriz de Eficiencia: ¿Quién logra más con menos?",
        xaxis_title="Volumen de Producción (Número de Canciones)",
        yaxis_title="Popularidad Promedio",
        template="plotly_dark",
        height=600
    )

    st.plotly_chart(fig_ratio)

    # Explicación
    st.info("Un lanzamiento único pero potente puede superar en tracción a catálogos más extensos.")

    # ============================ Rendimiento por Artista

    st.markdown("###### Tabla de Rendimiento por Artista")

    # Formatear la tabla para que sea más legible
    df_tabla = df_eficiencia.sort_values(by='Ratio_Exito', ascending=False).copy()
    df_tabla['Popularidad_Promedio'] = df_tabla['Popularidad_Promedio'].map('{:.1f}'.format)
    df_tabla['Ratio_Exito'] = df_tabla['Ratio_Exito'].map('{:.2f}'.format)

    st.dataframe(
        df_tabla,
        column_config={
            "Artista": "Nombre del Artista",
            "Total_Canciones": "Tracks en Playlist",
            "Popularidad_Promedio": "Pop. Media (0-100)",
            "Ratio_Exito": st.column_config.NumberColumn(
                "Ratio (Eficiencia)",
                help="Popularidad media dividida entre el número de canciones."
            )
        },
        hide_index=True,
        width='stretch'
    )

    # Explicación
    st.info(
        """
        Las bandas con mayor cantidad de canciones diluyen sus ratios de eficiencia 
        (la popularidad se diluye entre sus canciones)
        planteando una oportunidad estratégica: ¿calidad concentrada o cantidad diversificada?
        """
    )


    st.write("\n")

# =================================================
# Estructura de Tracks
# =================================================

# elif seccion == "Estructura de Tracks":

#     st.markdown("# Estructura de Tracks")

#     # Pre-cálculo fuera del selectbox (opcional, pero recomendado)
#     if 'len_title' not in df_tracks_anho.columns:
#         df_tracks_anho['len_title'] = df_tracks_anho['track_name'].str.len()

#     banda_sel = st.selectbox("Selecciona una banda para comparar", df_tracks_anho['artist_name'].unique())

#     # Filtrado dinámico
#     df_temp_banda = df_tracks_anho[df_tracks_anho['artist_name'] == banda_sel]

#     num_tracks = len(df_temp_banda)
#     fig_violin = go.Figure()

#     # El lado de la ESCENA siempre se mantiene igual (es nuestro benchmark)
#     fig_violin.add_trace(go.Violin(
#         y=df_tracks_anho['len_title'], 
#         name='Escena', 
#         side='negative', 
#         line_color='gray',
#         spanmode='soft',
#         points=None,
#         meanline_visible=True,
#         showlegend=True
#     ))

#     # Lógica Condicional para la BANDA
#     if num_tracks > 1:
#         # Violín completo
#         fig_violin.add_trace(go.Violin(
#             y=df_temp_banda['len_title'], 
#             name=banda_sel, 
#             side='positive', 
#             line_color='#1DB954',
#             spanmode='soft',     # <--- ESTO suaviza el final del violín
#             points='all',        # Muestra los puntos para dar contexto
#             meanline_visible=True
#         ))
#     else:
#         # Single: marcador de diamante
#         valor_single = df_temp_banda['len_title'].iloc[0]
#         fig_violin.add_trace(go.Scatter(
#             x=[banda_sel], 
#             y=[valor_single],
#             name=f"{banda_sel} (Single)",
#             mode='markers',
#             marker=dict(symbol='diamond', size=15, color='#1DB954')
#         ))
        
#         # Añadir línea guía horizontal para comparar visualmente
#         fig_violin.add_hline(y=valor_single, line_dash="dot", line_color="#1DB954", opacity=0.5)

#     fig_violin.update_layout(
#         title=f"ADN Lírico: {banda_sel}",
#         template="plotly_dark",
#         xaxis=dict(
#             title="",
#             range=[-0.8, 2],
#             showgrid=False,
#             zeroline=False
#         ),
#         yaxis=dict(range=[-15, df_tracks_anho['len_title'].max() + 10]),
#         violingap=0
#     )

#     st.plotly_chart(fig_violin, use_container_width=True)

#     # Insight Automático para el pie de imagen
#     promedio_banda = df_temp_banda['len_title'].mean()
#     promedio_escena = df_tracks_anho['len_title'].mean()

#     if promedio_banda > promedio_escena:
#         insight = f"**{banda_sel}** tiende a usar títulos más largos que el promedio de la escena, sugiriendo una narrativa más descriptiva."
#     else:
#         insight = f"**{banda_sel}** apuesta por títulos minimalistas y directos, por debajo de la media de la escena."

#     st.info(insight)

# =================================================
# Análisis de Sentimientos
# =================================================
# BERT es multilingüe por naturaleza, pero Pysentimiento brilla en español.

# ============================ Nombres de Bandas

# 1. Inicialización de modelos (Cargamos el de español por defecto)

# analyzer_emo = create_analyzer(task="emotion", lang="es")

# def analizar_adn_emocional(texto):
#     if not texto or pd.isna(texto):
#         return "Neutro"
#     # El modelo devuelve la emoción predominante (proactive, joyful, sad, etc.)
#     prediction = analyzer_emo.predict(texto)
#     return prediction.output

# # 2. Aplicación al DataFrame de la escena
# @st.cache_data
# def procesar_sentimientos(df):
#     # Analizamos tracks y nombres de bandas
#     df['emocion_track'] = df['track_name'].apply(analizar_adn_emocional)
#     df['emocion_banda'] = df['artist_name'].apply(analizar_adn_emocional)
#     return df

# df_tracks_anho = procesar_sentimientos(df_tracks_anho)

# # 3. Visualización para Die For This Support
# st.markdown("### 🎭 El ADN Emocional de la Escena")

# # Mapeo de traducción para el público de Instagram
# traduccion_emo = {
#     'joyful': 'Alegría ☀',
#     'sadness': 'Melancolía 🌧',
#     'anger': 'Ira ⚡',
#     'fear': 'Misterio/Miedo 🌑',
#     'others': 'Indeterminado 🌀',
#     'surprise': 'Asombro ✨',
#     'disgust': 'Rechazo 🤮'
# }

# df_tracks_anho['emocion_display'] = df_tracks_anho['emocion_track'].map(traduccion_emo)

# # Gráfico de distribución emocional
# import plotly.express as px
# fig_emo = px.pie(
#     df_tracks_anho, 
#     names='emocion_display', 
#     title="Clima Emocional del Rock Cajamarquino",
#     color_discrete_sequence=px.colors.qualitative.Pastel
# )

# st.plotly_chart(fig_emo)

# st.write("\n")

# ============================ Nombres de Tracks




            
# ============================ 

# ============================ 

# =================================================
# 
# =================================================

# ============================ 

# ============================ 

# ============================ 

# =================================================
# 
# =================================================

# ============================ 

# ============================ 

# ============================ 

# =================================================
# 
# =================================================

# ============================ 



# =================================================
# Crew
# =================================================

elif seccion == "Crew":
    st.markdown("## Crew")
    st.subheader(body="", anchor=False, help=None, divider='blue', width="stretch", text_alignment="left")

    st.divider()

    # Layout de autoría
    col_autor, col_plataforma = st.columns(2)

    with col_autor:
        st.markdown("### Análisis de Datos")
        st.markdown(f"""
        **Responsable:** Alan Grosso.
        
        Especialista en análisis de datos y arquitectura de información. Responsable de la 
        integración de APIs, procesamiento de datos y la generación 
        de métricas estratégicas para la escena local.
        """)

    with col_plataforma:
        st.markdown("### Difusión y Comunidad")
        st.markdown("""
        **Plataforma de Resultados:** Die For This Support.
        
        Los hallazgos de este dashboard, así como las gráficas de impacto y tendencias 
        de la escena, se publican regularmente en nuestra comunidad de **Instagram**.
        
        [Sigue a **Die For This Support** en Instagram](https://instagram.com/dieforthis_)
        """)

    # Nota técnica expandible para mayor credibilidad
    # with st.expander("Nota sobre la Metodología"):
    #     st.write(f"""
    #     Este proyecto es un esfuerzo conjunto entre la capacidad analítica de **Alan Grosso** y el alcance comunitario de **Die For This Support**. 
    #     Se busca garantizar que cada gráfico refleje la realidad de nuestra música.
    #     """)

    st.write("\n")

    footer_html = """
    <style>
    .footer {
        position: relative;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: transparent;
        color: #666;
        text-align: center;
        padding: 20px;
        font-size: 13px;
        border-top: 1px solid #333;
        margin-top: 50px;
    }
    </style>
    <div class="footer">
        <p>Desarrollado por <b>Alan Grosso</b> | Resultados en <b>Die For This Support</b></p>
        <p><b>Cajamarca Rock © 2026</b></p>
    </div>
    """
    st.markdown(footer_html, unsafe_allow_html=True)

    # <p>Desarrollado con ❤️ por <b>[Tu Nombre/Equipo]</b> | Cajamarca Rock Analítica © 2026</p>

# =================================================
# Fin
# =================================================

    