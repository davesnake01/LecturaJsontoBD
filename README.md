# LecturaJsontoBD 📊

**Script Python para importación de datos de portales web desde JSON a base de datos SQL Server**

## 📋 Descripción

LecturaJsontoBD es una herramienta que automatiza la lectura de un archivo JSON conteniendo información de sitios web por país y los inserta en una base de datos SQL Server. El script realiza búsquedas cruzadas en una base de datos SQLite local para validar información de países antes de insertar los registros.

### Caso de uso
- Importación masiva de portales web/sitios de noticias organizados por país
- Mapeo de información de sitios con datos de países existentes
- Poblamiento de tabla `PortalesWebOP` en base de datos SQL Server

---

## 🏗️ Estructura del Proyecto

```
LecturaJsontoBD/
├── main.py                 # Script principal
├── database.py             # Configuración de conexiones a BD
├── ingresopaises.json      # JSON con datos de portales web
├── Paises                  # Base de datos SQLite local
└── .idea/                  # Configuración de IDE
```

### Archivos principales

#### `main.py`
Contiene dos funciones principales:
- **`lecturaDatos()`**: Lee el JSON, consulta SQLite y procesa cada país y sitio
- **`grabardatosOP()`**: Inserta los datos en la tabla `PortalesWebOP` de SQL Server

#### `database.py`
Define las conexiones a dos instancias de SQL Server:
- `database`: Conexión a BD `LPI`
- `database05`: Conexión a BD `RobotChile` (usada por este script)

#### `ingresopaises.json`
Estructura JSON con países como claves y arrays de sitios web:

```json
{
  "Perú": [
    {"id_site": 40456, "sitename": "Rpp", "url": "rpp.pe"},
    {"id_site": 77893, "sitename": "LaRepública", "url": "larepublica.pe"}
  ],
  "Panamá": [
    {"id_site": 84496, "sitename": "La Estrella de Panama", "url": "laestrella.com.pa"}
  ]
}
```

---

## 🚀 Instalación y Requisitos

### Dependencias
```bash
pip install pyodbc
```

### Requisitos del sistema
- **Python 3.6+**
- **SQL Server** con acceso configurado
- **SQLite3** (incluido en Python)
- **ODBC Driver for SQL Server** instalado en el sistema

### Configuración de conexiones
Edita `database.py` con tus credenciales:

```python
database05 = pyodbc.connect(
    'DSN=sqlserverdatasource5;'
    'DATABASE=RobotChile;'
    'UID=tu_usuario;'
    'PWD=tu_contraseña'
)
```

---

## 📝 Uso

### Ejecución básica
```bash
python main.py
```

### Flujo del script

1. **Carga JSON**: Lee `ingresopaises.json`
2. **Conecta a SQLite**: Abre base de datos local `Paises`
3. **Para cada país**:
   - Busca el país en SQLite para obtener `idpais` y `nomenclatura`
   - Itera sobre cada sitio web del país
   - Muestra información del procesamiento
   - Inserta el registro en SQL Server

4. **Registro de datos**: Cada inserción incluye:
   - ID del sitio
   - Nombre del portal
   - URL
   - ID de diario (autoincremental desde 102526)
   - Código de país
   - Nombre del país
   - Fecha de ingreso (automática: GETDATE())

---

## 🔍 Detalles técnicos

### Tabla de destino: `PortalesWebOP`
```sql
[id_site]              -- Identificador único del sitio
[name]                 -- Nombre del portal
[url]                  -- URL del sitio
[id_diario]            -- Identificador incremental
[domain]               -- Dominio
[countrycode]          -- Código del país (nomenclatura)
[countryname]          -- Nombre del país
[id_pais]              -- FK a tabla de países
[fecha_ingreso]        -- Fecha de inserción
-- ... otros campos inicializados en 0
```

### Validación de países
El script consulta la tabla `paises` en SQLite:
- Si encuentra el país: obtiene `idpais` y `nomenclatura`
- Si NO encuentra: registra un mensaje y continúa con valores `None`

---

## ⚠️ Notas importantes

### Seguridad
- ⚠️ Los datos de conexión están hardcodeados en `database.py`
- Considera usar variables de entorno o archivos `.env`:
  ```python
  import os
  from dotenv import load_dotenv
  load_dotenv()
  
  db_connection = os.getenv('SQL_SERVER_DSN')
  ```

### Rendimiento
- El script inserta registros uno por uno
- Para grandes volúmenes, considera usar **bulk insert** o transacciones

### Mejoras futuras (según comentarios del código)
- Agregar todos los países de Europa que falten
- Manejo de errores más robusto
- Logging en lugar de prints
- Validación de URLs

---

## 🐛 Manejo de errores

El script captura errores de SQL Server:
```python
except pyodbc.Error as ex:
    print(ex)
    cursor.close()
```

**Mejora recomendada**: Agregar logging y rollback en caso de error

---

## 📊 Estadísticas del proyecto

- **Lenguaje**: Python 100%
- **Commits**: 1
- **Forks**: 0
- **Stars**: 0

---

## 👤 Autor

Creado por: **davesnake01**

---

## 📄 Licencia

No especificada

---

## 🤝 Contribuciones

Para sugerencias o mejoras, considerados:
1. Migrar a async/await para operaciones de BD
2. Implementar logging con `logging` module
3. Agregar validación de datos antes de insertar
4. Usar SQLAlchemy ORM para mayor flexibilidad
5. Agregar tests unitarios

---

**Última actualización**: Julio 2026
