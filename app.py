import streamlit as st
import pandas as pd

st.set_page_config(page_title="FABIO BETS PRO V4", layout="centered")
st.markdown("""
<style>
.stApp { background-color: #0F1115; color: white; }
.titulo { text-align:center; font-size:32px; font-weight:900; }
.subtitulo { text-align:center; color:#9AA0A6; font-size:14px; }
div.stButton > button { background:#E53935 !important; color:white !important; font-size:20px !important; font-weight:900 !important; border-radius:12px !important; padding:14px !important; width:100%; border:none; }
</style>
<div class="titulo">🛡️ FABIO BETS PRO V4</div>
<div class="subtitulo">Tutorial — Completa los datos para analizar</div>
""", unsafe_allow_html=True)

st.info("💡 Paso a paso: Rellena los campos para generar tu análisis")

modo = st.radio("¿Con cuántos partidos quieres analizar?", ["Últimos 8 partidos", "Últimos 20 partidos (MÁS EXACTO ✅)"], horizontal=True)
n_partidos = 8 if "8" in modo else 20

st.markdown("### → EQUIPOS")
col1, col2 = st.columns(2)
with col1:
    local = st.text_input("Equipo Local", "Liverpool")
with col2:
    visita = st.text_input("Equipo Visitante", "Porto")

st.markdown("### 📊 ESTADÍSTICAS DEL PARTIDO")
c1, c2 = st.columns(2)
with c1:
    st.markdown(f"**{local}**")
    goles_f_local = st.number_input(f"Goles a favor {local}", value=32.0, key="gfL")
    goles_c_local = st.number_input(f"Goles en contra {local}", value=20.0, key="gcL")
    corners_local = st.number_input(f"Córners por partido {local}", value=5.2, key="coL")
    tarjetas_local = st.number_input(f"Tarjetas por partido {local}", value=2.5, key="taL")
with c2:
    st.markdown(f"**{visita}**")
    goles_f_visita = st.number_input(f"Goles a favor {visita}", value=28.0, key="gfV")
    goles_c_visita = st.number_input(f"Goles en contra {visita}", value=22.0, key="gcV")
    corners_visita = st.number_input(f"Córners por partido {visita}", value=4.5, key="coV")
    tarjetas_visita = st.number_input(f"Tarjetas por partido {visita}", value=3.0, key="taV")

st.markdown("### ⏱️ GOLES POR TIEMPO - 1er TIEMPO")
ct1, ct2, ct3 = st.columns(3)
with ct1: g_15 = st.number_input("Goles 1-15' ambos", value=3)
with ct2: g_30 = st.number_input("Goles 16-30' ambos", value=4)
with ct3: g_45 = st.number_input("Goles 31-45' ambos", value=5)

st.markdown("### 💰 CUOTAS")
cc1, cc2, cc3 = st.columns(3)
with cc1: cuota_local = st.number_input("Cuota Local", value=1.48)
with cc2: cuota_empate = st.number_input("Cuota Empate", value=4.50)
with cc3: cuota_visita = st.number_input("Cuota Visita", value=6.25)
cc4, cc5, cc6 = st.columns(3)
with cc4: cuota_over25 = st.number_input("Cuota Over 2.5", value=1.60)
with cc5: cuota_btts = st.number_input("Cuota BTTS SI", value=1.67)
with cc6: cuota_corners = st.number_input("Cuota Over 8.5 Córners", value=1.75)
banca = st.number_input("Tu Banca S/", value=500.0)

