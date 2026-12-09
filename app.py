import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="FABIO BETS PRO V4", layout="centered")

# ===== ESTILO BONITO COMO LA IMAGEN =====
st.markdown("""
<style>
.stApp { background-color: #0F1115; color: white; }
.titulo { text-align:center; font-size:32px; font-weight:900; letter-spacing:1px; }
.subtitulo { text-align:center; color:#9AA0A6; font-size:14px; margin-bottom:10px; }
.caja { background:#1A1D24; padding:15px; border-radius:15px; border:1px solid #2A2E37; }
.label-mini { color:#9AA0A6; font-size:12px; }
div.stButton > button { background:#E53935 !important; color:white !important; font-size:20px !important; font-weight:900 !important; border-radius:12px !important; padding:14px !important; width:100%; border:none; }
.boton-sec button { background:#1A1D24 !important; color:white !important; }
</style>
<div class="titulo">🛡️ FABIO BETS PRO V4</div>
<div class="subtitulo">Tutorial — Completa los datos para analizar</div>
""", unsafe_allow_html=True)

st.info("💡 Paso a paso: Rellena los campos para generar tu análisis")

# ===== SELECTOR 8 / 20 - TU IDEA =====
modo = st.radio("¿Con cuántos partidos quieres analizar?", ["Últimos 8 partidos", "Últimos 20 partidos (MÁS EXACTO ✅)"], horizontal=True)
n_partidos = 8 if "8" in modo else 20
st.caption(f"Estás usando {n_partidos} partidos. El promedio es más estable con 20.")

# ===== EQUIPOS LADO A LADO =====
st.markdown("### → EQUIPOS")
col1, col2 = st.columns(2)
with col1:
    local = st.text_input("Equipo Local", "Liverpool")
with col2:
    visita = st.text_input("Equipo Visitante", "Porto")

# ===== ESTADISTICAS - 3 CAJITAS COMO LA IMAGEN =====
st.markdown("### 📊 ESTADÍSTICAS DEL PARTIDO")
st.caption(f"Pon los TOTALES de {n_partidos} partidos. La app saca el promedio sola.")

c1, c2 = st.columns(2)
with c1:
    st.markdown(f"**{local}**")
    goles_f_local = st.number_input(f"Goles a favor {local}", value=32.0, key="gfL")
    goles_c_local = st.number_input(f"Goles en contra {local}", value=20.0, key="gcL")
    corners_local = st.number_input(f"Córners por partido {local}", value=5.2, key="coL")
    tarjetas_local = st.number_input(f"Tarjetas por partido {local}", value=2.5, key="taL")
    racha_local = st.text_input(f"Racha {local} (G,E,P)", "G G E G G")
with c2:
    st.markdown(f"**{visita}**")
    goles_f_visita = st.number_input(f"Goles a favor {visita}", value=28.0, key="gfV")
    goles_c_visita = st.number_input(f"Goles en contra {visita}", value=22.0, key="gcV")
    corners_visita = st.number_input(f"Córners por partido {visita}", value=4.5, key="coV")
    tarjetas_visita = st.number_input(f"Tarjetas por partido {visita}", value=3.0, key="taV")
    racha_visita = st.text_input(f"Racha {visita} (G,E,P)", "E G G P G")

# ===== GOLES POR TIEMPO =====
st.markdown("### ⏱️ GOLES POR TIEMPO - 1er TIEMPO")
st.caption("Para la apuesta Gol HT. Si la suma es 6 o más = VERDE")
ct1, ct2, ct3 = st.columns(3)
with ct1: g_15 = st.number_input("Goles 1-15' ambos", value=3)
with ct2: g_30 = st.number_input("Goles 16-30' ambos", value=4)
with ct3: g_45 = st.number_input("Goles 31-45' ambos", value=5)

# ===== H2H =====
st.markdown("### 🤝 H2H - ENTRE ELLOS")
h2h = st.text_input("Últimos 5 resultados (ej: 2-0, 1-1, 0-2)", "2-0, 1-5, 1-4, 2-0, 0-0")
primero = st.selectbox("¿Quién mete primero normalmente?", [local, visita, "No sé"])

# ===== LIGA =====
st.markdown("### 🏆 LIGA")
cl1, cl2, cl3, cl4 = st.columns(4)
with cl1: liga_over15 = st.number_input("% Over 1.5 Liga", value=78)
with cl2: liga_over25 = st.number_input("% Over 2.5 Liga", value=55)
with cl3: liga_btts = st.number_input("% BTTS Liga", value=52)
with cl4: liga_corners = st.number_input("% Over 8.5 Córners Liga", value=60)

