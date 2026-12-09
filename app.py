import streamlit as st

NOMBRE_APP = "FABIO BETS PRO"
COLOR = "#007BFF"

st.set_page_config(page_title=NOMBRE_APP, layout="wide")

st.markdown(f"""
<style>
    .stButton>button {width:100%; height:3rem; background:{COLOR}; color:white; border:none; border-radius:12px; font-weight:bold; font-size:18px;}
    h1 {color:{COLOR} !important;}
</style>
""", unsafe_allow_html=True)

st.title(f"🔵 {NOMBRE_APP}")
st.caption("Tu FootyStats + Racha Sports personal - Sin candados")

st.success("✅ Paso 2 completado - Tu página ya tiene tu nombre y tu color")

pagina = st.sidebar.radio("Menú", ["📊 ESTADÍSTICAS", "✨ IA CREATOR"])

if pagina == "📊 ESTADÍSTICAS":
    st.header("📊 Estadísticas")
    st.write("Aquí van a ir: Goles, Córners, Tarjetas, Tiros, Faltas, etc.")
    liga = st.selectbox("Elige Liga", ["Champions League", "Liga 1 Perú", "Premier League", "Serie A", "La Liga", "Brasileirao"])
    st.info(f"Liga seleccionada: {liga} - En el Paso 4 conectamos los datos reales")
else:
    st.header("✨ IA Creator")
    st.write("Aquí va a ir tu creador como Racha Sports")
    perfil = st.radio("Perfil", ["Segura", "Equilibrada", "Atrevida"], horizontal=True)
    st.info(f"Perfil seleccionado: {perfil} - En el Paso 5 conectamos la IA")
