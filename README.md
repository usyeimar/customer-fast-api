# Customer API

Esta es una API robusta construida con **FastAPI** para la gestión integral de clientes, transacciones, facturas y planes. Diseñada para ser rápida, escalable y fácil de documentar.

## 🚀 Tecnologías

El proyecto utiliza las siguientes tecnologías clave:

*   **[FastAPI](https://fastapi.tiangolo.com/)**: Framework web moderno y de alto rendimiento para construir APIs con Python.
*   **[SQLModel](https://sqlmodel.tiangolo.com/)**: Biblioteca para interactuar con bases de datos SQL desde Python, combinando SQLAlchemy y Pydantic.
*   **[Uvicorn](https://www.uvicorn.org/)**: Servidor ASGI ultrarrápido.
*   **Python 3.13+**: Aprovechando las últimas características del lenguaje.

## ✨ Características

La aplicación está organizada en módulos funcionales:

*   **Clientes (Customers)**: Gestión de información de clientes.
*   **Transacciones (Transactions)**: Registro y consulta de movimientos financieros.
*   **Facturas (Invoices)**: Generación y manejo de facturación.
*   **Planes (Plans)**: Administración de planes de suscripción o servicio.
*   **Temporizadores (Timers)**: Funcionalidades dependientes del tiempo (si aplica).

## 🛠️ Instalación

Sigue estos pasos para configurar el proyecto en tu entorno local:

1.  **Clonar el repositorio**:
    ```bash
    git clone <url-del-repositorio>
    cd customer-api
    ```

2.  **Configurar el entorno virtual**:
    Se recomienda usar un entorno virtual para aislar las dependencias.
    ```bash
    python -m venv .venv
    # En Windows:
    .venv\Scripts\activate
    # En macOS/Linux:
    source .venv/bin/activate
    ```

3.  **Instalar dependencias**:
    Este proyecto utiliza `uv` como gestor de paquetes moderno, pero puedes instalar desde `pyproject.toml` o `requirements.txt` si lo generas.
    
    Si tienes `uv` instalado:
    ```bash
    uv sync
    ```
    
    O usando pip estándar:
    ```bash
    pip install .
    ```

## ▶️ Ejecución

Para iniciar el servidor de desarrollo con recarga automática:

```bash
uvicorn app.main:app --reload
```

El servidor se iniciará generalmente en `http://127.0.0.1:8000`.

## 📚 Documentación Interactiva

FastAPI genera documentación automática e interactiva. Una vez que el servidor esté corriendo, puedes acceder a:

*   **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) - Para probar los endpoints directamente desde el navegador.
*   **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) - Documentación alternativa más limpia.