# ===== CUOTAS + BANCA =====
st.markdown("### 💰 CUOTAS BET365 + TU BANCA")
cc1, cc2, cc3 = st.columns(3)
with cc1: cuota_local = st.number_input("Cuota Local", value=1.48)
with cc2: cuota_empate = st.number_input("Cuota Empate", value=4.50)
with cc3: cuota_visita = st.number_input("Cuota Visita", value=6.25)
cc4, cc5, cc6 = st.columns(3)
with cc4: cuota_over25 = st.number_input("Cuota Over 2.5", value=1.60)
with cc5: cuota_btts = st.number_input("Cuota BTTS SI", value=1.67)
with cc6: cuota_corners = st.number_input("Cuota Over 8.5 Córners", value=1.75)
banca = st.number_input("Tu Banca S/", value=500.0)

st.info("ℹ️ Completa los 5 campos para un análisis preciso")

# ===== BOTON ROJO GRANDE =====
if st.button("ANALIZAR VALOR"):
    # Promedios reales con 8 o 20
    prom_f_L = goles_f_local / n_partidos
    prom_c_L = goles_c_local / n_partidos
    prom_f_V = goles_f_visita / n_partidos
    prom_c_V = goles_c_visita / n_partidos

    # Goles esperados con ventaja local
    exp_local = (prom_f_L + prom_c_V) / 2 * 1.15
    exp_visita = (prom_f_V + prom_c_L) / 2 * 0.85
    total_goles = exp_local + exp_visita

    # Probabilidades simples con Poisson aproximado
    prob_over25 = min(85, max(20, total_goles * 22))
    prob_btts = min(80, max(25, (exp_local*exp_visita)*18 + 30))
    prob_local = min(75, max(15, exp_local * 28))
    prob_corners = min(80, max(30, (corners_local + corners_visita) * 6))

    def valor(prob, cuota):
        v = (prob/100 * cuota - 1) * 100
        return v

    v_local = valor(prob_local, cuota_local)
    v_over25 = valor(prob_over25, cuota_over25)
    v_btts = valor(prob_btts, cuota_btts)
    v_corners = valor(prob_corners, cuota_corners)

    st.markdown(f"### 🎯 RESULTADO {local} vs {visita}")
    st.success(f"**Goles esperados: {exp_local:.2f} - {exp_visita:.2f} | Total: {total_goles:.2f}**")
    st.write(f"**Córners esperados:** {corners_local + corners_visita:.1f}")

    # Gol HT
    suma_ht = g_15 + g_30 + g_45
    if suma_ht >= 6:
        st.success(f"⏱️ Gol HT: ✅ VERDE - Suma {suma_ht} goles en 1er tiempo")
    elif suma_ht <= 3:
        st.error(f"⏱️ Gol HT: 🔴 ROJO - Suma {suma_ht}, no apuestes")
    else:
        st.warning(f"⏱️ Gol HT: 🟡 DUDOSO - Suma {suma_ht}")

    # Tabla de valor
    datos = [
        [f"Gana {local}", f"{prob_local:.0f}%", cuota_local, f"{v_local:.1f}%", "✅ VALOR" if v_local>3 else "❌ SIN VALOR"],
        ["Over 2.5 Goles", f"{prob_over25:.0f}%", cuota_over25, f"{v_over25:.1f}%", "✅ VALOR" if v_over25>3 else "❌ SIN VALOR"],
        ["BTTS SI", f"{prob_btts:.0f}%", cuota_btts, f"{v_btts:.1f}%", "✅ VALOR" if v_btts>3 else "❌ SIN VALOR"],
        ["Over 8.5 Córners", f"{prob_corners:.0f}%", cuota_corners, f"{v_corners:.1f}%", "✅ VALOR" if v_corners>3 else "❌ SIN VALOR"],
    ]
    df = pd.DataFrame(datos, columns=["Apuesta", "Prob Real", "Cuota", "Valor", "¿Apuesto?"])
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.warning(f"**💰 Apuesta recomendada: S/{banca*0.02:.0f} (2% de tu banca de S/{banca:.0f}) - NUNCA MÁS**")
    st.caption(f"H2H que pusiste: {h2h} | Mete primero: {primero} | Racha {local}: {racha_local} | Racha {visita}: {racha_visita}")

    if st.button("💾 Guardar en Historial"):
        st.success("Guardado en Historial ✅")

# ===== BARRA ABAJO COMO LA IMAGEN =====
st.markdown("---")
b1, b2, b3 = st.columns(3)
with b1: st.button("🏠 Inicio")
with b2: st.button("📜 Historial")
with b3: st.button("⚙️ Ajustes")
