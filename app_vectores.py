import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Estudio de Vectores", layout="wide")
st.title("Guía Interactiva y Calculadora de Vectores")

tab1, tab2, tab3, tab4 = st.tabs([
    "1. Teoría y Fórmulas",
    "2. Calculadora y Gráfico",
    "3. Guía Resuelta (12 Ejercicios)",
    "4. Quiz de Práctica"
])

with tab1:
    st.header("Conceptos Fundamentales")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Magnitudes Escalares")
        st.write("Quedan definidas solo con un número y su unidad de medida.")
        st.markdown("- **Ejemplos:** Tiempo, masa ($4\\text{ kg}$), longitud ($15\\text{ m}$), temperatura ($25^\\circ\\text{C}$), energía.")
        
        st.subheader("Elementos de un Vector")
        st.markdown("- **Módulo ($|\\vec{a}|$):** Longitud o tamaño del vector (siempre positivo).")
        st.markdown("- **Dirección:** Recta que lo contiene o cualquier paralela a ella.")
        st.markdown("- **Sentido:** Orientación indicada por la punta de la flecha.")
        st.markdown("- **Vector Nulo ($\\vec{0}$):** Módulo igual a cero; origen y extremo coinciden.")

    with col2:
        st.subheader("Magnitudes Vectoriales")
        st.write("Requieren módulo, dirección y sentido para quedar determinadas.")
        st.markdown("- **Ejemplos:** Desplazamiento, velocidad, aceleración, fuerza, torque, campo eléctrico.")
        
        st.subheader("Relaciones entre Vectores")
        st.markdown("- **Igualdad:** Tienen igual módulo, dirección y sentido.")
        st.markdown("- **Inversos u Opuestos ($\\vec{a}$ y $-\\vec{a}$):** Igual módulo y dirección, pero sentido contrario.")

    st.divider()
    st.header("Fórmulas Clave de la Guía")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("**Coordenadas Cartesianas y Polares**")
        st.latex(r"a_x = |\vec{a}|\cos\theta \quad ; \quad a_y = |\vec{a}|\sin\theta")
        st.latex(r"|\vec{a}| = \sqrt{a_x^2 + a_y^2}")
        st.latex(r"\theta = \tan^{-1}\left(\frac{a_y}{a_x}\right)")
    with c2:
        st.info("**Vector Unitario y Producto Punto**")
        st.latex(r"\hat{c} = \frac{\vec{c}}{|\vec{c}|} \quad (|\hat{c}| = 1)")
        st.latex(r"\vec{a} \cdot \vec{b} = a_x b_x + a_y b_y + a_z b_z")
        st.latex(r"\vec{a} \cdot \vec{b} = |\vec{a}||\vec{b}|\cos\theta")
    with c3:
        st.info("**Producto Cruz (3D) y Área**")
        st.latex(r"|\vec{a} \times \vec{b}| = |\vec{a}||\vec{b}|\sin\theta = \text{Área}_{\parallel}")
        st.latex(r"\vec{a} \times \vec{b} = (a_y b_z - a_z b_y)\hat{i} - (a_x b_z - a_z b_x)\hat{j} + (a_x b_y - a_y b_x)\hat{k}")

