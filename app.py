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
