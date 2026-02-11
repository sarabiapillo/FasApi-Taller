FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar archivos de requisitos
COPY requirements.txt .

# Instalar dependencias de Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY . .

# Establecer PYTHONPATH
ENV PYTHONPATH=/app

# Exponer puertos
EXPOSE 8000 8005 8006

# Comando por defecto (se sobrescribe en docker-compose)
CMD ["uvicorn", "infrastructure.api.main_menu:app", "--host", "0.0.0.0", "--port", "8000"]
