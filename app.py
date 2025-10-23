import streamlit as st
from datetime import datetime, date
import time

# Configuración de la página
st.set_page_config(
    page_title="Nos Vemos Pronto 🎉",
    page_icon="🎈",
    layout="centered"
)

# Estilos visuales
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #3b82f6, #06b6d4);
        color: white;
        font-family: 'Poppins', sans-serif;
        text-align: center;
    }
    .title {
        font-size: 50px;
        font-weight: 800;
        margin-top: 80px;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.3);
    }
    .subtitle {
        font-size: 25px;
        margin-top: 20px;
    }
    .contador {
        font-size: 30px;
        margin-top: 40px;
        font-weight: bold;
        color: #fff;
        text-shadow: 2px 2px 10px #00000066;
    }
    .final {
        font-size: 45px;
        margin-top: 80px;
        font-weight: bold;
        color: #fff;
        text-shadow: 2px 2px 12px #ffb703;
    }
    </style>
""", unsafe_allow_html=True)

# Fecha objetivo exacta (día del evento)
fecha_evento = datetime(2025, 10, 26, 0, 0, 0)

# Mostrar título principal
st.markdown("<div class='title'>👋 ¡HOLA!</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Nos vemos muy pronto 🎉</div>", unsafe_allow_html=True)

# Zona del contador en vivo
contador_placeholder = st.empty()

# Loop que actualiza el contador
while True:
    ahora = datetime.now()
    diferencia = fecha_evento - ahora

    if diferencia.total_seconds() <= 0:
        # Si ya llegó el día, mostramos el mensaje especial
        st.markdown("<div class='final'>🎊 ¡HOY ES EL DÍA! 🎊</div>", unsafe_allow_html=True)
        st.markdown("<div class='subtitle'>¡Por fin llegó nuestro gran momento! 💫</div>", unsafe_allow_html=True)
        st.snow()  # ❄️ efecto visual de celebración
        break

    # Calcular días, horas, minutos, segundos
    dias = diferencia.days
    horas, resto = divmod(diferencia.seconds, 3600)
    minutos, segundos = divmod(resto, 60)

    # Mostrar el contador
    contador_placeholder.markdown(
        f"<div class='contador'>{dias} días • {horas:02d}h:{minutos:02d}m:{segundos:02d}s</div>",
        unsafe_allow_html=True
    )

    # Pausa de 1 segundo antes de actualizar
    time.sleep(1)

