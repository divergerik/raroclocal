# Asistente RAROC — Banca March

Este proyecto implementa un Agente de Inteligencia Artificial especializado en la metodología **RAROC** (*Risk-Adjusted Return on Capital*) para Banca March. El agente está diseñado para interactuar con los usuarios y resolver dudas metodológicas, diagnosticar resultados inusuales (como RAROCs del 999%, negativos, etc.) y facilitar la interpretación de resultados basándose en la documentación interna de la entidad.

---

## 🛠️ Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:
* **Python**: Versión `3.11` o superior.
* **Docker Desktop**: Si deseas ejecutar la aplicación en un contenedor aislado.
* **API Key de Gemini o Anthropic**: Credenciales de proveedor de LLM válidas.

---

## ⚙️ Configuración (Setup)

### 1. Clonar e Instalar Dependencias
Para ejecutar el agente de manera local en tu entorno de desarrollo de Python, instala el paquete en modo editable y sus dependencias de la siguiente manera:

```bash
# Crear y activar un entorno virtual (opcional pero recomendado)
python3 -m venv .venv
source .venv/bin/activate

# Instalar dependencias normales y herramientas de desarrollo
pip install -e ".[dev]"
```

### 2. Configurar Variables de Entorno
Copia el archivo de plantilla `.env.example` para crear tu `.env` de configuración:

```bash
cp .env.example .env
```

Abre el archivo [.env](file:///Users/erikmuniain/Projects/BM-RAROC/.env) y configura las siguientes variables clave:

```env
# Proveedor del LLM: 'gemini' (por defecto) o 'anthropic'
RAROC_PROVIDER=gemini

# Clave de API según el proveedor seleccionado:
GOOGLE_API_KEY=tu_google_api_key_aquí
# ANTHROPIC_API_KEY=tu_anthropic_api_key_aquí

# Sobrescribir el modelo si es necesario (Recomendado para Gemini en local: gemini-2.5-flash)
RAROC_MODEL=gemini-2.5-flash

# Directorio local con la base de conocimiento del Agente
RAROC_DOCS_DIR=docs

# Secreto compartido de autenticación para la API local
API_KEY=local-test-key-123
```

> [!IMPORTANT]
> El valor predeterminado del modelo de Gemini configurado internamente en el código es `gemini-3.1-flash`. Dado que este modelo puede no estar disponible o expuesto de forma generalizada en algunas regiones/versiones de la API, **se recomienda establecer explícitamente `RAROC_MODEL=gemini-2.5-flash`** en tu archivo `.env`.

---

## 💻 Uso en Modo Consola (CLI)

El proyecto incluye una CLI interactiva con la que puedes chatear directamente en la terminal.

### Modo Interactivo (Chat)
Inicia una conversación fluida con el agente:
```bash
python main.py
# o si instalaste el paquete con pip:
raroc-agent
```
* Escribe `reset` en la terminal para limpiar la memoria de la conversación actual.
* Escribe `exit` o pulsa `Ctrl+C` para salir del modo interactivo.

### Consulta Única (Scripted Mode)
Puedes hacer una pregunta directamente desde los argumentos de la línea de comandos:
```bash
python main.py "¿Qué es la pérdida esperada y cómo influye en el cálculo del RAROC?"
```

---

## 🐳 Ejecución con Docker (Modo API)

El agente puede ejecutarse como un servicio API web REST utilizando FastAPI dentro de un contenedor Docker.

### 1. Construir la Imagen de Docker
Desde la raíz del proyecto, ejecuta:
```bash
docker build -t raroc-agent .
```

### 2. Levantar el Contenedor
Arranca el servicio inyectando la configuración definida en tu archivo `.env`:
```bash
docker run -d \
  --name raroc-agent-container \
  -p 8080:8080 \
  --env-file .env \
  raroc-agent
```

### 3. Verificar el Estado del Contenedor
* **Ver logs de ejecución:**
  ```bash
  docker logs -f raroc-agent-container
  ```
* **Comprobar si está saludable (Health Check):**
  ```bash
  curl -i http://localhost:8080/health
  ```
  *(Debería devolver un código `200 OK` con el cuerpo `{"status": "ok"}`)*

### 4. Realizar un Prompt de Prueba (Llamada API)
Para comunicarte con el agente a través del endpoint `/ask`, debes enviar una petición POST incluyendo la cabecera `X-API-Key` configurada en tu `.env`:

```bash
curl -i -X POST http://localhost:8080/ask \
  -H "Content-Type: application/json" \
  -H "X-API-Key: local-test-key-123" \
  -d '{"question": "¿Cuál es el coste estándar fijado por Control de Gestión?"}'
```

---

## 🧪 Ejecución de Pruebas Automáticas

El proyecto utiliza `pytest` para las pruebas unitarias y de integración. Asegúrate de tener instaladas las dependencias de desarrollo (`[dev]`) y ejecuta:

```bash
pytest
```

Esto ejecutará los tests ubicados en la carpeta `tests/` para validar el comportamiento del CLI, del cargador de documentos, del proveedor de IA y del servicio FastAPI.