with tab2:
    st.header("Calculadora Vectorial Interactivo")
    modo = st.radio("Selecciona el modo de trabajo:", ["2D Cartesiano", "2D Polar (Módulo y Ángulo)", "3D Cartesiano"], horizontal=True)
    escalar = st.number_input("Escalar k para ponderación (k · U):", value=2.0, step=0.5)

    col_u, col_v = st.columns(2)
    
    if modo == "2D Cartesiano":
        with col_u:
            st.subheader("Vector U")
            ux = st.number_input("Ux", value=3.0)
            uy = st.number_input("Uy", value=4.0)
            u = np.array([ux, uy])
        with col_v:
            st.subheader("Vector V")
            vx = st.number_input("Vx", value=1.0)
            vy = st.number_input("Vy", value=2.0)
            v = np.array([vx, vy])
            
    elif modo == "2D Polar (Módulo y Ángulo)":
        with col_u:
            st.subheader("Vector U (Polar)")
            mag_u = st.number_input("Módulo |U|", value=5.0, min_value=0.0)
            ang_u = st.number_input("Ángulo θu (°)", value=37.0)
            u = np.array([mag_u * np.cos(np.radians(ang_u)), mag_u * np.sin(np.radians(ang_u))])
        with col_v:
            st.subheader("Vector V (Polar)")
            mag_v = st.number_input("Módulo |V|", value=10.0, min_value=0.0)
            ang_v = st.number_input("Ángulo θv (°)", value=120.0)
            v = np.array([mag_v * np.cos(np.radians(ang_v)), mag_v * np.sin(np.radians(ang_v))])
            
    else:
        with col_u:
            st.subheader("Vector U (3D)")
            ux = st.number_input("Ux", value=2.0)
            uy = st.number_input("Uy", value=3.0)
            uz = st.number_input("Uz", value=5.0)
            u = np.array([ux, uy, uz])
        with col_v:
            st.subheader("Vector V (3D)")
            vx = st.number_input("Vx", value=3.0)
            vy = st.number_input("Vy", value=8.0)
            vz = st.number_input("Vz", value=5.0)
            v = np.array([vx, vy, vz])

    suma = u + v
    resta = u - v
    ponderado = escalar * u
    norma_u = np.linalg.norm(u)
    norma_v = np.linalg.norm(v)
    punto = np.dot(u, v)

    st.divider()
    res_col1, res_col2 = st.columns(2)
    
    with res_col1:
        st.subheader("Resultados Analíticos")
        st.write(f"**U en cartesianas:** `{np.round(u, 3)}`")
        st.write(f"**V en cartesianas:** `{np.round(v, 3)}`")
        st.write(f"**Adición (U + V):** `{np.round(suma, 3)}`")
        st.write(f"**Sustracción (U - V):** `{np.round(resta, 3)}`")
        st.write(f"**Ponderación ({escalar} · U):** `{np.round(ponderado, 3)}`")
        st.write(f"**Módulo |U|:** `{norma_u:.3f}` | **Módulo |V|:** `{norma_v:.3f}`")
        
        if norma_u > 0:
            st.write(f"**Vector unitario û:** `{np.round(u / norma_u, 3)}`")
        if norma_v > 0:
            st.write(f"**Vector unitario v̂:** `{np.round(v / norma_v, 3)}`")
            
        st.write(f"**Producto punto (U · V):** `{punto:.3f}`")
        
        if norma_u > 0 and norma_v > 0:
            cos_t = np.clip(punto / (norma_u * norma_v), -1.0, 1.0)
            ang_entre = np.degrees(np.arccos(cos_t))
            st.write(f"**Ángulo entre U y V:** `{ang_entre:.2f}°`")

        if len(u) == 3:
            cruz = np.cross(u, v)
            area_p = np.linalg.norm(cruz)
            st.write(f"**Producto cruz (U × V):** `{np.round(cruz, 3)}`")
            st.write(f"**Área del paralelogramo |U × V|:** `{area_p:.3f} u²`")
        else:
            ang_polar_u = np.degrees(np.arctan2(u[1], u[0])) % 360
            ang_polar_v = np.degrees(np.arctan2(v[1], v[0])) % 360
            st.write(f"**Forma polar U:** `|{norma_u:.2f}| ; {ang_polar_u:.2f}°`")
            st.write(f"**Forma polar V:** `|{norma_v:.2f}| ; {ang_polar_v:.2f}°`")

    with res_col2:
        if len(u) == 2:
            st.subheader("Representación Gráfica (Método del Paralelogramo)")
            fig, ax = plt.subplots(figsize=(5, 5))
            ax.quiver(0, 0, u[0], u[1], angles='xy', scale_units='xy', scale=1, color='blue', label='U')
            ax.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color='green', label='V')
            ax.quiver(0, 0, suma[0], suma[1], angles='xy', scale_units='xy', scale=1, color='red', label='U + V')
            ax.plot([u[0], suma[0]], [u[1], suma[1]], 'k--', alpha=0.4)
            ax.plot([v[0], suma[0]], [v[1], suma[1]], 'k--', alpha=0.4)
            
            lim = max(np.max(np.abs(u)), np.max(np.abs(v)), np.max(np.abs(suma)), 1) + 2
            ax.set_xlim(-lim, lim)
            ax.set_ylim(-lim, lim)
            ax.axhline(0, color='black', linewidth=0.8)
            ax.axvline(0, color='black', linewidth=0.8)
            ax.grid(True, linestyle='--', alpha=0.6)
            ax.legend()
            st.pyplot(fig)
        else:
            st.info("El gráfico cartesiano 2D se muestra al seleccionar modos en 2D. En 3D observa el vector perpendicular U × V en los resultados.")

