# 1. Usar una imagen base oficial de Python ligera
FROM python:3.11-slim

# 2. Configurar variables de entorno recomendadas
# PYTHONUNBUFFERED=1: asegura que los logs se muestren en tiempo real sin almacenamiento en búfer.
# PYTHONDONTWRITEBYTECODE=1: evita que Python escriba archivos .pyc en el contenedor.
# PORT=8080: puerto por defecto si no lo inyecta Cloud Run.
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=8080 \
    RAROC_DOCS_DIR=/app/docs

# 3. Establecer el directorio de trabajo
WORKDIR /app

# 4. Copiar los archivos de definición de dependencias y el código
COPY pyproject.toml ./
COPY src/ ./src
COPY docs/ ./docs

# 5. Instalar las dependencias y el paquete en modo normal utilizando pyproject.toml
RUN pip install --no-cache-dir .

# 6. Exponer el puerto
EXPOSE 8080

# 7. Ejecutar la aplicación usando uvicorn.
# Cloud Run inyectará dinámicamente la variable de entorno PORT.
CMD ["sh", "-c", "uvicorn raroc_agent.api:app --host 0.0.0.0 --port ${PORT}"]
