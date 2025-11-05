# Usar Python 3.12 (última versión estable) con imagen slim para reducir tamaño
FROM python:3.12-slim

# Metadata del contenedor
LABEL maintainer="EVO ETL Database"
LABEL description="ETL Pipeline para Tekken EVO Results 2005-2024"
LABEL version="1.0"

# Establecer el directorio de trabajo
WORKDIR /app

# Variables de entorno para Python
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Copiar archivos de dependencias primero (para aprovechar el caché de Docker)
COPY requirements.txt .

# Instalar dependencias del sistema necesarias para pandas y pyarrow
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Actualizar pip e instalar dependencias de Python
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Copiar todo el código de la aplicación
COPY . .

# Crear directorio de salida si no existe
RUN mkdir -p sources/plots visualizations/plots

# Exponer puerto (si planeas agregar una API web en el futuro)
# EXPOSE 8000

# Comando por defecto para ejecutar el pipeline ETL
CMD ["python", "main.py"]

# Comando alternativo para análisis rápido:
# docker run <imagen> python main.py --quick
