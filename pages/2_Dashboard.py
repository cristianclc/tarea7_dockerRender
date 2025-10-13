import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

# --- Ocultar menú lateral original ---
st.markdown("""
<style>
    [data-testid="stSidebarNav"] {
        display: none;
    }
</style>
""", unsafe_allow_html=True)

# --- Menú lateral personalizado ---
with st.sidebar:
    selected = option_menu(
        "Menú", 
        ["Inicio", "Dashboard", "Mapa"],  
        icons=["house", "bar-chart", "geo-alt"],  
        menu_icon="cast", 
        default_index=1  
    )

# --- Navegación entre páginas ---
if selected == "Inicio":
    st.switch_page("pages/1_Inicio.py")
elif selected == "Mapa":
    st.switch_page("pages/3_Mapa.py")
else:
    st.set_page_config(page_title="Dashboard", layout="wide", initial_sidebar_state="collapsed")

    # --- Cargar datos ---
    data = pd.read_csv("data/turismo_nacional.csv")
    data_grouped = data.groupby(['Departamento', 'Destino', 'Temporada'])['Visitantes'].mean().reset_index()  

    # --- Título principal ---
    st.title("Dashboard Interactivo de Turismo en Colombia")
    st.markdown("Explora las principales métricas, comparaciones y visualizaciones sobre el turismo nacional en Colombia.")

    # --- Métricas principales ---
    st.subheader("Estadísticas Generales")
    col1, col2, col3 = st.columns(3)
    col1.metric("Departamentos únicos", data_grouped['Departamento'].nunique())
    col2.metric("Destinos únicos", data_grouped['Destino'].nunique())
    col3.metric("Temporadas únicas", data_grouped['Temporada'].nunique())

    media_visitantes = data_grouped['Visitantes'].mean()
    max_visitantes = data_grouped['Visitantes'].max()
    min_visitantes = data_grouped['Visitantes'].min()

    col4, col5, col6 = st.columns(3)
    col4.metric("Media de visitantes", f"{media_visitantes:,.0f}")
    col5.metric("Máximo visitantes", f"{max_visitantes:,.0f}")
    col6.metric("Mínimo visitantes", f"{min_visitantes:,.0f}")

    st.markdown("---")

    # --- Filtros interactivos ---
    st.subheader("Análisis por Departamento y Temporada")
    departamentos = data_grouped["Departamento"].unique()
    temporadas = data_grouped["Temporada"].unique()
    destinos = data_grouped["Destino"].unique()

    departamento_sel = st.selectbox("Selecciona un departamento", departamentos)
    temporada_sel = st.selectbox("Selecciona una temporada", temporadas)

    # --- Filtrar datos ---
    data_filtrado = data_grouped[
        (data_grouped["Departamento"] == departamento_sel) &
        (data_grouped["Temporada"] == temporada_sel)
    ]

    # Asegurar que se incluyan todos los destinos
    destinos_df = pd.DataFrame({"Destino": destinos})
    data_filtrado = destinos_df.merge(data_filtrado, on="Destino", how="left")
    data_filtrado["Departamento"] = data_filtrado["Departamento"].fillna(departamento_sel)
    data_filtrado["Temporada"] = data_filtrado["Temporada"].fillna(temporada_sel)
    data_filtrado["Visitantes"] = data_filtrado["Visitantes"].fillna(0)

    # --- Gráfico de barras ---
    fig = px.bar(
        data_filtrado,
        x="Destino",
        y="Visitantes",
        title=f"Visitantes en {departamento_sel} - Temporada {temporada_sel}",
        color="Visitantes",
        color_continuous_scale="YlGnBu",  
        text="Visitantes"
    )

    fig.update_traces(
        texttemplate='%{text:.0f}',
        textposition='outside',
        marker_line_color='black',
        marker_line_width=1
    )

    fig.update_layout(
        xaxis_title="Destinos",
        yaxis_title="Número de Visitantes",
        xaxis_tickangle=-45,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=12),
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)
    st.caption("Muestra el número de visitantes por destino en el departamento y temporada seleccionados.")
    st.dataframe(data_filtrado)

    st.markdown("---")

    # --- BOXPLOT ---
    st.subheader("Distribución de Visitantes por Destino")
    temporada_boxplot = st.selectbox(
        "Selecciona la temporada para el boxplot:",
        options=data['Temporada'].unique(),
        key="boxplot_temporada"
    )

    data_boxplot = data[data['Temporada'] == temporada_boxplot].groupby(['Departamento', 'Destino'])['Visitantes'].mean().reset_index()

    fig2 = px.box(
        data_boxplot,
        x="Destino",
        y="Visitantes",
        color="Destino",
        title=f"Distribución de Visitantes por Destino - Temporada {temporada_boxplot}",
        points="all", 
        hover_data=["Departamento"]
    )

    fig2.update_layout(
        xaxis_title="Destinos",
        yaxis_title="Número de Visitantes",
        xaxis_tickangle=-45,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=12),
        height=600,
        showlegend=False
    )

    st.plotly_chart(fig2, use_container_width=True)
    st.caption(f"Muestra la dispersión de visitantes entre destinos durante la temporada {temporada_boxplot}.")

    st.markdown("---")

    # --- PIE CHARTS ---
    st.subheader("Proporción de Visitantes")

    col_pie1, col_pie2 = st.columns(2)

    # Pie chart por temporada
    visitantes_temporada = data.groupby("Temporada")["Visitantes"].sum().reset_index()
    fig_pie1 = px.pie(
        visitantes_temporada,
        values="Visitantes",
        names="Temporada",
        title="Total de Visitantes por Temporada",
        color_discrete_sequence=px.colors.sequential.OrRd  
    )
    fig_pie1.update_traces(textinfo='percent+label', pull=[0.05]*len(visitantes_temporada))

    # Pie chart por destino
    visitantes_destino = data.groupby("Destino")["Visitantes"].sum().reset_index().sort_values(by="Visitantes", ascending=False)
    fig_pie2 = px.pie(
        visitantes_destino,
        values="Visitantes",
        names="Destino",
        title="Total de Visitantes por Destino",
        color_discrete_sequence=px.colors.sequential.Viridis 
    )
    fig_pie2.update_traces(textinfo='percent+label', pull=[0.02]*len(visitantes_destino))

    with col_pie1:
        st.plotly_chart(fig_pie1, use_container_width=True)
    with col_pie2:
        st.plotly_chart(fig_pie2, use_container_width=True)

    st.caption("Estos gráficos muestran la proporción total de visitantes según temporada y destino en todo el conjunto de datos.")

