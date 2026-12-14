# Catálogo ampliable basado en el manual de filtros de PoE 2
CLASES_EQUIPO = [
    "Body Armours", "Helmets", "Gloves", "Boots", "Shields",
    "One Hand Swords", "Two Hand Swords", "Bows", "Crossbows",
    "Quarterstaves", "Wands", "Staves", "Sceptres", "Maces", "Flails"
]

CLASES_ESPECIALES = {
    "Monedas (Currency)": '"Stackable Currency"',
    "Gemas de Habilidad y Soporte": '"Skill Gems" "Support Gems"',
    "Runas y Soul Cores": '"Socketable"',
    "Mapas / Waystones": '"Waystones"',
    "Joyas (Jewels)": '"Jewels"',
}

NIVELES_RIGUROSIDAD = {
    "Campaña (Muestra todo)": [],
    "Endgame Inicial (Oculta equipo Normal)": ["Normal"],
    "Endgame Estricto (Oculta Normal y Mágico)": ["Normal", "Magic"],
}

SONIDOS_DISPONIBLES = {
    "Sin sonido": None,
    "Alerta estándar (ID 1)": "1 300",
    "Alerta valiosa (ID 6)": "6 300",
    "Alerta divina / jackpot (ID 10)": "10 300",
}
