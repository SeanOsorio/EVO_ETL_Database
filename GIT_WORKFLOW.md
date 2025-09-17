# Git Workflow - EVO ETL Database

Este documento explica el flujo de trabajo de Git utilizado en el proyecto EVO ETL Database.

## 🌳 Estructura de Ramas

### Ramas Principales

#### `main` 
- **Propósito**: Rama de producción estable
- **Contiene**: Código listo para producción
- **Protección**: Solo se actualiza mediante merge desde `release/*`
- **Deploy**: Automático a producción

#### `development`
- **Propósito**: Rama de desarrollo principal
- **Contiene**: Últimas características desarrolladas
- **Origen**: Base para crear ramas `feature/*`
- **Destino**: Recibe merges de ramas `feature/*`

### Ramas de Características (Features)

#### `feature/data-visualization`
- **Propósito**: Desarrollo de visualizaciones de datos
- **Incluirá**: 
  - Gráficos de evolución de personajes
  - Mapas de distribución geográfica
  - Timeline de torneos
  - Dashboards interactivos

#### `feature/statistical-analysis`
- **Propósito**: Análisis estadísticos avanzados
- **Incluirá**:
  - Análisis de meta de personajes
  - Estadísticas por país/región
  - Análisis de rendimiento de jugadores
  - Predicciones y tendencias

### Ramas de Release

#### `release/v1.0.0`
- **Propósito**: Preparación de la versión 1.0.0
- **Incluye**: ETL pipeline completo y funcional
- **Estado**: Listo para producción
- **Próximos pasos**: Merge a `main` y tag de versión

## 🔄 Flujo de Trabajo (GitFlow)

### 1. Desarrollo de Nuevas Características

```bash
# Crear nueva feature desde development
git checkout development
git pull origin development
git checkout -b feature/nueva-caracteristica

# Desarrollar y hacer commits
git add .
git commit -m "feat: nueva característica"

# Subir feature branch
git push -u origin feature/nueva-caracteristica
```

### 2. Finalizar Feature

```bash
# Crear Pull Request en GitHub: feature/nueva-caracteristica -> development
# Después del merge, limpiar rama local
git checkout development
git pull origin development
git branch -d feature/nueva-caracteristica
```

### 3. Preparar Release

```bash
# Crear rama de release desde development
git checkout development
git pull origin development
git checkout -b release/v1.1.0

# Hacer ajustes finales y testing
git add .
git commit -m "chore: prepare release v1.1.0"
git push -u origin release/v1.1.0
```

### 4. Finalizar Release

```bash
# Crear PR: release/v1.1.0 -> main
# Crear PR: release/v1.1.0 -> development
# Después del merge a main, crear tag
git checkout main
git pull origin main
git tag -a v1.1.0 -m "Release version 1.1.0"
git push origin v1.1.0
```

### 5. Hotfixes (Urgentes)

```bash
# Crear hotfix desde main
git checkout main
git pull origin main
git checkout -b hotfix/v1.0.1

# Hacer el fix
git add .
git commit -m "fix: critical bug"
git push -u origin hotfix/v1.0.1

# Crear PR hacia main Y development
```

## 📋 Convenciones de Commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` Nueva característica
- `fix:` Corrección de bug
- `docs:` Cambios en documentación
- `style:` Cambios de formato (no afectan código)
- `refactor:` Refactorización de código
- `test:` Agregar o modificar tests
- `chore:` Tareas de mantenimiento

### Ejemplos:
```bash
git commit -m "feat: add character usage analysis"
git commit -m "fix: resolve data parsing error for special characters"
git commit -m "docs: update README with installation instructions"
git commit -m "refactor: optimize transformation pipeline performance"
```

## 🚀 Estados de las Ramas

| Rama | Estado | Descripción |
|------|--------|-------------|
| `main` | 🟢 Estable | ETL Pipeline v1.0.0 funcionando |
| `development` | 🟡 Activo | Preparando nuevas características |
| `feature/data-visualization` | 🔵 En desarrollo | Visualizaciones de datos |
| `feature/statistical-analysis` | 🔵 En desarrollo | Análisis estadísticos |
| `release/v1.0.0` | 🟠 Release | Lista para merge a main |

## 🛡️ Reglas de Protección

### Rama `main`:
- ✅ Require pull request reviews
- ✅ Require status checks to pass
- ✅ Require branches to be up to date
- ✅ Restrict pushes that create files larger than 100MB
- ❌ No direct pushes allowed

### Rama `development`:
- ✅ Require pull request reviews
- ✅ Require status checks to pass
- ✅ Allow force pushes (for rebasing)

## 📞 Soporte

Para preguntas sobre el flujo de trabajo Git:
- Crear issue en GitHub
- Revisar documentación de GitFlow
- Consultar con el equipo de desarrollo

---

**Última actualización**: Septiembre 2025  
**Versión del workflow**: 1.0.0