# dashboard_redes_sociales_streamlit.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Redes Sociales", layout="wide")
st.title("Informe de Rendimiento en Redes Sociales")

# -------------------------
# 1. Datos de Alcance por Tipo de Contenido
# -------------------------
alcance_tipo = pd.DataFrame({
    "Tipo": ["Fotos","Videos & Reels"],
    "Alcance_Total": [123847, 7871]
})

st.subheader("Alcance Total por Tipo de Contenido")
st.bar_chart(alcance_tipo.set_index("Tipo"))

# -------------------------
# 2. Eficiencia por Trimestre
# -------------------------
eficiencia = pd.DataFrame({
    "Trimestre": ["Q1 2024","Q2 2024","Q3 2024","Q4 2024"],
    "Fotos_Publicaciones": [7,21,4,3],
    "Fotos_AlcancePorPublicacion": [2851,3429,3513,4809],
    "Videos_Publicaciones": [3,9,4,1],
    "Videos_AlcancePorPublicacion": [327,528,325,295]
})

st.subheader("Alcance por Publicación por Trimestre")
tipo_contenido = st.selectbox("Selecciona tipo de contenido:", ["Fotos","Videos & Reels"])

if tipo_contenido == "Fotos":
    fig1 = px.bar(eficiencia, x="Trimestre", y="Fotos_AlcancePorPublicacion",
                  labels={"Fotos_AlcancePorPublicacion":"Alcance por Publicación"})
else:
    fig1 = px.bar(eficiencia, x="Trimestre", y="Videos_AlcancePorPublicacion",
                  labels={"Videos_AlcancePorPublicacion":"Alcance por Publicación"})
st.plotly_chart(fig1, use_container_width=True)

# -------------------------
# 3. Alcance Trimestral Total
# -------------------------
alcance_trimestral = pd.DataFrame({
    "Año": [2024,2024,2025,2025,2025],
    "Trimestre": ["Q1","Q4","Q1","Q2","Q3"],
    "Alcance_Fotos": [3391,14427,19957,72017,14055],
    "Alcance_Videos": [546,295,982,4749,1300],
    "Mes_Top": ["Marzo","Noviembre","Marzo","Abril","Agosto"],
    "Alcance_Mes": [3937,6530,11123,54295,12465]
})
st.subheader("Alcance por Trimestre y Mes Destacado")
fig2 = px.line(alcance_trimestral, x="Trimestre", y=["Alcance_Fotos","Alcance_Videos"],
               labels={"value":"Alcance","variable":"Tipo de Contenido"})
st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# 4. Alcance por Hora
# -------------------------
horas = pd.DataFrame({
    "Hora": ["0-3","6-9","9-12","12-15","15-18","18-21"],
    "Alcance_2024": [0,0,6530,11834,0,294],
    "Alcance_2025": [0,19275,59096,17279,15256,1441]
})
st.subheader("Alcance por Horas de Publicación")
fig3 = px.bar(horas, x="Hora", y=["Alcance_2024","Alcance_2025"], barmode="group",
              labels={"value":"Alcance","variable":"Año"})
st.plotly_chart(fig3, use_container_width=True)

# -------------------------
# 5. Días con Mayor Alcance
# -------------------------
dias_top = pd.DataFrame({
    "Día": ["Miércoles","Jueves","Martes"],
    "Ocurrencias": [5,3,3]
})
st.subheader("Días con Mayor Alcance")
st.bar_chart(dias_top.set_index("Día"))

# -------------------------
# 6. Engagement
# -------------------------
engagement = pd.DataFrame({
    "Tipo": ["Fotos Activos","Fotos Pasivos","Videos Pasivos","Reels Pasivos"],
    "Clicks": [12415,4372,156,5]
})
st.subheader("Clicks y Engagement")
st.dataframe(engagement)

st.markdown("""
**Observaciones Clave:**
- Fotos generan más engagement activo.
- Mejor horario de publicación: 9:00–15:00.
- Mejor día: miércoles.
""")

# -------------------------
# 7. Outliers
# -------------------------
outliers = pd.DataFrame({
    "Propiedad": ["Casa, terreno. Uchupucun","Casa. Machangara","Casa. Misicata",
                  "Casa. PaseodelosCañaris","Casa. SanJuanpamba","Casa. Sidcay (Fotos)",
                  "Lotes. Azogues","Quinta. Déleg","Terreno. ElTablón","Terreno. Ricaurte"],
    "Precio_USD": [24900,119000,138000,145000,145800,153000,36000,114000,68000,46000],
    "Alcance": [5244,6530,4731,6204,5483,11373,4578,16465,4315,8058]
})
st.subheader("Publicaciones Destacadas / Outliers")
st.dataframe(outliers)

# -------------------------
# 8. Recomendaciones
# -------------------------
st.subheader("Recomendaciones")
st.markdown("""
1. Priorizar fotos para mayor alcance.
2. Usar videos cortos y reels para retención y VTR.
3. Publicar entre 9:00–15:00 y principalmente los miércoles.
4. Mezclar contenido de alto alcance con alto engagement.
5. Monitorear outliers para aprender mejores prácticas.
""")

# -------------------------
# 9. Conclusiones
# -------------------------
st.subheader("Conclusiones")
st.markdown("""
- Mejor tipo de contenido: Fotos.
- Engagement rate: 13.47%.
- Horario óptimo: 9:00–15:00.
- Día óptimo: miércoles.
- Fotos generan más clicks activos.
""")
