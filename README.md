# GreetApp - Laboratorio 8
**Ingeniería de Software II | Universidad Rafael Landívar**

Aplicación de saludo con gestión de versiones usando Git y Feature Flags.

## Versiones
| Versión | Rama            | Características                                       |
|---------|-----------------|-------------------------------------------------------|
| v1.0    | release/v1.0    | Saludo básico, entrada de nombre                      |
| v2.0    | release/v2.0    | + Multiidioma (es/en/fr), Logs, Timestamp, Despedida  |

## Ejecutar
```bash
# v1.0
git checkout release/v1.0
python app.py

# v2.0
git checkout release/v2.0
python app.py
```

## Estrategia de ramas
- `main` — código estable de producción
- `release/v1.0` — versión estable con funcionalidad básica
- `release/v2.0` — versión con mejoras y nuevas features
- `hotfix/*` — correcciones urgentes sobre una release
- `feature/*` — desarrollo de nuevas funcionalidades
