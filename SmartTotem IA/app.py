import streamlit as st
import plotly.graph_objects as go
import numpy as np
import random
import time

# ══════════════════════════════════════════════════════════
# CONFIGURACIÓN
# ══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="SmartTotem IA",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ══════════════════════════════════════════════════════════
# ESTILOS CSS
# ══════════════════════════════════════════════════════════
st.markdown("""
<style>

    .stApp{
        background:#020617;
        color:white;
    }

    .main-title{
        font-size:2.7rem;
        font-weight:800;
        color:#1D9E75;
        margin-bottom:0;
    }

    .sub-title{
        font-size:1rem;
        color:#94a3b8;
        margin-top:0;
    }

    .badge{
        background:#dcfce7;
        color:#166534;
        padding:4px 12px;
        border-radius:20px;
        font-size:0.78rem;
        font-weight:600;
    }

    .quote-box{
        background:#111827;
        border-left:4px solid #3b82f6;
        padding:1rem 1.2rem;
        border-radius:10px;
        color:#cbd5e1;
        font-size:0.92rem;
    }

    .chat-user{
        background:#1e40af;
        border-radius:12px 12px 2px 12px;
        padding:0.8rem 1rem;
        margin:8px 0;
        color:white;
        max-width:80%;
        margin-left:auto;
    }

    .chat-bot{
        background:#052e16;
        border-radius:12px 12px 12px 2px;
        border-left:3px solid #22c55e;
        padding:0.8rem 1rem;
        margin:8px 0;
        color:#dcfce7;
        max-width:80%;
    }

    .ifa-verde{
        background:#dcfce7;
        border:2px solid #1D9E75;
        border-radius:14px;
        padding:1.2rem;
        text-align:center;
        color:black;
    }

    .ifa-amarillo{
        background:#fef9c3;
        border:2px solid #eab308;
        border-radius:14px;
        padding:1.2rem;
        text-align:center;
        color:black;
    }

    .ifa-rojo{
        background:#fee2e2;
        border:2px solid #ef4444;
        border-radius:14px;
        padding:1.2rem;
        text-align:center;
        color:black;
    }

    .pitch-box{
        background:linear-gradient(135deg,#0f172a,#0b1120);
        color:#9FE1CB;
        border-radius:12px;
        padding:1.5rem;
        line-height:1.8;
        white-space:pre-wrap;
    }

</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# RESPUESTAS TOMY
# ══════════════════════════════════════════════════════════
def responder_tomy(texto):

    texto = texto.lower()

    # SALUD Y FATIGA
    if any(p in texto for p in [
        "me siento mal",
        "cansado",
        "cansada",
        "agotado",
        "agotada",
        "fatiga",
        "mareado",
        "mareada",
        "dolor"
    ]):
        return """
⚠️ Detecto señales de cansancio físico.

Te recomiendo:
✅ Descansar 5 minutos
✅ Tomar agua
✅ Reducir peso temporalmente
✅ Corregir postura corporal

SmartTotem IA puede ayudarte transportando productos automáticamente 💚
"""

    # QUÉ HACER
    elif any(p in texto for p in [
        "que debo hacer",
        "qué debo hacer",
        "que hago",
        "qué hago",
        "ayudame",
        "ayúdame"
    ]):
        return """
👇 Recomendaciones TOMY

🟢 Mantén postura recta
🟢 Descansa algunos minutos
🟢 Evita sobrecarga física
🟢 Usa seguimiento autónomo
🟢 Hidrátate constantemente

Tu salud es importante 💚
"""

    # HOLA
    elif any(p in texto for p in [
        "hola",
        "buenas",
        "hey",
        "hi"
    ]):
        return "¡Hola! Soy TOMY 🤖 el asistente inteligente del SmartTotem IA."

    # BLUETOOTH
    elif "bluetooth" in texto:
        return """
📡 El SmartTotem usa Bluetooth inteligente.

Funciones:
✅ Seguimiento automático
✅ Distancia segura
✅ Detección de movimiento
✅ Comunicación inteligente
"""

    # SEGUIR
    elif "seguir" in texto:
        return """
🤖 Puedo seguir automáticamente al vendedor.

Uso:
📡 Bluetooth
📷 Cámara IA
🧠 Sensores inteligentes
"""

    # VENTAS
    elif "ventas" in texto or "vender" in texto:
        return """
📈 Analizo patrones de venta.

Puedo ayudarte a:
✅ Detectar productos populares
✅ Mejorar ganancias
✅ Recomendar zonas de venta
✅ Optimizar inventario
"""

    # PRODUCTOS
    elif any(p in texto for p in [
        "productos",
        "frutas",
        "bebidas",
        "mecato",
        "carrito"
    ]):
        return """
📦 El SmartTotem tiene compartimentos organizados para:

🥭 Frutas
🥤 Bebidas
🍫 Mecato
📦 Productos rápidos de venta

Así se mejora el orden y acceso rápido durante la jornada.
"""

    # INTERNET
    elif "internet" in texto:
        return """
🔋 Muchas funciones trabajan sin internet.

El SmartTotem puede operar localmente mediante procesamiento inteligente.
"""

    # PESO
    elif "peso" in texto or "carga" in texto:
        return """
💪 El SmartTotem reduce esfuerzo físico.

Ayuda a disminuir:
✅ Dolor de espalda
✅ Fatiga muscular
✅ Sobrecarga ergonómica
"""

    # CAMARA
    elif "camara" in texto or "cámara" in texto:
        return """
📷 La cámara IA permite:

✅ Detectar postura
✅ Reconocer movimiento
✅ Mejorar seguridad
"""

    # SENSOR
    elif "sensor" in texto:
        return """
📡 Los sensores inteligentes ayudan a:

✅ Evitar obstáculos
✅ Seguir al vendedor
✅ Medir distancia
"""

    # GPS
    elif "gps" in texto:
        return """
📍 El GPS ayuda a analizar rutas y ubicación del SmartTotem.
"""

    # BATERÍA
    elif "bateria" in texto or "batería" in texto:
        return """
🔋 La batería inteligente permite largas jornadas de funcionamiento.
"""

    # PANEL SOLAR
    elif "solar" in texto:
        return """
☀️ El panel solar ayuda a recargar energía durante el día.
"""

    # PRECIO
    elif "precio" in texto:
        return """
💰 El proyecto busca apoyo institucional para ser accesible a vendedores ambulantes.
"""

    # GENERAL
    else:
        return """
Soy TOMY 🤖

Puedo ayudarte con:
✅ Fatiga
✅ Ventas
✅ Bluetooth
✅ Sensores
✅ Productos del carrito
✅ Funcionamiento SmartTotem

Ejemplos:
• "me siento cansado"
• "cómo funciona bluetooth"
• "qué productos lleva"
"""

# ══════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════
with st.sidebar:

    st.markdown("## 🤖 SmartTotem IA")

    st.markdown(
        '<span class="badge">Gestión de la Innovación — UAO 2026</span>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### 👥 Equipo")

    equipo = [
        "Juan Manuel Lopez",
        "Luz Angela Carabali",
        "Steban Mauricio Ramirez",
        "Valeria Paz"
    ]

    for integrante in equipo:
        st.markdown(f"- {integrante}")

    st.markdown("---")

    vista = st.selectbox(
        "Vista 3D",
        ["Perspectiva", "Frontal", "Lateral", "Superior"]
    )

    mostrar_grid = st.checkbox("Mostrar grilla", value=True)

    st.markdown("---")

    seccion = st.radio(
        "Módulo",
        [
            "🧊 Prototipo 3D",
            "💬 Asistente TOMY",
            "🩺 Simulador de fatiga",
            "📈 Análisis de ventas",
            "🚀 Pitch para inversores"
        ]
    )

# ══════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════
st.markdown(
    '<p class="main-title">SmartTotem IA</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Asistente urbano inteligente para vendedores ambulantes</p>',
    unsafe_allow_html=True
)

st.markdown("---")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Usuarios", "5")
c2.metric("Aceptación", "100%")
c3.metric("Tareas", "95%")
c4.metric("Tiempo", "4.6 min")
c5.metric("Carga física", "-80%")

st.markdown("---")

# ══════════════════════════════════════════════════════════
# FUNCIONES 3D
# ══════════════════════════════════════════════════════════
def add_box(fig, x0, x1, y0, y1, z0, z1, color, name, opacity=1):

    vx = [x0,x1,x1,x0,x0,x1,x1,x0]
    vy = [y0,y0,y1,y1,y0,y0,y1,y1]
    vz = [z0,z0,z0,z0,z1,z1,z1,z1]

    i = [0,0,0,1,1,2,4,4,4,5,5,6]
    j = [1,2,4,2,5,3,5,6,0,6,1,7]
    k = [2,3,5,6,6,7,6,7,1,7,2,3]

    fig.add_trace(
        go.Mesh3d(
            x=vx,
            y=vy,
            z=vz,
            i=i,
            j=j,
            k=k,
            color=color,
            opacity=opacity,
            name=name
        )
    )

def add_cylinder(fig, cx, cy, r, z0, z1, color, name, n=24):

    theta = np.linspace(0, 2*np.pi, n)

    xs = cx + r*np.cos(theta)
    ys = cy + r*np.sin(theta)

    for zf in [z0, z1]:

        fig.add_trace(
            go.Scatter3d(
                x=np.append(xs, xs[0]),
                y=np.append(ys, ys[0]),
                z=[zf]*(n+1),
                mode='lines',
                line=dict(color=color, width=4),
                showlegend=False
            )
        )

# ══════════════════════════════════════════════════════════
# PROTOTIPO 3D
# ══════════════════════════════════════════════════════════
if seccion == "🧊 Prototipo 3D":

    st.subheader("🧊 Prototipo 3D Inteligente")

    camaras = {
        "Perspectiva": dict(eye=dict(x=1.8, y=1.5, z=2.3)),
        "Frontal": dict(eye=dict(x=0, y=0.4, z=3)),
        "Lateral": dict(eye=dict(x=3, y=0.5, z=0)),
        "Superior": dict(eye=dict(x=0, y=3.5, z=0.1))
    }

    fig = go.Figure()

    # CUERPO PRINCIPAL
    add_box(fig, -0.7, 0.7, -0.45, 0.45, 0, 2.6, '#1e3a5f', 'Totem')

    # COMPARTIMENTO FRUTAS
    add_box(fig, -0.65, 0.65, -0.42, 0.42, 1.7, 2.4, '#22c55e', 'Frutas', 0.35)

    frutas = [
        (-0.3,-0.2),
        (0,-0.2),
        (0.3,-0.2),
        (-0.3,0.2),
        (0,0.2),
        (0.3,0.2)
    ]

    for fx, fy in frutas:
        add_cylinder(fig, fx, fy, 0.08, 1.75, 2.05, '#f59e0b', 'Fruta')

    # COMPARTIMENTO BEBIDAS
    add_box(fig, -0.65, 0.65, -0.42, 0.42, 0.9, 1.6, '#38bdf8', 'Bebidas', 0.35)

    bebidas = [
        (-0.35,-0.2),
        (-0.1,-0.2),
        (0.15,-0.2),
        (0.4,-0.2),
        (-0.35,0.2),
        (-0.1,0.2),
        (0.15,0.2),
        (0.4,0.2)
    ]

    for bx, by in bebidas:
        add_cylinder(fig, bx, by, 0.05, 0.95, 1.5, '#2563eb', 'Botella')

    # MECATO
    add_box(fig, -0.65, 0.65, -0.42, 0.42, 0.05, 0.8, '#facc15', 'Mecato', 0.35)

    paquetes = [
        (-0.35,-0.2),
        (0,-0.2),
        (0.35,-0.2),
        (-0.35,0.2),
        (0,0.2),
        (0.35,0.2)
    ]

    for px, py in paquetes:
        add_box(
            fig,
            px-0.07,
            px+0.07,
            py-0.07,
            py+0.07,
            0.1,
            0.28,
            '#f97316',
            'Paquete',
            0.9
        )

    # COMPONENTES
    add_box(fig, -0.35, 0.35, 0.46, 0.5, 2.0, 2.45, '#00ffaa', 'Pantalla')
    add_box(fig, -0.45, 0.45, -0.15, 0.15, 2.65, 2.72, '#0f172a', 'Solar')
    add_box(fig, -0.2, 0.2, -0.35, -0.15, -0.05, 0.3, '#16a34a', 'Bateria')

    # RUEDAS
    ruedas = [
        (0.65,-0.4),
        (0.65,0.4),
        (-0.65,-0.4),
        (-0.65,0.4)
    ]

    for wx, wy in ruedas:
        add_cylinder(fig, wx, wy, 0.18, -0.2, 0.02, '#111827', 'Rueda')

    fig.update_layout(
        scene=dict(
            camera=camaras[vista],
            bgcolor='#020617',
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False)
        ),
        paper_bgcolor='#020617',
        plot_bgcolor='#020617',
        height=700
    )

    st.plotly_chart(fig, use_container_width=True)

# ══════════════════════════════════════════════════════════
# CHAT TOMY
# ══════════════════════════════════════════════════════════
elif seccion == "💬 Asistente TOMY":

    st.subheader("💬 Asistente TOMY")

    st.markdown("""
    <div class='quote-box'>
    Pregunta sobre ventas, productos, Bluetooth, sensores o fatiga.
    </div>
    """, unsafe_allow_html=True)

    if "chat" not in st.session_state:
        st.session_state.chat = [
            {
                "role":"assistant",
                "content":"¡Hola! Soy TOMY 🤖 ¿En qué puedo ayudarte hoy?"
            }
        ]

    # MOSTRAR CHAT
    for msg in st.session_state.chat:

        if msg["role"] == "user":

            st.markdown(
                f"<div class='chat-user'>🧑 {msg['content']}</div>",
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"<div class='chat-bot'>🤖 {msg['content']}</div>",
                unsafe_allow_html=True
            )

    pregunta = st.chat_input("Escribe tu pregunta...")

    if pregunta:

        st.session_state.chat.append({
            "role":"user",
            "content":pregunta
        })

        respuesta = responder_tomy(pregunta)

        time.sleep(0.7)

        st.session_state.chat.append({
            "role":"assistant",
            "content":respuesta
        })

        st.rerun()

    if st.button("🗑️ Limpiar conversación"):

        st.session_state.chat = [
            {
                "role":"assistant",
                "content":"Conversación reiniciada 🚀"
            }
        ]

        st.rerun()

# ══════════════════════════════════════════════════════════
# FATIGA
# ══════════════════════════════════════════════════════════
elif seccion == "🩺 Simulador de fatiga":

    st.subheader("🩺 Simulador de Fatiga")

    col1, col2 = st.columns(2)

    with col1:

        peso = st.slider("Peso transportado", 5, 120, 45)
        horas = st.slider("Horas trabajadas", 1, 14, 8)

        postura = st.selectbox(
            "Postura",
            ["Excelente", "Buena", "Regular", "Mala"]
        )

    with col2:

        valor = peso * 0.4 + horas * 4

        if postura == "Regular":
            valor += 10

        elif postura == "Mala":
            valor += 20

        ifa = min(100, int(valor))

        if ifa < 40:
            clase = "ifa-verde"
            emoji = "🟢"
            estado = "Bajo riesgo"

        elif ifa < 70:
            clase = "ifa-amarillo"
            emoji = "🟡"
            estado = "Riesgo moderado"

        else:
            clase = "ifa-rojo"
            emoji = "🔴"
            estado = "Riesgo alto"

        st.markdown(f"""
        <div class='{clase}'>
            <h1>{emoji}</h1>
            <h1>IFA {ifa}/100</h1>
            <h3>{estado}</h3>
        </div>
        """, unsafe_allow_html=True)

        st.progress(ifa / 100)

# ══════════════════════════════════════════════════════════
# VENTAS
# ══════════════════════════════════════════════════════════
elif seccion == "📈 Análisis de ventas":

    st.subheader("📈 Ventas del día")

    mango = st.number_input("Mangos vendidos", 0, 200, 15)
    agua = st.number_input("Botellas vendidas", 0, 200, 20)
    mecato = st.number_input("Mecatos vendidos", 0, 200, 10)

    total = mango*1200 + agua*1500 + mecato*800

    st.metric("Ganancia estimada", f"${total:,.0f} COP")

    if st.button("Generar recomendación"):

        recomendaciones = [
            "🥤 Lleva más bebidas frías mañana.",
            "🥭 El mango tuvo buena salida.",
            "📦 Reduce mecato y aumenta fruta.",
            "📍 Prueba vender cerca de estaciones."
        ]

        st.success(random.choice(recomendaciones))

# ══════════════════════════════════════════════════════════
# PITCH
# ══════════════════════════════════════════════════════════
elif seccion == "🚀 Pitch para inversores":

    st.subheader("🚀 Pitch SmartTotem IA")

    audiencia = st.selectbox(
        "Audiencia",
        [
            "Inversionistas",
            "Alcaldía",
            "ONG",
            "Startup"
        ]
    )

    if st.button("Generar pitch"):

        pitch = f"""
SmartTotem IA transforma la vida de vendedores ambulantes mediante un tótem autónomo inteligente.

Integra:
🤖 Seguimiento automático
📡 Sensores inteligentes
🔋 Energía solar
📈 Analítica de ventas
🩺 Monitoreo ergonómico

Ayuda a mejorar salud, productividad y calidad de vida.

Presentación dirigida a: {audiencia} 🚀
"""

        st.markdown(
            f"<div class='pitch-box'>{pitch}</div>",
            unsafe_allow_html=True
        )