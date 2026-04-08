# Bon-Bonite Automation

Proyecto de automatizacion web en Python para validar flujos principales del sitio de Bon-Bonite usando `pytest` y `Playwright`.

## Flujos automatizados

- Login exitoso
- Registro de usuario
- Actualizacion de datos del usuario
- Agregar producto al carrito
- Creacion de PQRS

## Estructura del proyecto

```text
bonbonite-automation/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── data/
├── locator/
├── pages/
└── tests/
```

## Tecnologias usadas

- Python 3.12
- Pytest
- Playwright
- Allure Pytest

## Instalacion

1. Crear y activar entorno virtual.
2. Instalar dependencias.
3. Instalar navegadores de Playwright.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install
```

## Ejecucion de pruebas

Ejecutar toda la suite:

```powershell
pytest tests -s
```

Ejecutar una prueba puntual:

```powershell
pytest .\tests\test_login.py -s
pytest .\tests\test_register.py -s
pytest .\tests\test_account.py -s
pytest .\tests\test_cart.py -s
pytest .\tests\test_pqrs.py -s
```

## Resultado actual

Suite validada localmente:

```text
5 passed in 118.24s
```

## Notas

- El proyecto sigue el patron Page Object Model.
- Los selectores se encuentran organizados en la carpeta `locator/`.
- La logica de interaccion con cada modulo se encuentra en `pages/`.
- Los casos automatizados estan en `tests/`.
- Los datos de prueba se encuentran en `data/test_data.py`.
