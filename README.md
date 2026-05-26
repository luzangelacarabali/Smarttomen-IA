# 🛒 Smarttomen IA — Simulador de Fatiga para Vendedores Ambulantes

Aplicación web desarrollada en **Streamlit** como parte del proyecto **Smarttomen IA**, que utiliza un modelo de **Machine Learning (Random Forest Regressor)** para estimar el nivel de fatiga acumulada en vendedores ambulantes y generar recomendaciones personalizadas de carga, descanso y bienestar físico.

Este sistema busca apoyar la toma de decisiones mediante inteligencia artificial, contribuyendo a la mejora de las condiciones laborales en el comercio informal urbano.

**Proyecto:** Smarttomen IA — Taller 3: Prototipado y Validación de Soluciones Innovadoras
**Curso:** Gestión de la Innovación · Universidad Autónoma de Occidente · 2026
**Equipo:** Juan Manuela López · Luz Angela Carabalí · Esteban Mauricio Ramírez · Valeria Paz

---

## 🧠 Justificación del proyecto

El proyecto **Smarttomen IA** surge como respuesta a una problemática real dentro del comercio informal urbano: las condiciones de trabajo de los vendedores ambulantes, quienes enfrentan diariamente altas cargas físicas, largas jornadas laborales y un constante desgaste corporal sin contar con herramientas tecnológicas que les ayuden a gestionar adecuadamente su esfuerzo. Esta situación incrementa el riesgo de fatiga acumulada, lesiones musculoesqueléticas y deterioro de la calidad de vida laboral.

En este contexto, se identifica la necesidad de una solución que permita comprender, estimar y prevenir el desgaste físico asociado a estas actividades. Muchos de estos trabajadores no tienen acceso a herramientas digitales que les ayuden a planificar su carga o a optimizar sus rutinas, lo que genera una brecha importante en términos de salud y bienestar laboral.

Desde el punto de vista del impacto social, Smarttomen IA busca contribuir a la dignificación del trabajo informal mediante el uso de inteligencia artificial aplicada al bienestar humano. A través de recomendaciones personalizadas sobre carga, descanso y esfuerzo físico, la solución ayuda a reducir riesgos de salud, mejorar las condiciones laborales y fomentar el autocuidado en entornos de alta exigencia física. Esto no solo impacta directamente a los usuarios, sino que también promueve una mayor conciencia sobre la importancia de la salud ocupacional en el trabajo informal.

En cuanto a la innovación, el proyecto integra inteligencia artificial mediante modelos de aprendizaje automático, junto con principios de ergonomía y diseño centrado en el usuario. Esta combinación permite transformar datos sobre esfuerzo físico en recomendaciones inteligentes y personalizadas, aportando valor en un contexto donde este tipo de soluciones tecnológicas aún es limitado. Smarttomen IA se posiciona como un asistente urbano inteligente que convierte la información en decisiones útiles para mejorar la calidad de vida del usuario.

En conjunto, Smarttomen IA representa una propuesta innovadora con enfoque social, que utiliza la tecnología no solo como herramienta técnica, sino como un medio para generar bienestar, reducir el riesgo físico y apoyar a una población históricamente poco atendida por soluciones tecnológicas avanzadas.

---

## ▶️ CÓMO EJECUTAR LA APLICACIÓN (paso a paso)

### 🔹 Requisito previo: tener Python instalado

* Descarga Python desde: [https://www.python.org/downloads/](https://www.python.org/downloads/)
* Versión recomendada: Python 3.10 o superior
* Durante la instalación activa la opción **"Add Python to PATH"**

---

### 🔹 Paso 1 — Abrir la terminal

* **Windows:** CMD o PowerShell
* **Mac:** Terminal
* **Linux:** Ctrl + Alt + T

---

### 🔹 Paso 2 — Ir a la carpeta del proyecto

```bash
cd ruta/donde/guardaste/la/carpeta/smarttomen-ia
```

Ejemplo:

```bash
cd C:\Users\TuNombre\Downloads\smarttomen-ia
```

---

### 🔹 Paso 3 — Instalar dependencias

```bash
pip install -r requirements.txt
```

---

### 🔹 Paso 4 — Ejecutar la aplicación

```bash
streamlit run app.py
```

La app se abrirá en:

```
http://localhost:8501
```

---

## 📱 ¿Cómo usar Smarttomen IA?

1. Ingresa a la sección **“Perfil del usuario y carga”**
2. Ajusta los parámetros (edad, peso, horas de trabajo, carga, distancia, etc.)
3. Haz clic en **“Calcular nivel de fatiga”**
4. Consulta los resultados:

   * Índice de Fatiga Acumulada (IFA) de 0 a 100
   * Nivel de riesgo (🟢 bajo / 🟡 medio / 🔴 alto)
   * Carga máxima recomendada
   * Pausas sugeridas
   * Recomendaciones personalizadas basadas en IA
5. Descarga el resumen si lo necesitas

---

## 🔬 Sobre el modelo de IA

| Aspecto              | Detalle                                                                                             |
| -------------------- | --------------------------------------------------------------------------------------------------- |
| Algoritmo            | Random Forest Regressor                                                                             |
| Variables de entrada | Edad, peso corporal, horas trabajadas, peso de carga, distancia recorrida, hidratación, temperatura |
| Variable de salida   | Índice de Fatiga Acumulada (IFA) 0–100                                                              |
| Dataset              | 800 perfiles sintéticos basados en guías NIOSH                                                      |
| Precisión (R²)       | ~0.87                                                                                               |
| Error promedio (MAE) | ~4 puntos IFA                                                                                       |

---

## 📚 Referencias

* Waters et al. (1994). *Revised NIOSH Lifting Equation*. NIOSH.
* CDC/NIOSH (2007). *Ergonomic Guidelines for Manual Material Handling*.
* Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python*. JMLR.

