# 🌦️ Dashboard Climático IA (Ecuador)

Una aplicación web interactiva construida con **Streamlit** que utiliza la inteligencia artificial de **DeepSeek** para analizar el clima actual y pronosticar los próximos días en las principales ciudades de Ecuador.



## 🚀 Características

* **Análisis Inteligente:** Utiliza DeepSeek para interpretar datos climáticos y ofrecer recomendaciones personalizadas.
* **Cobertura de Ecuador:** Enfocado en las principales ciudades ecuatorianas.
* **Formato JSON:** La IA devuelve datos estructurados para su visualización.
* **Interfaz Moderna:** Creado con Streamlit para una experiencia de usuario rápida y limpia.

## 🛠️ Arquitectura
```
├── 📄 LICENSE
├── 📝 README.md
├── 🐍 app.py
├── 🐍 ia_service.py
├── 🐍 model_logic.py
└── 📄 requirements.txt
```

## 📋 Requisitos Previos

Antes de ejecutar la aplicación, asegúrate de tener instalado:

1.  Python 3.8 o superior.
2.  Una API Key de **DeepSeek**.

## ⚙️ Instalación y Configuración

1.  **Clonar el repositorio:**
    ```bash
    git clone [URL-DE-TU-REPOSITORIO]
    cd [NOMBRE-DE-TU-CARPETA]
    ```

2.  **Instalar las dependencias:**
    ```bash
    pip install streamlit requests
    ```

3.  **Configurar la API Key:**
    Abre el archivo `app.py` y busca la línea `DEEPSEEK_KEY = "TU_DEEPSEEK_API_KEY"`.
    Reemplaza `"TU_DEEPSEEK_API_KEY"` por tu clave real de DeepSeek.

## 🏃‍♂️ Ejecución

Para iniciar la aplicación, ejecuta el siguiente comando en tu terminal:

```bash
streamlit run app.py
