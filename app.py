# ===== MODO COMBINADA - ESTILO RACHA SPORTS =====
st.markdown("---")
st.markdown("## 🎯 ARMAR COMBINADA")
st.caption("1 mercado por partido, en partidos DIFERENTES. 4 o 5 partidos máximo. Solo entra si es +80%.")

banca_combinada = st.number_input("Tu Banca para combinada S/", value=500.0, key="banca_comb")
stake_comb = banca_combinada * 0.01
st.info(f"Apuesta para combinada: **S/{stake_comb:.0f} (1% de tu banca)** - Nunca más, porque si falla 1 pierdes todo.")

partidos_comb = []

for i in range(1, 6):
    st.markdown(f"### Partido {i}")
    c1, c2, c3 = st.columns(3)
    with c1:
        partido = st.text_input(f"Partido {i} (Ej: Rodez vs Reims)", "", key=f"partido_{i}")
    with c2:
        mercado = st.selectbox(f"Mercado {i}", [
            "Menos de 4,5 goles",
            "Más de 6,5 córners",
            "Menos de 13,5 córners",
            "Más de 1,5 goles",
            "Menos de 5,5 goles"
        ], key=f"mercado_{i}")
    with c3:
        prob = st.number_input(f"% Probabilidad {i}", value=83, min_value=0, max_value=100, key=f"prob_{i}")
        cuota = st.number_input(f"Cuota {i}", value=1.20, step=0.01, key=f"cuota_{i}")

    if partido:
        if prob >= 80:
            st.success(f"✅ {partido} - {mercado} - {prob}% - SIRVE PARA LA COMBINADA")
            partidos_comb.append((partido, mercado, prob, cuota))
        elif prob >= 70:
            st.warning(f"🟡 {partido} - {mercado} - {prob}% - DUDOSO, mejor no meterlo")
        else:
            st.error(f"❌ {partido} - {mercado} - {prob}% - NO SIRVE, es muy riesgoso")

if st.button("🎯 ARMAR MI COMBINADA"):
    if len(partidos_comb) < 4:
        st.error("Te faltan partidos. Necesitas mínimo 4 que sean ✅ +80%")
    else:
        cuota_total = 1.0
        prob_total = 1.0
        for p, m, pr, cu in partidos_comb:
            cuota_total *= cu
            prob_total *= (pr/100)
        
        st.markdown("### 🧾 TU BOLETO - COMO EN RACHA SPORTS")
        for p, m, pr, cu in partidos_comb:
            st.write(f"✅ {p} - {m} - {pr}% - Cuota {cu}")

        st.success(f"**Cuota Total: {cuota_total:.2f}**")
        st.write(f"Probabilidad de que se dé toda: **{prob_total*100:.1f}%**")
        st.warning(f"**Si apuestas S/{stake_comb:.0f} ganas S/{stake_comb*cuota_total:.2f}**")
        st.caption("Si falla 1 de 5, pierdes los S/5. Por eso es 1%, no 2%.")

        if prob_total*100 < 30:
            st.error("⚠️ Esta combinada es muy difícil, menos de 30%. Mejor quita 1 partido.")
        elif cuota_total < 2.0:
            st.warning("Cuota muy baja, no vale la pena el riesgo. Busca 1 partido más.")
        else:
            st.success("✅ Combinada bien armada, como la de tu foto. ¡Suerte!")
