
import streamlit as st

st.set_page_config(page_title="FABIO BETS PRO", page_icon="⚽", layout="wide")
st.markdown("""
<style>
.stApp {background-color:#0E1117; color:white;}
h1,h2,h3 {color:white !important;}
</style>
""", unsafe_allow_html=True)

st.title("⚽ FABIO BETS PRO")
st.write("TODOS LOS ANÁLISIS - Sin candados, Sin Pro")

tab1, tab2, tab3 = st.tabs(["🔍 ANÁLISIS COMPLETO", "💰 BANCA", "📌 MI LISTA"])

with tab1:
    st.subheader("1. DATOS DEL PARTIDO")
    col1, col2 = st.columns(2)
    with col1:
        local = st.text_input("Equipo Local", "Universitario")
        gf_l = st.number_input("Goles a favor Local ult.5", value=8.0)
        gc_l = st.number_input("Goles en contra Local ult.5", value=4.0)
        cor_l = st.number_input("Corners Local", value=5.5)
        tar_l = st.number_input("Tarjetas Local", value=2.5)
        rem_l = st.number_input("Remates a puerta Local", value=4.0)
    with col2:
        visita = st.text_input("Equipo Visitante", "Alianza Lima")
        gf_v = st.number_input("Goles a favor Visita ult.5", value=7.0)
        gc_v = st.number_input("Goles en contra Visita ult.5", value=5.0)
        cor_v = st.number_input("Corners Visita", value=4.5)
        tar_v = st.number_input("Tarjetas Visita", value=3.0)
        rem_v = st.number_input("Remates a puerta Visita", value=3.5)

    st.subheader("2. CUOTAS DE TU CASA")
    c1,c2,c3 = st.columns(3)
    with c1: q1 = st.number_input("1 Local", value=2.10)
    with c2: qx = st.number_input("X Empate", value=3.20)
    with c3: q2 = st.number_input("2 Visita", value=3.50)
    d1,d2,d3,d4 = st.columns(4)
    with d1: q_over25 = st.number_input("Over 2.5", value=1.95)
    with d2: q_under25 = st.number_input("Under 2.5", value=1.85)
    with d3: q_btts_si = st.number_input("BTTS SI", value=1.85)
    with d4: q_btts_no = st.number_input("BTTS NO", value=1.95)
    e1,e2,e3 = st.columns(3)
    with e1: q_corner85 = st.number_input("Over 8.5 Corners", value=1.80)
    with e2: q_tarjetas35 = st.number_input("Over 3.5 Tarjetas", value=1.90)
    with e3: q_dc1x = st.number_input("Doble 1X", value=1.30)

    if st.button("🔥 ANALIZAR TODO", use_container_width=True):
        # CALCULO BASE
        pg_l = (gf_l/5 + gc_v/5)/2
        pg_v = (gf_v/5 + gc_v/5)/2
        # Correccion: goles visita usa contra local
        pg_v = (gf_v/5 + gc_l/5)/2
        total_g = pg_l + pg_v
        total_cor = cor_l + cor_v
        total_tar = tar_l + tar_v
        total_rem = rem_l + rem_v

        p1 = max(0.08,min(0.70, 0.35 + (pg_l-pg_v)*0.15))
        p2 = max(0.08,min(0.70, 0.35 + (pg_v-pg_l)*0.15))
        px = max(0.15,min(0.40, 1-p1-p2))
        p_over15 = max(0.4,min(0.9, 0.45+total_g*0.12))
        p_over25 = max(0.2,min(0.75, 0.30+total_g*0.12))
        p_over35 = max(0.1,min(0.55, 0.10+total_g*0.10))
        p_under25 = 1-p_over25
        p_btts_si = max(0.25,min(0.75, 0.35+min(pg_l,pg_v)*0.15))
        p_btts_no = 1-p_btts_si
        p_cor_over = max(0.25,min(0.75, 0.35+total_cor*0.02))
        p_tar_over = max(0.25,min(0.75, 0.30+total_tar*0.08))
        p_dc1x = p1+px
        p_dc12 = p1+p2
        p_dcX2 = px+p2

        def v(p,c): return round((p*c-1)*100,1)
        def emoji(val): return "✅ VALOR" if val>5 else ("⚠️ Casi" if val>0 else "❌ Sin valor")

        st.markdown("---")
        st.subheader(f"📊 {local} {round(pg_l,2)} - {round(pg_v,2)} {visita}")
        a,b,c,d = st.columns(4)
        a.metric("Goles Esperados", round(total_g,2))
        b.metric("Corners Esperados", round(total_cor,1))
        c.metric("Tarjetas Esperadas", round(total_tar,1))
        d.metric("Remates Puerta", round(total_rem,1))

        st.subheader("🏆 1X2 + DOBLE OPORTUNIDAD")
        st.write(f"**1 Local:** {round(p1*100,1)}% | Cuota {q1} | Valor {v(p1,q1)}% {emoji(v(p1,q1))}")
        st.write(f"**X Empate:** {round(px*100,1)}% | Cuota {qx} | Valor {v(px,qx)}% {emoji(v(px,qx))}")
        st.write(f"**2 Visita:** {round(p2*100,1)}% | Cuota {q2} | Valor {v(p2,q2)}% {emoji(v(p2,q2))}")
        st.write(f"**Doble 1X:** {round(p_dc1x*100,1)}% | Cuota {q_dc1x} | Valor {v(p_dc1x,q_dc1x)}% {emoji(v(p_dc1x,q_dc1x))}")
        st.write(f"**Doble 12:** {round(p_dc12*100,1)}% - Casi siempre sale, pero paga poco")
        st.write(f"**Doble X2:** {round(p_dcX2*100,1)}% - Bueno para cubrir empate + visita")

        st.subheader("⚽ GOLES - OVER / UNDER")
        st.write(f"**Over 1.5:** {round(p_over15*100,1)}% - Si esperas más de 2 goles, es buena base")
        st.write(f"**Over 2.5:** {round(p_over25*100,1)}% | Cuota {q_over25} | Valor {v(p_over25,q_over25)}% {emoji(v(p_over25,q_over25))}")
        st.write(f"**Under 2.5:** {round(p_under25*100,1)}% | Cuota {q_under25} | Valor {v(p_under25,q_under25)}% {emoji(v(p_under25,q_under25))}")
        st.write(f"**Over 3.5:** {round(p_over35*100,1)}% - Solo si total esperado > 3.2, si no, NO")

        st.subheader("🥅 AMBOS ANOTAN (BTTS)")
        st.write(f"**BTTS SI:** {round(p_btts_si*100,1)}% | Cuota {q_btts_si} | Valor {v(p_btts_si,q_btts_si)}% {emoji(v(p_btts_si,q_btts_si))}")
        st.write(f"**BTTS NO:** {round(p_btts_no*100,1)}% | Cuota {q_btts_no} | Valor {v(p_btts_no,q_btts_no)}% {emoji(v(p_btts_no,q_btts_no))}")

        st.subheader("🚩 CORNERS Y TARJETAS")
        st.write(f"**Over 8.5 Corners:** {round(p_cor_over*100,1)}% | Cuota {q_corner85} | Valor {v(p_corner85,q_corner85)}% {emoji(v(p_corner85,q_corner85))}")
        st.write(f"**Under 8.5 Corners:** {round((1-p_cor_over)*100,1)}% - Si total corners < 8, busca Under")
        st.write(f"**Over 3.5 Tarjetas:** {round(p_tar_over*100,1)}% | Cuota {q_tarjetas35} | Valor {v(p_tar_over,q_tarjetas35)}% {emoji(v(p_tar_over,q_tarjetas35))}")
        st.write(f"**Tarjetas:** Si es clásico / derbi, sube 1 tarjeta más a tu cálculo")

        st.subheader("🎯 MARCADOR EXACTO MÁS PROBABLE")
        if pg_l > pg_v + 0.5:
            st.success(f"Marcador más probable: **{local} gana 2-1 o 1-0**")
        elif pg_v > pg_l + 0.5:
            st.success(f"Marcador más probable: **{visita} gana 1-2 o 0-1**")
        else:
            st.success(f"Marcador más probable: **Empate 1-1**")

        st.subheader("💡 RECOMENDACIÓN FINAL FABIO BETS PRO")
        lista=[]
        if v(p1,q1)>5: lista.append(f"Local {local} {v(p1,q1)}%")
        if v(px,qx)>5: lista.append(f"Empate {v(px,qx)}%")
        if v(p2,q2)>5: lista.append(f"Visita {visita} {v(p2,q2)}%")
        if v(p_over25,q_over25)>5: lista.append(f"Over 2.5 {v(p_over25,q_over25)}%")
        if v(p_btts_si,q_btts_si)>5: lista.append(f"BTTS SI {v(p_btts_si,q_btts_si)}%")
        if v(p_cor_over,q_corner85)>5: lista.append(f"Over Corners {v(p_cor_over,q_corner85)}%")
        if v(p_tar_over,q_tarjetas35)>5: lista.append(f"Over Tarjetas {v(p_tar_over,q_tarjetas35)}%")
        if lista:
            st.success("🔥 APUESTAS CON VALOR HOY:")
            for x in lista: st.write(f"✅ {x}")
        else:
            st.warning("⚠️ Hoy NO hay valor en ningún mercado. NO apuestes. Espera al siguiente partido.")
        st.caption("Regla: Solo apuesta si Valor > 5%. Si no, tu plata se queda guardada.")

with tab2:
    st.subheader("💰 BANCA")
    banca = st.number_input("Tu Banca S/", value=500.0)
    st.write(f"Apuesta segura 2%: **S/ {round(banca*0.02,2)}** | Máximo 5%: **S/ {round(banca*0.05,2)}**")
    st.info("Nunca apuestes más del 5% en una sola apuesta, aunque tenga mucho valor.")

with tab3:
    st.subheader("📌 MI LISTA")
    st.text_input("Partido a seguir 1", "Alianza vs Cristal")
    st.text_input("Partido a seguir 2", "")
    st.text_input("Partido a seguir 3", "")
    st.write("Guarda aquí los partidos que tu análisis te dijo que tienen valor.")
