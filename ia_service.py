import requests

DEEPSEEK_KEY = "sk-c76f7a44fd974f04ad7593aa6777f170" # ⚠️ Remplaza esto

def obtener_analisis_clima(ciudad, temperatura, humedad, descripcion):
    """
    Envía los datos del clima a DeepSeek para obtener una recomendación profesional.
    """
    
    # Prompt estructurado para contexto Ecuatoriano
    prompt = f"""
    Eres un meteorólogo experto en el clima de Ecuador.
    Analiza la siguiente situación para la ciudad de {ciudad}:
    - Temperatura: {temperatura}°C
    - Humedad: {humedad}%
    - Descripción: {descripcion}
    
    Proporciona:
    1. Una breve explicación técnica de por qué ocurre este clima.
    2. Recomendaciones de vestimenta o actividades para los ciudadanos.
    
    Mantén la respuesta concisa y en español.
    """

    url = "https://api.deepseek.com/chat/completions"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Eres un asistente meteorológico experto en Ecuador."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7 # Creatividad moderada
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status() # Lanza error si la API falla
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"Error al conectar con la IA: {e}"