if st.button("ANALIZAR VALOR"):
    prom_f_L = goles_f_local / n_partidos
    prom_c_L = goles_c_local / n_partidos
    prom_f_V = goles_f_visita / n_partidos
    prom_c_V = goles_c_visita / n_partidos
    exp_local = (prom_f_L + prom_c_V) / 2 * 1.15
    exp_visita = (prom_f_V + prom_c_L) / 2 * 0.85
    total_goles = exp_local + exp_visita
    prob_over25 = min(85, max(20, total_goles * 22))
    prob_btts = min(80, max(25, (exp_local*exp_visita)*18 + 30))
    prob_local = min(75, max(15, exp_local * 28))
    prob_corners = min(80, max(30, (corners_local + corners_visita) * 6))
    def valor(prob, cuota):
        return (prob/100 * cuota - 1) * 100
    v_local = valor(prob_local, cuota_local)
    v_over25 = valor(prob_over25, cuota_over25)
    v_btts = valor(prob_btts, cuota_btts)
    v_corners = valor(prob_corners, cuota_corners)
    st.markdown(f"### 🎯 RESULTADO {local} vs {visita}")
    st.success(f"**Goles esperados: {exp_local:.2f} - {exp_visita:.2f} | Total: {total_goles:.2f}**")
    st.write(f"**Córners esperados:** {corners_local + corners_visita:.1f}")
    suma_ht = g_15 + g_30 + g_45
    if suma_ht >= 6:
        st.success(f"⏱️ Gol HT: ✅ VERDE - Suma {suma_ht}")
    elif suma_ht <= 3:
        st.error(f"⏱️ Gol HT: 🔴 ROJO - Suma {suma_ht}")
    else:
        st.warning(f"⏱️ Gol HT: 🟡 DUDOSO - Suma {suma_ht}")
    datos = [
        [f"Gana {local}", f"{prob_local:.0f}%", cuota_local, f"{v_local:.1f}%", "✅ VALOR" if v_local>3 else "❌ SIN VALOR"],
        ["Over 2.5 Goles", f"{prob_over25:.0f}%", cuota_over25, f"{v_over25:.1f}%", "✅ VALOR" if v_over25>3 else "❌ SIN VALOR"],
        ["BTTS SI", f"{prob_btts:.0f}%", cuota_btts, f"{v_btts:.1f}%", "✅ VALOR" if v_btts>3 else "❌ SIN VALOR"],
        ["Over 8.5 Córners", f"{prob_corners:.0f}%", cuota_corners, f"{v_corners:.1f}%", "✅ VALOR" if v_corners>3 else "❌ SIN VALOR"],
    ]
    df = pd.DataFrame(datos, columns=["Apuesta", "Prob Real", "Cuota", "Valor", "¿Apuesto?"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.warning(f"**💰 Apuesta recomendada: S/{banca*0.02:.0f} (2% de tu banca)**")

# ===== MODO COMBINADA - GOLES / CORNERS / TARJETAS 1 AL 10 =====
st.markdown("---")
st.markdown("## 🎯 ARMAR COMBINADA")
st.caption("1 mercado por partido, en partidos DIFERENTES. 4 o 5 partidos máximo. Solo entra si es +80%.")
banca_comb = st.number_input("Tu Banca para combinada S/", value=500.0, key="banca_comb")
stake_comb = banca_comb * 0.01
st.info(f"Apuesta para combinada: **S/{stake_comb:.0f} (1% de tu banca)**")

partidos_comb = []
for i in range(1, 6):
    st.markdown(f"### Partido {i}")
    partido = st.text_input(f"Partido {i}", "", key=f"partido_{i}")
    mercado_base = st.selectbox(f"Mercado {i}", ["Goles", "Córners", "Tarjetas", "BTTS NO", "Local gana o empata (1X)"], key=f"mercado_{i}")
    if mercado_base == "Goles":
        tipo = st.selectbox(f"¿Menos o Más? {i}", ["Menos de", "Más de"], key=f"tipo_gol_{i}")
        linea = st.selectbox(f"¿Cuántos goles? {i}", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], index=4, key=f"linea_gol_{i}")
        mercado = f"{tipo} {linea}.5 goles"
    elif mercado_base == "Córners":
        tipo = st.selectbox(f"¿Menos o Más? {i}", ["Menos de", "Más de"], key=f"tipo_cor_{i}")
        linea = st.selectbox(f"¿Cuántos córners? {i}", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], index=6, key=f"linea_cor_{i}")
        mercado = f"{tipo} {linea}.5 córners"
    elif mercado_base == "Tarjetas":
        tipo = st.selectbox(f"¿Menos o Más? {i}", ["Menos de", "Más de"], key=f"tipo_tar_{i}")
        linea = st.selectbox(f"¿Cuántas tarjetas? {i}", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], index=6, key=f"linea_tar_{i}")
        mercado = f"{tipo} {linea}.5 tarjetas"
    else:
        mercado = mercado_base
    prob = st.number_input(f"% Prob {i}", value=83, min_value=0, max_value=100, key=f"prob_{i}")
    cuota = st.number_input(f"Cuota {i}", value=1.20, step=0.01, key=f"cuota_{i}")
    if partido:
        if prob >= 80:
            st.success(f"✅ {partido} - {mercado} - {prob}% - SIRVE")
            partidos_comb.append((partido, mercado, prob, cuota))
        elif prob >= 70:
            st.warning(f"🟡 {partido} - {mercado} - {prob}% - DUDOSO")
        else:
            st.error(f"❌ {partido} - {mercado} - {prob}% - NO SIRVE")

if st.button("🎯 ARMAR MI COMBINADA"):
    if len(partidos_comb) < 4:
        st.error("Te faltan partidos. Necesitas mínimo 4 que sean ✅ +80%")
    else:
        cuota_total = 1.0
        prob_total = 1.0
        for p, m, pr, cu in partidos_comb:
            cuota_total *= cu
            prob_total *= (pr/100)
        st.markdown("### 🧾 TU BOLETO")
        for p, m, pr, cu in partidos_comb:
            st.write(f"✅ {p} - {m} - {pr}% - Cuota {cu}")
        st.success(f"**Cuota Total: {cuota_total:.2f}**")
        st.write(f"Probabilidad de que se dé toda: **{prob_total*100:.1f}%**")
        st.warning(f"**Si apuestas S/{stake_comb:.0f} ganas S/{stake_comb*cuota_total:.2f}**")
