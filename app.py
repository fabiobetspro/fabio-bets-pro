import streamlit as st

st.set_page_config(page_title="FABIO BETS PRO", page_icon="⚽", layout="wide")
st.title("FABIO BETS PRO")
st.write("TODOS LOS ANALISIS - Sin candados")

tab1, tab2 = st.tabs(["ANALISIS COMPLETO", "MI BANCA"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        local = st.text_input("Equipo Local", "Universitario")
        gf_l = st.number_input("Goles a favor Local ult 5", value=8.0)
        gc_l = st.number_input("Goles en contra Local ult 5", value=4.0)
        cor_l = st.number_input("Corners Local", value=5.5)
        tar_l = st.number_input("Tarjetas Local", value=2.5)
    with col2:
        visita = st.text_input("Equipo Visitante", "Alianza Lima")
        gf_v = st.number_input("Goles a favor Visita ult 5", value=7.0)
        gc_v = st.number_input("Goles en contra Visita ult 5", value=5.0)
        cor_v = st.number_input("Corners Visita", value=4.5)
        tar_v = st.number_input("Tarjetas Visita", value=3.0)

    st.subheader("CUOTAS")
    c1, c2, c3 = st.columns(3)
    with c1: q1 = st.number_input("1 Local", value=2.10)
    with c2: qx = st.number_input("X Empate", value=3.20)
    with c3: q2 = st.number_input("2 Visita", value=3.50)
    q_over25 = st.number_input("Over 2.5", value=1.95)
    q_under25 = st.number_input("Under 2.5", value=1.85)
    q_btts_si = st.number_input("BTTS SI", value=1.85)
    q_btts_no = st.number_input("BTTS NO", value=1.95)
    q_corner85 = st.number_input("Over 8.5 Corners", value=1.80)
    q_tarjetas35 = st.number_input("Over 3.5 Tarjetas", value=1.90)
    q_dc1x = st.number_input("Doble 1X", value=1.30)

    if st.button("ANALIZAR TODO"):
        pg_l = (gf_l/5 + gc_v/5)/2
        pg_v = (gf_v/5 + gc_l/5)/2
        total_g = pg_l + pg_v
        total_cor = cor_l + cor_v
        total_tar = tar_l + tar_v
        p1 = max(0.08, min(0.70, 0.35 + (pg_l-pg_v)*0.15))
        p2 = max(0.08, min(0.70, 0.35 + (pg_v-pg_l)*0.15))
        px = max(0.15, min(0.40, 1-p1-p2))
        p_over25 = max(0.20, min(0.75, 0.30+total_g*0.12))
        p_under25 = 1-p_over25
        p_over15 = max(0.40, min(0.90, 0.45+total_g*0.12))
        p_over35 = max(0.10, min(0.55, 0.10+total_g*0.10))
        p_btts_si = max(0.25, min(0.75, 0.35+min(pg_l,pg_v)*0.15))
        p_btts_no = 1-p_btts
