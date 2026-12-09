import streamlit as st
import math

st.set_page_config(page_title="FABIO BETS PRO", page_icon="⚽", layout="wide")
st.title("⚽ FABIO BETS PRO")
st.subheader("Tu FootyStats + Racha Sports personal - Sin candados")

st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    local = st.text_input("Equipo Local", "Alianza Lima")
    goles_local = st.number_input("Goles a favor Local (ult. 5)", value=8.0, step=0.5)
    goles_contra_local = st.number_input("Goles en contra Local (ult. 5)", value=4.0, step=0.5)
    corners_local = st.number_input("Corners Local por partido", value=5.5, step=0.5)
    tarjetas_local = st.number_input("Tarjetas Local por partido", value=2.5, step=0.5)
with col2:
    visita = st.text_input("Equipo Visitante", "Universitario")
    goles_visita = st.number_input("Goles a favor Visita (ult. 5)", value=7.0, step=0.5)
    goles_contra_visita = st.number_input("Goles en contra Visita (ult. 5)", value=5.0, step=0.5)
    corners_visita = st.number_input("Corners Visita por partido", value=4.5, step=0.5)
    tarjetas_visita = st.number_input("Tarjetas Visita por partido", value=3.0, step=0.5)

st.markdown("---")
st.subheader("🎯 CUOTAS DE LA CASA")
c1, c2, c3 = st.columns(3)
with c1:
    cuota1 = st.number_input("Cuota Local (1)", value=2.10)
with c2:
    cuotaX = st.number_input("Cuota Empate (X)", value=3.20)
with c3:
    cuota2 = st.number_input("Cuota Visita (2)", value=3.50)

cuota_over = st.number_input("Cuota Over 2.5 Goles", value=1.95)
cuota_btts = st.number_input("Cuota Ambos Anotan (BTTS SI)", value=1.85)
cuota_corners = st.number_input("Cuota Over 8.5 Corners", value=1.80)

if st.button("🔥 ANALIZAR PARTIDO COMPLETO", use_container_width=True):
    # Calculos
    prom_gol_local = (goles_local/5 + goles_contra_visita/5) / 2
    prom_gol_visita = (goles_visita/5 + goles_contra_local/5) / 2
    total_goles_esperados = prom_gol_local + prom_gol_visita
    total_corners = corners_local + corners_visita
    total_tarjetas = tarjetas_local + tarjetas_visita

    # Probabilidades simples por goles esperados
    p_local = 0.35 + (prom_gol_local - prom_gol_visita) * 0.15
    p_visita = 0.35 + (prom_gol_visita - prom_gol_local) * 0.15
    p_empate = 1 - p_local - p_visita
    p_local = max(0.10, min(0.70, p_local))
    p_visita = max(0.10, min(0.70, p_visita))
    p_empate = max(0.15, min(0.40, p_empate))

    # Prob Over 2.5 por Poisson simple
    p_over = 0.30 + total_goles_esperados * 0.12
    p_over = max(0.20, min(0.75, p_over))
    p_btts = 0.35 + min(prom_gol_local, prom_gol_visita) * 0.15
    p_btts = max(0.25, min(0.75, p_btts))
    p_corners_over = 0.35 + total_corners * 0.02
    p_corners_over = max(0.25, min(0.75, p_corners_over))

    def valor(prob, cuota):
        return round((prob * cuota - 1) * 100, 1)

    st.markdown("---")
    st.subheader(f"📊 {local} vs {visita}")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Goles Esperados Local", round(prom_gol_local, 2))
    m2.metric("Goles Esperados Visita", round(prom_gol_visita, 2))
    m3.metric("Total Goles Esperados", round(total_goles_esperados, 2))
    m4.metric("Total Corners Esperados", round(total_corners, 1))

    st.subheader("🏆 1X2 - ¿Dónde está el VALOR?")
    st.write(f"**Local ({local}):** Prob {round(p_local*100,1)}% | Cuota {cuota1} | Valor: **{valor(p_local, cuota1)}%** {'✅ VALOR' if valor(p_local, cuota1) > 5 else '❌ Sin valor'}")
    st.write(f"**Empate:** Prob {round(p_empate*100,1)}% | Cuota {cuotaX} | Valor: **{valor(p_empate, cuotaX)}%** {'✅ VALOR' if valor(p_empate, cuotaX) > 5 else '❌ Sin valor'}")
    st.write(f"**Visita ({visita}):** Prob {round(p_visita*100,1)}% | Cuota {cuota2} | Valor: **{valor(p_visita, cuota2)}%** {'✅ VALOR' if valor(p_visita, cuota2) > 5 else '❌ Sin valor'}")

    st.subheader("⚽ MERCADOS COMPLETOS")
    st.write(f"**Over 2.5 Goles:** Prob {round(p_over*100,1)}% | Cuota {cuota_over} | Valor: **{valor(p_over, cuota_over)}%**")
    st.write(f"**Ambos Anotan SI:** Prob {round(p_btts*100,1)}% | Cuota {cuota_btts} | Valor: **{valor(p_btts, cuota_btts)}%**")
    st.write(f"**Over 8.5 Corners:** Prob {round(p_corners_over*100,1)}% | Cuota {cuota_corners} | Valor: **{valor(p_corners_over, cuota_corners)}%**")
    st.write(f"**Total Tarjetas Esperadas:** {round(total_tarjetas,1)} - Si la línea es 3.5 y esperas más de 4.5, hay valor en Over")

    st.subheader("💡 RECOMENDACIÓN FABIO BETS PRO")
    mejores = []
    if valor(p_local, cuota1) > 5: mejores.append(f"Local {local} - Valor {valor(p_local, cuota1)}%")
    if valor(p_empate, cuotaX) > 5: mejores.append(f"Empate - Valor {valor(p_empate, cuotaX)}%")
    if valor(p_visita, cuota2) > 5: mejores.append(f"Visita {visita} - Valor {valor(p_visita, cuota2)}%")
    if valor(p_over, cuota_over) > 5: mejores.append(f"Over 2.5 - Valor {valor(p_over, cuota_over)}%")
    if valor(p_btts, cuota_btts) > 5: mejores.append(f"BTTS SI - Valor {valor(p_btts, cuota_btts)}%")
    if valor(p_corners_over, cuota_corners) > 5: mejores.append(f"Over 8.5 Corners - Valor {valor(p_corners_over, cuota_corners)}%")

    if mejores:
        st.success("🔥 APUESTAS CON VALOR ENCONTRADAS:")
        for m in mejores:
            st.write(f"✅ {m}")
    else:
        st.warning("⚠️ Hoy no hay valor claro. Mejor NO apostar este partido. Espera otro.")

    st.caption("Regla de oro: Solo apuesta si Valor > 5%. Si no hay valor, no hay apuesta.")
