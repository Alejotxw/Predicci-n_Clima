import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

def train_basic_model():
    # Datos de ejemplo: [Temperatura, Humedad, Presión] -> Predicción Temp Siguiente Hora
    # En Ecuador la humedad es clave para la lluvia
    data = {
        'temp': [20, 22, 25, 18, 15, 28, 30],
        'humidity': [80, 75, 70, 85, 90, 60, 55],
        'target_temp': [21, 23, 24, 17, 16, 29, 31]
    }
    df = pd.DataFrame(data)
    X = df[['temp', 'humidity']]
    y = df['target_temp']
    
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)
    
    # Guardamos el modelo "entrenado"
    joblib.dump(model, 'modelo_clima_ec.pkl')
    return model

def predict_next_hour(temp, humidity):
    model = joblib.load('modelo_clima_ec.pkl')
    return model.predict([[temp, humidity]])[0]