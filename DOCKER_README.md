# 🐳 Docker - Guía de Uso para EVO ETL Pipeline

Esta guía explica cómo construir y ejecutar el pipeline ETL de Tekken EVO usando Docker.

## 📋 Requisitos Previos

- Docker Desktop instalado y en ejecución
- Archivo `Tekken EVO Results 2005-2024.csv` en el directorio `sources/`

---

## 🏗️ Construcción de la Imagen

### Comando básico:
```powershell
docker build -t evo-etl-pipeline:latest .
```

### Construcción con detalles (verbose):
```powershell
docker build -t evo-etl-pipeline:latest --progress=plain .
```

### Construcción sin caché (rebuild completo):
```powershell
docker build -t evo-etl-pipeline:latest --no-cache .
```

### Verificar imagen creada:
```powershell
docker images | Select-String "evo-etl"
```

---

## 🚀 Ejecución del Contenedor

### 1. Ejecutar ETL completo (recomendado):
```powershell
docker run --rm -v ${PWD}/sources:/app/sources evo-etl-pipeline:latest
```

**Explicación de parámetros:**
- `--rm`: Elimina el contenedor automáticamente después de ejecutarse
- `-v ${PWD}/sources:/app/sources`: Monta el directorio `sources/` para persistir archivos generados
- `evo-etl-pipeline:latest`: Nombre de la imagen a ejecutar

### 2. Ejecutar análisis rápido:
```powershell
docker run --rm evo-etl-pipeline:latest python main.py --quick
```

### 3. Ejecución con nombre de contenedor:
```powershell
docker run --name tekken-etl --rm -v ${PWD}/sources:/app/sources evo-etl-pipeline:latest
```

### 4. Ejecución en modo interactivo (explorar contenedor):
```powershell
docker run -it --rm -v ${PWD}/sources:/app/sources evo-etl-pipeline:latest /bin/bash
```

Dentro del contenedor puedes ejecutar:
```bash
# Ver estructura
ls -la

# Ejecutar pipeline
python main.py

# Ejecutar análisis rápido
python main.py --quick

# Salir
exit
```

### 5. Guardar outputs en múltiples directorios:
```powershell
docker run --rm `
  -v ${PWD}/sources:/app/sources `
  -v ${PWD}/visualizations/plots:/app/visualizations/plots `
  evo-etl-pipeline:latest
```

---

## 🐛 Debug y Troubleshooting

### Ver logs del último contenedor ejecutado:
```powershell
docker logs $(docker ps -lq)
```

### Verificar que Docker está corriendo:
```powershell
docker --version
docker info
```

### Listar contenedores activos:
```powershell
docker ps
```

### Listar todos los contenedores (incluso detenidos):
```powershell
docker ps -a
```

### Inspeccionar la imagen:
```powershell
docker inspect evo-etl-pipeline:latest
```

### Ver capas de la imagen:
```powershell
docker history evo-etl-pipeline:latest
```

### Entrar a un contenedor en ejecución:
```powershell
# Primero obtén el ID del contenedor
docker ps

# Luego accede con exec
docker exec -it <container_id> /bin/bash
```

### Verificar uso de espacio en Docker:
```powershell
docker system df
```

### Limpiar recursos Docker:
```powershell
# Eliminar contenedores detenidos
docker container prune

# Eliminar imágenes sin usar
docker image prune

# Limpieza completa (cuidado!)
docker system prune -a
```

---

## 🔧 Solución de Problemas Comunes

### ❌ Error: "Cannot connect to Docker daemon"
**Solución:** Asegúrate de que Docker Desktop está en ejecución.

```powershell
# Verificar estado
Get-Process "Docker Desktop"
```

### ❌ Error: "Archivo fuente no encontrado"
**Solución:** Verifica que el archivo CSV existe en `sources/`:

```powershell
# Verificar archivo
Test-Path .\sources\"Tekken EVO Results 2005-2024.csv"
```

### ❌ Error: "Permission denied" al montar volúmenes
**Solución:** Asegúrate de que Docker tiene permisos para acceder a la carpeta:
1. Docker Desktop → Settings → Resources → File Sharing
2. Agrega la ruta del proyecto

### ❌ Error de memoria insuficiente
**Solución:** Aumenta la memoria asignada a Docker:
1. Docker Desktop → Settings → Resources
2. Aumenta Memory a 4GB o más

### ❌ Build muy lento
**Soluciones:**
- Usa una imagen base más ligera (ya usamos `python:3.12-slim`)
- Aprovecha el caché de Docker (evita `--no-cache` a menos que sea necesario)
- Verifica tu conexión a internet para descargas de dependencias

---

## 📊 Verificación de Salida

Después de ejecutar el contenedor, verifica que se generaron los archivos:

```powershell
# Listar archivos generados
Get-ChildItem .\sources\ -Filter "*.cleaned.*"

# Ver contenido de archivos
Get-Content .\sources\tekken-evo-results.cleaned_report.txt
```

Archivos esperados:
- `tekken-evo-results.cleaned.csv` - Datos limpios en CSV
- `tekken-evo-results.cleaned_stats.json` - Estadísticas en JSON
- `tekken-evo-results.cleaned_report.txt` - Reporte legible

---

## 🎯 Comandos Útiles Rápidos

```powershell
# Build
docker build -t evo-etl-pipeline:latest .

# Run (completo)
docker run --rm -v ${PWD}/sources:/app/sources evo-etl-pipeline:latest

# Run (quick)
docker run --rm evo-etl-pipeline:latest python main.py --quick

# Interactive
docker run -it --rm -v ${PWD}/sources:/app/sources evo-etl-pipeline:latest /bin/bash

# Cleanup
docker system prune -f
```

---

## 📝 Notas Adicionales

- La imagen usa **Python 3.12** (última versión estable)
- El contenedor se elimina automáticamente después de ejecutarse (`--rm`)
- Los datos procesados se guardan en `sources/` gracias al montaje de volumen
- El pipeline completo toma aproximadamente 5-10 segundos en ejecutarse

---

## 🆘 Soporte

Si encuentras problemas:
1. Revisa la sección de Debug arriba
2. Verifica los logs del contenedor
3. Ejecuta en modo interactivo para debugging manual
4. Asegúrate de tener la última versión de Docker Desktop

---

**Última actualización:** Octubre 2025  
**Python Version:** 3.12  
**Docker Base Image:** python:3.12-slim
