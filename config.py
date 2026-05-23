# config.py - Feature Flags para control de versiones
# Laboratorio 8 - Ingeniería de Software II

VERSION = "2.0"

# ── Feature Flags ──────────────────────────────────────────
FEATURE_FLAGS = {
    # v1.0 - Funcionalidad básica
    "greeting":       True,
    "user_input":     True,

    # v2.0 - Funcionalidades nuevas (desactivadas en v1.0)
    "multilanguage":  VERSION >= "2.0",
    "logging":        VERSION >= "2.0",
    "timestamp":      VERSION >= "2.0",
    "farewell":       VERSION >= "2.0",
}

# Idiomas disponibles (solo activo en v2.0)
LANGUAGES = {
    "es": {
        "ask_name": "Ingresa tu nombre: ",
        "greeting": "¡Hola, {}! Bienvenido.",
        "farewell": "¡Hasta pronto, {}!",
        "ask_lang": "Elige idioma (es/en/fr): ",
        "unknown":  "Idioma no reconocido, usando español.",
    },
    "en": {
        "ask_name": "Enter your name: ",
        "greeting": "Hello, {}! Welcome.",
        "farewell": "Goodbye, {}!",
        "ask_lang": "Choose language (es/en/fr): ",
        "unknown":  "Language not recognized, using English.",
    },
    "fr": {
        "ask_name": "Entrez votre nom : ",
        "greeting": "Bonjour, {} ! Bienvenue.",
        "farewell": "Au revoir, {} !",
        "ask_lang": "Choisissez la langue (es/en/fr) : ",
        "unknown":  "Langue non reconnue, utilisation du français.",
    },
}
