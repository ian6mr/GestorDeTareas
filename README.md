# Gestor de Tareas Simple

Aplicación de escritorio con interfaz gráfica para gestionar tareas personales.

## Características

✅ **CRUD Completo**
- Crear nuevas tareas con título y descripción
- Editar tareas existentes
- Eliminar tareas con confirmación
- Marcar tareas como completadas o pendientes

🔍 **Filtrado Inteligente**
- Ver todas las tareas
- Filtrar solo pendientes
- Filtrar solo completadas

💾 **Persistencia Automática**
- Guardado automático en archivo JSON
- Tus tareas se mantienen entre sesiones

🎨 **Interfaz Moderna**
- Diseño limpio e intuitivo
- Indicadores visuales de estado
- Fácil de usar

## Requisitos

- Python 3.6 o superior
- Tkinter (incluido con Python)

## Instalación

1. No requiere instalación de dependencias adicionales
2. Simplemente ejecuta el archivo `main.py`

## Uso

### Ejecutar la aplicación

```bash
python main.py
```

### Operaciones Disponibles

#### Agregar Tarea
1. Haz clic en el botón **"➕ Agregar Tarea"**
2. Ingresa el título (obligatorio)
3. Ingresa la descripción (opcional)
4. Haz clic en **"Guardar"**

#### Editar Tarea
1. Selecciona una tarea de la lista
2. Haz clic en **"✏️ Editar"** o doble clic sobre la tarea
3. Modifica el título o descripción
4. Haz clic en **"Guardar"**

#### Cambiar Estado
1. Selecciona una tarea
2. Haz clic en **"✓ Cambiar Estado"**
3. La tarea alternará entre pendiente y completada

#### Eliminar Tarea
1. Selecciona una tarea
2. Haz clic en **"🗑️ Eliminar"**
3. Confirma la eliminación

#### Filtrar Tareas
- **Todas**: Muestra todas las tareas
- **Pendientes**: Solo tareas sin completar
- **Completadas**: Solo tareas completadas

## Estructura del Proyecto

```
gestor-tareas/
├── main.py          # Punto de entrada de la aplicación
├── models.py        # Clase Task con lógica de negocio
├── storage.py       # Manejo de persistencia JSON
├── gui.py           # Interfaz gráfica Tkinter
├── tasks.json       # Archivo de datos (generado automáticamente)
└── README.md        # Este archivo
```

## Almacenamiento de Datos

Las tareas se guardan en `tasks.json` en el mismo directorio de la aplicación. Este archivo se crea automáticamente la primera vez que ejecutas la aplicación.

**Formato del archivo JSON:**
```json
[
  {
    "id": "unique-id-here",
    "title": "Título de la tarea",
    "description": "Descripción detallada",
    "status": "pending",
    "created_at": "2026-01-15 19:09:30"
  }
]
```

## Pruebas Unitarias

El proyecto incluye pruebas unitarias completas usando Pytest.

### Ejecutar las pruebas

```bash
# Instalar dependencias de testing
pip install -r requirements-test.txt

# Ejecutar todas las pruebas
pytest

# Ejecutar con cobertura
pytest --cov
```

### Resultados de Cobertura

- **models.py**: 100% ✅
- **storage.py**: 93% ✅
- **Total**: 31 pruebas pasando

Ver [TESTING.md](TESTING.md) para más detalles sobre cómo ejecutar y escribir pruebas.

## Atajos de Teclado

- **Doble clic** en una tarea: Editar
- **Enter** en diálogo: Guardar
- **Escape** en diálogo: Cancelar

## Características Técnicas

- **Lenguaje**: Python 3
- **GUI Framework**: Tkinter
- **Persistencia**: JSON
- **Arquitectura**: MVC (Model-View-Controller)
- **IDs únicos**: UUID para cada tarea

## Autor

Proyecto creado como actividad base para Entornos de Desarrollo.
