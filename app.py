import streamlit as st
import requests
import json

# --- CONFIGURACIÓN ---
# ⚠️ Remplaza con tu API KEY de DeepSeek
DEEPSEEK_KEY = "" 

st.set_page_config(page_title="IA Weather Dashboard", layout="wide")

st.title("🤖 Dashboard Meteorológico impulsado por IA")
st.markdown("---")

# 1. Entrada del usuario
ciudad = st.sidebar.text_input("Ciudad de Ecuador", "Quito")
dias_prediccion = st.sidebar.slider("Días de predicción", 1, 3, 1)

btn_analizar = st.sidebar.button("Analizar con IA")

if btn_analizar:
    with st.spinner(f"DeepSeek está analizando el clima en {ciudad}..."):
        
        # 2. PROMPT DE INGENIERÍA: Pedimos datos + análisis
        # Le pedimos a la IA que actúe como una API y como analista.
        prompt = f"""
        Actúa como un servicio de datos meteorológicos y un meteorólogo experto en Ecuador.
        Para la ciudad de {ciudad}, proporciona datos actuales y un pronóstico para los próximos {dias_prediccion} días.
        
        Devuelve la respuesta EXCLUSIVAMENTE en formato JSON con la siguiente estructura:
        {{
            "actual": {{
                "temperatura": "número",
                "humedad": "número%",
                "descripcion": "texto",
                "sensacion": "número"
            }},
            "pronostico": [
                {{"dia": "texto", "temp_max": "número", "temp_min": "número", "estado": "texto"}}
            ],
            "consejo_ia": "texto corto de consejo"
        }}
        """

        try:
            # 3. Llamada a la API de DeepSeek
            response = requests.post(
                "https://api.deepseek.com/chat/completions",
                headers={"Authorization": f"Bearer {DEEPSEEK_KEY}"},
                json={
                    "model": "deepseek-chat",
                    "messages": [
                        {"role": "system", "content": "Eres un experto en clima de Ecuador que devuelve JSON."},
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": 0.3 # Baja temperatura para datos precisos
                }
            )
            
            # 4. Parsear respuesta
            content = response.json()['choices'][0]['message']['content']
            # Limpiar por si la IA añade markdown extra
            json_text = content.replace("```json", "").replace("```", "").strip()
            data = json.loads(json_text)

            # 5. Visualización en Streamlit
            st.header(f"Reporte para {ciudad}")
            
            # --- Métricas Actuales ---
            col1, col2, col3 = st.columns(3)
            col1.metric("Temperatura", f"{data['actual']['temperatura']}°C")
            col2.metric("Sensación", f"{data['actual']['sensacion']}°C")
            col3.metric("Humedad", data['actual']['humedad'])
            st.subheader(f"Estado: {data['actual']['descripcion']}")

            st.markdown("---")
            
            # --- Pronóstico ---
            st.subheader("🗓️ Pronóstico")
            df_forecast = json.dumps(data['pronostico'])
            # Usamos streamlit para mostrar el JSON como tabla
            st.json(data['pronostico']) 

            # --- Consejo IA ---
            st.markdown("---")
            st.subheader("🤖 Consejo del Meteorólogo IA")
            st.success(data['consejo_ia'])

        except Exception as e:
            st.error(f"Error al procesar la solicitud: {e}")
            st.write("Respuesta cruda de la IA:", content if 'content' in locals() else "Sin respuesta")

else:
    st.info("Ingresa una ciudad en la barra lateral y presiona 'Analizar con IA'")