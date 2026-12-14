import streamlit as st
import reglas_manual as manual

st.set_page_config(page_title="Filtro PoE 2 - Clan", layout="wide")

def hex_a_rgb(hex_color: str) -> str:
    h = hex_color.lstrip("#")
    return f"{int(h[0:2], 16)} {int(h[2:4], 16)} {int(h[4:6], 16)}"

st.title("Generador de Filtros PoE 2 — Clan")
st.caption("Compatible con Windows 10/11, Arch Linux (Proton) y PS4/PS5.")

col_config, col_preview = st.columns([1.2, 1])

with col_config:
    st.subheader("1. Configuración General")
    nombre_filtro = st.text_input("Nombre del archivo", value="clan_poe2")
    rigurosidad = st.selectbox("Rigurosidad", list(manual.NIVELES_RIGUROSIDAD.keys()), index=1)

    st.subheader("2. Reglas del Manual (Ampliable)")
    categorias_activas = st.multiselect(
        "Categorías a resaltar",
        options=list(manual.CLASES_ESPECIALES.keys()),
        default=["Monedas (Currency)", "Gemas de Habilidad y Soporte", "Runas y Soul Cores"]
    )

    c1, c2 = st.columns(2)
    with c1:
        color_curr = st.color_picker("Color Currency / Especiales", "#FFC800")
        sonido_curr = st.selectbox("Sonido Currency", list(manual.SONIDOS_DISPONIBLES.keys()), index=1)
    with c2:
        color_uniq = st.color_picker("Color Objetos Únicos", "#AF6025")
        sonido_uniq = st.selectbox("Sonido Únicos", list(manual.SONIDOS_DISPONIBLES.keys()), index=2)

    st.subheader("3. Filtros Avanzados (Etiquetas)")
    usar_area_level = st.checkbox("Aplicar ocultamiento solo desde cierto AreaLevel (Endgame)")
    area_minima = st.slider("AreaLevel mínimo", 1, 82, 65, disabled=not usar_area_level)

    usar_calidad = st.checkbox("Resaltar objetos con Calidad (Quality)")
    calidad_minima = st.slider("Quality mínima (%)", 1, 20, 10, disabled=not usar_calidad)

    clases_ocultar = st.multiselect(
        "Clases de equipo afectadas por rigurosidad",
        options=manual.CLASES_EQUIPO,
        default=["Body Armours", "Helmets", "Gloves", "Boots", "Shields"]
    )

# --- Generación del código .filter ---
lineas = ["# Filtro generado con Python + Streamlit para el Clan (PoE 2)\n"]

rgb_c = hex_a_rgb(color_curr)
rgb_u = hex_a_rgb(color_uniq)

for cat in categorias_activas:
    clase_poe = manual.CLASES_ESPECIALES[cat]
    lineas.append(f"# {cat}")
    lineas.append("Show")
    lineas.append(f"    Class {clase_poe}")
    lineas.append("    SetFontSize 40")
    lineas.append(f"    SetTextColor {rgb_c}")
    lineas.append(f"    SetBorderColor {rgb_c}")
    if manual.SONIDOS_DISPONIBLES[sonido_curr]:
        lineas.append(f"    PlayAlertSound {manual.SONIDOS_DISPONIBLES[sonido_curr]}")
        lineas.append("    MinimapIcon 0 Yellow Star")
    lineas.append("")

# Únicos
lineas.extend([
    "# Objetos Únicos",
    "Show",
    "    Rarity Unique",
    "    SetFontSize 42",
    f"    SetTextColor {rgb_u}",
    f"    SetBorderColor {rgb_u}"
])
if manual.SONIDOS_DISPONIBLES[sonido_uniq]:
    lineas.append(f"    PlayAlertSound {manual.SONIDOS_DISPONIBLES[sonido_uniq]}")
    lineas.append("    MinimapIcon 0 Brown Star")
lineas.append("")

# Calidad
if usar_calidad:
    lineas.extend([
        "# Objetos con Calidad",
        "Show",
        f"    Quality >= {calidad_minima}",
        "    SetFontSize 38",
        "    SetBorderColor 100 220 255",
        ""
    ])

# Ocultamiento según rigurosidad
rarezas_ocultar = manual.NIVELES_RIGUROSIDAD[rigurosidad]
if rarezas_ocultar and clases_ocultar:
    clases_str = " ".join(f'"{c}"' for c in clases_ocultar)
    for rareza in rarezas_ocultar:
        lineas.append(f"# Ocultar {rareza}")
        lineas.append("Hide")
        lineas.append(f"    Rarity {rareza}")
        if usar_area_level:
            lineas.append(f"    AreaLevel >= {area_minima}")
        lineas.append(f"    Class {clases_str}")
        lineas.append("")

codigo_final = "\n".join(lineas)

with col_preview:
    st.subheader("Vista previa y descarga")
    st.code(codigo_final, language="text")

    st.download_button(
        label=f"Descargar {nombre_filtro}.filter",
        data=codigo_final,
        file_name=f"{nombre_filtro}.filter",
        mime="text/plain",
        use_container_width=True
    )

    with st.expander("Instrucciones para el Clan (PC / Linux / PS4)"):
        st.markdown("""
        * **Windows 10/11:** Copia el archivo en `Documentos\\My Games\\Path of Exile 2`.
        * **Arch Linux (Steam):** Copia el archivo en `~/.local/share/Steam/steamapps/compatdata/2694490/pfx/drive_c/users/steamuser/Documents/My Games/Path of Exile 2`.
        * **PS4 / PS5:** Usa el botón de copiar en la esquina superior derecha del cuadro de código, entra a `pathofexile2.com` con tu cuenta de PSN, ve a **Perfil > Item Filters > Create**, pega el código y guárdalo.
        """)