with tab3:
    st.header("Guía de Aplicaciones Resuelta Paso a Paso")
    
    ejercicios = [
        ("1) Componentes vx = 12u, vy = 5u",
         "Módulo: |v| = √(12² + 5²) = √169 = 13 u.\nDirección: θ = tan⁻¹(5/12) = 22.62° respecto al eje +x."),
        ("2) mx = 3.88 y dirección θ = 40°",
         "a) Módulo: |m| = mx / cos(40°) = 3.88 / 0.766 = 5.06 u.\nb) Componente y: my = 5.06 · sin(40°) = 3.25 u → Extremo: (3.88 ; 3.25)."),
        ("3) Vector d = 13 u con ángulo 22.6°",
         "dx = 13 · cos(22.6°) = 12.0 u.\ndy = 13 · sin(22.6°) = 5.0 u → d = (12 ; 5)."),
        ("4) Avión despega a 30° con vx = 150 km/h",
         "tan(30°) = vy / 150 → vy = 150 · tan(30°) = 86.60 km/h."),
        ("5) Bote al Norte a 20 km/h y corriente 8 km/h Sur 70° Este",
         "Bote: (0 ; 20). Corriente (ángulo -20°): (8·cos(-20°) ; 8·sin(-20°)) = (7.52 ; -2.74).\nResultante R = (7.52 ; 17.26) → |R| = 18.83 km/h a 66.46° Norte del Este."),
        ("6) Desplazamientos del cartero",
         "E: (0.5, 0) | N: (0, 0.25) | NO (135°): (-0.53, 0.53) | S: (0, -0.5) | SO (225°): (-0.71, -0.71).\nSuma Rx = -0.74 km, Ry = -0.43 km → |R| = 0.85 km, θ = 210.1° (30.1° al Sur del Oeste)."),
        ("7) Nadador cruza río (corriente 3 km/h, nadador 10 m/min)",
         "Conversión: 10 m/min = 600 m/h = 0.6 km/h.\nResultante perpendicular: |v| = √(3² + 0.6²) = √9.36 = 3.06 km/h."),
        ("8) Suma de a = 20; 45°, b = 40; 90°, c = 30; 315°",
         "ax = 14.14, ay = 14.14 | bx = 0, by = 40 | cx = 21.21, cy = -21.21.\na) Rx = 35.36 u, Ry = 32.93 u.\nb) |R| = √(35.36² + 32.93²) = 48.32 u, θ = tan⁻¹(32.93/35.36) = 42.96°."),
        ("9) Producto punto y cruz entre a=(30;20°), b=(40;120°), c=(2;3), d=(2;-5)",
         "a) a·b = 30·40·cos(100°) = -208.38 | |a×b| = 30·40·sin(100°) = 1181.77 k̂.\nb) c·d = (2)(2) + (3)(-5) = -11 | c×d = (2)(-5) - (3)(2) = -16 k̂.\nc) a=(28.19; 10.26) → a·c = 87.16 | a×c = 64.05 k̂."),
        ("10) Equilibrio a + b + c = 0 (Resultado guía: c = (-10 ; 3))",
         "Para que R = 0, se cumple c = -(a + b). Sumando las componentes de a y b de la figura se obtiene (10 ; -3), por lo que su inverso es c = (-10 ; 3)."),
        ("11) m + n + p = R con n = 8√2; 135°, p = (-2;-5), R = 10; 37°",
         "n = (-8 ; 8), p = (-2 ; -5), R = (8 ; 6).\nm = R - n - p = (8 - (-8) - (-2) ; 6 - 8 - (-5)) = (18 ; 3) → m = 18î + 3ĵ."),
        ("12) Dirección de m = 18î + 3ĵ",
         "θ = tan⁻¹(3 / 18) = tan⁻¹(0.1667) = 9.46° (≈ 9.47°).")
    ]

    for titulo, desarrollo in ejercicios:
        with st.expander(titulo):
            st.text(desarrollo)

with tab4:
    st.header("Autoevaluación Rápida")
    q1 = st.radio("1. ¿Qué resultado entrega el producto punto entre dos vectores perpendiculares (90°)?",
                  ["Un vector perpendicular", "0 (cero escalar)", "El producto de sus módulos"])
    q2 = st.radio("2. Si un vector tiene módulo 1, se denomina:",
                  ["Vector nulo", "Vector inverso", "Vector unitario"])
    q3 = st.radio("3. ¿Qué representa geométricamente el módulo del producto cruz |a × b|?",
                  ["La proyección de b sobre a", "El área del paralelogramo formado por a y b", "La suma de sus longitudes"])

    if st.button("Verificar Respuestas"):
        puntaje = 0
        if q1 == "0 (cero escalar)":
            puntaje += 1
        if q2 == "Vector unitario":
            puntaje += 1
        if q3 == "El área del paralelogramo formado por a y b":
            puntaje += 1
        st.success(f"Obtuviste {puntaje} de 3 respuestas correctas.")