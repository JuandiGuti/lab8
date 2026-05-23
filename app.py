# app.py - Aplicación principal
# Laboratorio 8 - Ingeniería de Software II
# Universidad Rafael Landívar

from datetime import datetime
from config import VERSION, FEATURE_FLAGS, LANGUAGES


def get_logger():
    """Retorna el logger solo si la feature está activa."""
    if FEATURE_FLAGS["logging"]:
        from logger import logger
        return logger
    return None


def select_language():
    """Permite al usuario elegir idioma (v2.0+)."""
    lang_data = LANGUAGES["es"]
    prompt = lang_data["ask_lang"]
    choice = input(prompt).strip().lower()
    if choice in LANGUAGES:
        return choice, LANGUAGES[choice]
    else:
        print(lang_data["unknown"])
        return "es", lang_data


def run():
    log = get_logger()

    print("=" * 45)
    print(f"  GreetApp  |  versión {VERSION}")
    print("=" * 45)

    # Mostrar timestamp (v2.0+)
    if FEATURE_FLAGS["timestamp"]:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"  Fecha y hora: {now}")
        print("-" * 45)
        if log:
            log.info(f"Aplicación iniciada. Versión {VERSION}")

    # Selección de idioma (v2.0+)
    if FEATURE_FLAGS["multilanguage"]:
        lang_code, strings = select_language()
        if log:
            log.info(f"Idioma seleccionado: {lang_code}")
    else:
        # v1.0: solo español, sin selección
        lang_code = "es"
        strings = LANGUAGES["es"]

    # Pedir nombre al usuario
    if FEATURE_FLAGS["user_input"]:
        name = input(strings["ask_name"]).strip()
        if not name:
            name = "Invitado"
    else:
        name = "Mundo"

    # Saludo principal
    if FEATURE_FLAGS["greeting"]:
        msg = strings["greeting"].format(name)
        print(msg)
        if log:
            log.info(f"Saludo enviado a: {name}")

    # Despedida (v2.0+)
    if FEATURE_FLAGS["farewell"]:
        farewell = strings["farewell"].format(name)
        print(farewell)
        if log:
            log.info("Sesión finalizada correctamente.")

    print("=" * 45)


if __name__ == "__main__":
    run()
