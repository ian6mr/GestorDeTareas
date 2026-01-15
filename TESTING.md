# Guía de Testing

Esta guía explica cómo ejecutar y mantener las pruebas unitarias del proyecto.

## Requisitos

Las pruebas requieren:
- Python 3.6+
- pytest
- pytest-cov

## Instalación de Dependencias

```bash
pip install pytest pytest-cov
```

## Ejecutar las Pruebas

### Ejecutar todas las pruebas

```bash
pytest
```

### Ejecutar con reporte detallado

```bash
pytest -v
```

### Ejecutar con cobertura

```bash
pytest --cov=. --cov-report=html
```

Esto genera un reporte HTML en `htmlcov/index.html` que puedes abrir en tu navegador.

### Ejecutar pruebas específicas

```bash
# Solo pruebas del modelo
pytest tests/test_models.py

# Solo pruebas de storage
pytest tests/test_storage.py

# Una prueba específica
pytest tests/test_models.py::TestTask::test_task_creation_with_defaults
```

## Estructura de Pruebas

```
tests/
├── __init__.py           # Marca el directorio como paquete
├── conftest.py           # Fixtures compartidas
├── test_models.py        # Pruebas del modelo Task
└── test_storage.py       # Pruebas de TaskStorage
```

## Fixtures Disponibles

Las fixtures están definidas en `conftest.py`:

- `sample_task`: Una tarea de ejemplo para pruebas
- `sample_task_data`: Datos de tarea como diccionario
- `temp_json_file`: Archivo JSON temporal para pruebas
- `task_storage`: Instancia de TaskStorage con archivo temporal
- `sample_tasks_list`: Lista de 3 tareas de ejemplo

## Cobertura de Código

### Resultados Actuales

- **models.py**: 100% de cobertura ✅
- **storage.py**: 93% de cobertura ✅

### Ver reporte de cobertura

Después de ejecutar `pytest --cov`, abre:
```
htmlcov/index.html
```

## Escribir Nuevas Pruebas

### Ejemplo de prueba simple

```python
def test_mi_funcionalidad(sample_task):
    """Descripción de lo que se prueba."""
    # Arrange (preparar)
    # ... configuración
    
    # Act (actuar)
    resultado = sample_task.alguna_operacion()
    
    # Assert (verificar)
    assert resultado == valor_esperado
```

### Convenciones

1. **Nombres de archivos**: Deben comenzar con `test_`
2. **Nombres de clases**: Deben comenzar con `Test`
3. **Nombres de métodos**: Deben comenzar con `test_`
4. **Docstrings**: Explica qué se está probando
5. **Arrange-Act-Assert**: Organiza tus pruebas en estas fases

## Integración Continua

Las pruebas se pueden ejecutar automáticamente en CI/CD:

```yaml
# Ejemplo para GitHub Actions
- name: Run tests
  run: |
    pip install pytest pytest-cov
    pytest --cov
```

## Comandos Útiles

```bash
# Ejecutar solo pruebas que fallaron la última vez
pytest --lf

# Detener en el primer error
pytest -x

# Mostrar print statements
pytest -s

# Ejecutar en paralelo (requiere pytest-xdist)
pytest -n auto
```

## Solución de Problemas

### Error: "ModuleNotFoundError"

Asegúrate de ejecutar pytest desde el directorio raíz del proyecto:

```bash
cd "c:\Users\User\Desktop\DAM 1\Entornos de desarollo\gestor-tareas"
pytest
```

### Las pruebas pasan localmente pero fallan en CI

Verifica que todas las dependencias estén en `requirements.txt`.

## Próximos Pasos

Para mejorar la cobertura de pruebas:

1. Agregar pruebas de integración para la GUI
2. Agregar pruebas end-to-end
3. Configurar CI/CD para ejecutar pruebas automáticamente
4. Agregar pruebas de rendimiento
