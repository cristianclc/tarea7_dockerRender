import streamlit as st
from streamlit_option_menu import option_menu

st.markdown("""
<style>
    [data-testid="stSidebarNav"] {
        display: none;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    selected = option_menu("Menú", 
        ["Inicio", "Dashboard", "Mapa"],  
        icons=["house", "bar-chart", "geo-alt"],  
        menu_icon="cast", 
        default_index=0
    )

if selected == "Dashboard":
    st.switch_page("pages/2_Dashboard.py")
elif selected == "Mapa":
    st.switch_page("pages/3_Mapa.py")
else:
    st.set_page_config(page_title="Mapa Visitantes", layout="wide", initial_sidebar_state="collapsed")
    st.title("Bienvenido a la App Interactiva del Turismo en Colombia")
    
    st.markdown("""
    ---
    ### **Explora, analiza y descubre**
    Esta aplicación te permite **explorar y analizar datos de turismo nacional** en Colombia de forma **visual, dinámica e intuitiva**.  
    A través de **gráficos interactivos, tablas comparativas y mapas geográficos**, podrás identificar **patrones, tendencias y diferencias** entre destinos, temporadas y departamentos.

    ---
    ### **Objetivos principales**
    - **Visualizar** el número de visitantes por destino y temporada.  
    - **Analizar** la distribución de visitantes por departamento y destino mediante gráficos y boxplots.  
    - **Explorar** un mapa interactivo con filtros dinámicos y localización geográfica.  

    ---
    ### **Cómo navegar**
    Utiliza el **menú lateral** para moverte entre las secciones y personalizar tu análisis.  
    Cada módulo ha sido diseñado para ofrecerte una **experiencia clara, fluida y atractiva**.  
    ¡Empieza a explorar el turismo colombiano como nunca antes! 🇨🇴
    """)
