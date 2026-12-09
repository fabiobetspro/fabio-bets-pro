import streamlit as st
st.title("FABIO BETS PRO")
st.write("TODOS LOS ANALISIS")

local = st.text_input("Equipo Local", "Universitario")
visita = st.text_input("Equipo Visitante", "Alianza Lima")
gf_l = st.number_input("Goles a favor Local ult 5", value=8.0)
gc_l = st.number_input("Goles en contra Local ult 5", value=4.0)
gf_v = st.number_input("Goles a favor Visita ult 5", value=7.0)
gc_v = st.number_input("Goles en contra Visita ult 5", value=5.0)
cor_l = st.number_input("Corners Local", value=5.5)
cor_v = st.number_input("Corners Visita", value=4.5)
tar_l = st.number_input("Tarjetas Local", value=2.5)
tar_v = st.number_input("Tarjetas Visita", value=3.0)

st.write("CUOTAS")
q1 = st.number_input("Cuota 1 Local", value=2.10)
qx = st.number_input("Cuota X Empate", value=3.20)
q2 = st.number_input("Cuota 2 Visita", value=3.50)
q_over25 = st.number_input("Cuota Over 2.5", value=1.95)
q_btts = st.number_input("Cuota BTTS SI", value=1.85)
q_cor = st.number_input("Cuota Over 8.5 Corners", value=1.80)
q_tar = st.number_input("Cuota Over 3.5 Tarjetas", value=1.90)

if st.button("ANALIZAR TODO"):
    pg_l = (gf_l/5 + gc_v/5)/2
    pg_v = (gf_v/5 + gc_l/5)/2
    total = pg_l + pg_v
    total_cor = cor_l + cor_v
    total_tar = tar_l + tar_v
    p1 = 0.35 + (pg_l-pg_v)*0.15
    p2 = 0.35 + (pg_v-pg_l)*0.15
    px = 1 - p1 - p2
    p_over = 0.30 + total*0.12
    p_btts = 0.50
    p_cor = 0.35 + total_cor*0.02
    p_tar = 0.30 + total_tar*0.08
    v1 = round((p1*q1-1)*100,1)
    vx = round((px*qx-1)*100,1)
    v2 = round((p2*q2-1)*100,1)
    vo = round((p_over*q_over25-1)*100,1)
    vb = round((p_btts*q_btts-1)*100,1)
    vc = round((p_cor*q_cor-1)*100,1)
    vt = round((p_tar*q_tar-1)*100,1)
    st.write("RESULTADO")
    st.write(local, "vs", visita)
    st.write("Goles Local:", round(pg_l,2))
    st.write("Goles Visita:", round(pg_v,2))
    st.write("Total Goles:", round(total,2))
    st.write("Total Corners:", round(total_cor,1))
    st.write("Total Tarjetas:", round(total_tar,1))
    st.write("--- 1X2 ---")
    st.write("Local:", round(p1*100,1), "% Valor:", v1, "%")
    st.write("Empate:", round(px*100,1), "% Valor:", vx, "%")
    st.write("Visita:", round(p2*100,1), "% Valor:", v2, "%")
    st.write("--- GOLES ---")
    st.write("Over 2.5:", round(p_over*100,1), "% Valor:", vo, "%")
    st.write("BTTS SI:", round(p_btts*100,1), "% Valor:", vb, "%")
    st.write("Over Corners:", round(p_cor*100,1), "% Valor:", vc, "%")
    st.write("Over Tarjetas:", round(p_tar*100,1), "% Valor:", vt, "%")
    st.write("Si Valor mayor a 5, HAY VALOR")
