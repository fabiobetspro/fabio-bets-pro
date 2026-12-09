import streamlit as st

st.set_page_config(page_title="FABIO BETS PRO V4", page_icon="⚽", layout="wide")
st.markdown("""<style>.stApp {background-color:#0E1117; color:white;} h1,h2,h3 {color:white !important;} p {color:white !important;} label {color:white !important;}</style>""", unsafe_allow_html=True)

st.title("⚽ FABIO BETS PRO V4")
st.write("SoccerStats + Valor + ProBettingHub - Todo en 1")

# ===== DATOS BASE =====
st.subheader("🏟️ PARTIDO")
c1, c2 = st.columns(2)
with c1:
    local = st.text_input("Equipo Local", "Alianza Lima")
    gf_l = st.number_input("Goles a favor Local ult 8", value=12.0)
    gc_l = st.number_input("Goles en contra Local ult 8", value=6.0)
    cor_l = st.number_input("Corners Local por partido", value=5.5)
    tar_l = st.number_input("Tarjetas Local por partido", value=2.5)
    racha_l = st.text_input("Racha Local (ej: G G E P G)", "G G E G G")
with c2:
    visita = st.text_input("Equipo Visitante", "Universitario")
    gf_v = st.number_input("Goles a favor Visita ult 8", value=10.0)
    gc_v = st.number_input("Goles en contra Visita ult 8", value=7.0)
    cor_v = st.number_input("Corners Visita por partido", value=4.5)
    tar_v = st.number_input("Tarjetas Visita por partido", value=3.0)
    racha_v = st.text_input("Racha Visita (ej: E G P G E)", "E G G P G")

st.subheader("💰 CUOTAS BET365")
q1, qx, q2 = st.columns(3)
with q1: cuota1 = st.number_input("Cuota 1 Local", value=2.10)
with qx: cuotaX = st.number_input("Cuota X Empate", value=3.20)
with q2: cuota2 = st.number_input("Cuota 2 Visita", value=3.50)
q3, q4, q5 = st.columns(3)
with q3: cuota_over = st.number_input("Cuota Over 2.5", value=1.95)
with q4: cuota_btts = st.number_input("Cuota BTTS SI", value=1.85)
with q5: cuota_cor = st.number_input("Cuota Over 8.5 Corners", value=1.80)

banca = st.number_input("Tu Banca S/", value=500.0)
st.write("Apuesta 2%:", round(banca*0.02, 2), "soles por apuesta")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["🎯 BUSCADOR PRO", "📊 FORMA", "⏱️ GOLES POR TIEMPO", "🤝 H2H + PRIMER GOL", "🏆 LIGA"])

with tab1:
    st.subheader("Calculador de Valor - Tu estilo")
    if st.button("🔥 ANALIZAR VALOR", use_container_width=True):
        pg_l = (gf_l/8 + gc_v/8)/2
        pg_v = (gf_v/8 + gc_l/8)/2
        total = pg_l + pg_v
        total_cor = cor_l + cor_v
        total_tar = tar_l + tar_v
        p1 = 0.35 + (pg_l-pg_v)*0.15
        p2 = 0.35 + (pg_v-pg_l)*0.15
        px = 1 - p1 - p2
        p_over = 0.30 + total*0.12
        p_btts = 0.35 + min(pg_l, pg_v)*0.15
        p_cor = 0.35 + total_cor*0.02
        p_tar = 0.30 + total_tar*0.08
        def valor(p,q): return round((p*q-1)*100,1)
        st.write(f"**{local} vs {visita}**")
        st.write(f"Goles esperados: Local {round(pg_l,2)} | Visita {round(pg_v,2)} | Total {round(total,2)}")
        st.write(f"Corners esperados: {round(total_cor,1)} | Tarjetas: {round(total_tar,1)}")
        st.write("---")
        st.write(f"Local: Prob {round(p1*100,1)}% | Valor {valor(p1,cuota1)}% {'✅ VALOR' if valor(p1,cuota1)>5 else '❌ Sin valor'}")
        st.write(f"Empate: Prob {round(px*100,1)}% | Valor {valor(px,cuotaX)}% {'✅ VALOR' if valor(px,cuotaX)>5 else '❌ Sin valor'}")
        st.write(f"Visita: Prob {round(p2*100,1)}% | Valor {valor(p2,cuota2)}% {'✅ VALOR' if valor(p2,cuota2)>5 else '❌ Sin valor'}")
        st.write(f"Over 2.5: Prob {round(p_over*100,1)}% | Valor {valor(p_over,cuota_over)}% {'✅ VALOR' if valor(p_over,cuota_over)>5 else '❌ Sin valor'}")
        st.write(f"BTTS SI: Prob {round(p_btts*100,1)}% | Valor {valor(p_btts,cuota_btts)}% {'✅ VALOR' if valor(p_btts,cuota_btts)>5 else '❌ Sin valor'}")
        st.write(f"Over 8.5 Corners: Prob {round(p_cor*100,1)}% | Valor {valor(p_cor,cuota_cor)}% {'✅ VALOR' if valor(p_cor,cuota_cor)>5 else '❌ Sin valor'}")
        st.write("Regla: Solo apuesta si Valor > 5%")

with tab2:
    st.subheader("📊 Tabla de Forma - Estilo SoccerStats (Ult 8)")
    st.write(f"**{local}:** {racha_l}")
    st.write(f"Goles a favor: {gf_l} | En contra: {gc_l} | Promedio gol: {round(gf_l/8,2)} por partido")
    st.write(f"**{visita}:** {racha_v}")
    st.write(f"Goles a favor: {gf_v} | En contra: {gc_v} | Promedio gol: {round(gf_v/8,2)} por partido")
    st.write("---")
    st.write("**¿Cómo leerlo?**")
    st.write("- Si un equipo tiene 3 G seguidas = Racha caliente, apuesta a su favor")
    st.write("- Si tiene 2 P seguidas = Racha fría, NO apuestes a su favor")
    st.write("- Si ambos tienen muchas G = Partido de goles, ve Over")

with tab3:
    st.subheader("⏱️ Goles por Tiempo - TU MERCADO ESTRELLA")
    st.write("Pon cuántos goles metió cada equipo en cada tramo en sus ult 8 partidos. Sácalo de SoccerStats / FootyStats")
    st.write(f"**{local}**")
    l1 = st.number_input(f"Goles {local} 0-15'", value=2)
    l2 = st.number_input(f"Goles {local} 16-30'", value=3)
    l3 = st.number_input(f"Goles {local} 31-45' (HT)", value=4)
    st.write(f"**{visita}**")
    v1 = st.number_input(f"Goles {visita} 0-15'", value=1)
    v2 = st.number_input(f"Goles {visita} 16-30'", value=2)
    v3 = st.number_input(f"Goles {visita} 31-45' (HT)", value=3)
    total_ht_local = l1+l2+l3
    total_ht_visita = v1+v2+v3
    st.write("---")
    st.write(f"**Goles en 1ER TIEMPO - {local}: {total_ht_local} en 8 partidos = {round(total_ht_local/8*100,0)}% de partidos con gol HT**")
    st.write(f"**Goles en 1ER TIEMPO - {visita}: {total_ht_visita} en 8 partidos = {round(total_ht_visita/8*100,0)}% de partidos con gol HT**")
    if total_ht_local >= 6 and total_ht_visita >= 6:
        st.success("✅ VERDE - Tu apuesta 1-4 goles HT va FUERTE. Ambos meten en HT")
    elif total_ht_local >= 5 or total_ht_visita >= 5:
        st.warning("⚠️ AMARILLO - Hay gol HT pero no es seguro. Apuesta chica")
    else:
        st.error("❌ ROJO - NO apuestes goles HT en este partido")
    st.write("**Tramo más goleador:**")
    st.write("Si la mayoría de goles son 31-45', el gol HT cae al final. Espera en vivo.")

with tab4:
    st.subheader("🤝 H2H + Primer Gol")
    st.write("Pon los últimos 5 enfrentamientos directos")
    h1 = st.text_input("H2H 1 (más reciente, ej: 2-1 Local)", "2-1")
    h2 = st.text_input("H2H 2", "1-1")
    h3 = st.text_input("H2H 3", "0-2")
    h4 = st.text_input("H2H 4", "3-1")
    h5 = st.text_input("H2H 5 (más viejo)", "1-0")
    st.write(f"Historial: {h1} | {h2} | {h3} | {h4} | {h5}")
    st.write("---")
    st.write("**¿Quién mete primero?**")
    prim_l = st.number_input(f"Veces que {local} metió primero en ult 8", value=5, min_value=0, max_value=8)
    prim_v = st.number_input(f"Veces que {visita} metió primero en ult 8", value=4, min_value=0, max_value=8)
    st.write(f"{local} mete primero: {round(prim_l/8*100,0)}% de veces")
    st.write(f"{visita} mete primero: {round(prim_v/8*100,0)}% de veces")
    if prim_l >= 6:
        st.success(f"✅ {local} suele meter primero. Bueno para tu apuesta de gol HT de Local")
    if prim_v >= 6:
        st.success(f"✅ {visita} suele meter primero. Bueno para tu apuesta de gol HT de Visita")
    st.write("**Regla H2H:** Si 2 o más H2H quedaron 0-0, NO apuestes goles. Si ninguno quedó 0-0, partido de goles.")

with tab5:
    st.subheader("🏆 Estadísticas de Liga - Estilo SoccerStats")
    st.write("Pon los datos de la liga de este partido (ej: Liga 1 Perú, Premier, etc.)")
    liga = st.text_input("Liga", "Liga 1 Perú")
    over15 = st.number_input(f"% Over 1.5 en {liga}", value=75)
    over25 = st.number_input(f"% Over 2.5 en {liga}", value=55)
    over35 = st.number_input(f"% Over 3.5 en {liga}", value=30)
    btts_liga = st.number_input(f"% BTTS en {liga}", value=52)
    cor85 = st.number_input(f"% Over 8.5 Corners en {liga}", value=65)
    cor95 = st.number_input(f"% Over 9.5 Corners en {liga}", value=50)
    st.write("---")
    st.write(f"**{liga}:**")
    st.write(f"Over 1.5: {over15}% | Over 2.5: {over25}% | Over 3.5: {over35}% | BTTS: {btts_liga}%")
    st.write(f"Corners Over 8.5: {cor85}% | Over 9.5: {cor95}%")
    if over25 > 60:
        st.success("✅ Liga goleadora - Vale Over 2.5")
    else:
        st.warning("⚠️ Liga poco goleadora - Mejor Under o BTTS NO")
    if cor85 > 65:
        st.success("✅ Liga de muchos córners - Vale Over 8.5 Corners")
