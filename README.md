# Proyecto Final - Framework de Automatización de Pruebas

Trabajo final integrador del curso de Automation Testing. Es un framework de pruebas automatizadas en Python que cubre dos capas:

- **UI:** pruebas de [SauceDemo](https://www.saucedemo.com/) con Selenium WebDriver y el patrón Page Object Model.
- **API:** pruebas de [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con la librería Requests.

Está pensado para que agregar una prueba nueva sea simple: se crea el test, se reutilizan las páginas o el cliente de API que ya existen y, si hace falta, se suma una fila a los archivos de datos.

## Tecnologías

- Python 3.10 o superior
- Pytest como framework de testing
- Selenium WebDriver (Chrome)
- Requests
- pytest-html para el reporte
- Git y GitHub (con GitHub Actions para la integración continua)

## Estructura del proyecto

```text
├── .github/workflows/
│   └── tests.yml              # pipeline de GitHub Actions
├── data/
│   ├── login.csv              # casos de login (válidos e inválidos)
│   ├── checkout.json          # datos de compradores y productos
│   └── api.json               # payloads y parámetros para la API
├── pages/                     # Page Objects
│   ├── base_page.py           # esperas y acciones comunes
│   ├── login_page.py
│   ├── inventario_page.py
│   ├── carrito_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/
│   │   ├── conftest.py        # fixtures de login e inventario
│   │   ├── test_login.py
│   │   ├── test_inventario.py
│   │   ├── test_carrito.py
│   │   └── test_checkout.py
│   └── api/
│       ├── conftest.py        # fixture del cliente de API
│       └── test_jsonplaceholder.py
├── utils/
│   ├── api_client.py          # cliente HTTP con logging
│   ├── config.py              # URLs, timeouts y modo headless
│   ├── datos.py               # lectura de CSV y JSON
│   └── logger.py              # configuración del log
├── reports/                   # reporte HTML, log y capturas (se generan al correr)
├── conftest.py                # driver, capturas en fallos y datos del reporte
├── pytest.ini
├── requirements.txt
└── README.md
```

La lógica de interacción con la página vive en `pages/` y los tests solo llaman a esos métodos y hacen las verificaciones. Así, si cambia un selector, se corrige en un solo lugar.

## Casos de prueba

### UI (SauceDemo)

| Archivo              | Qué valida                                                                                   | Datos           |
| -------------------- | -------------------------------------------------------------------------------------------- | --------------- |
| `test_login.py`      | Login exitoso con `standard_user` y `problem_user`                                           | `login.csv`     |
| `test_login.py`      | Login negativo: usuario bloqueado, contraseña incorrecta, usuario inexistente, campos vacíos | `login.csv`     |
| `test_login.py`      | Logout y vuelta al formulario de login                                                       | -               |
| `test_inventario.py` | El catálogo muestra 6 productos sin repetidos                                                | -               |
| `test_inventario.py` | Orden por precio y por nombre (ascendente y descendente)                                     | parametrizado   |
| `test_carrito.py`    | Agregar y quitar productos, contador del carrito, contenido del carrito                      | -               |
| `test_checkout.py`   | Compra completa: carrito, datos, resumen (subtotal y total) y confirmación                   | `checkout.json` |
| `test_checkout.py`   | Checkout negativo: nombre, apellido o código postal vacío                                    | `checkout.json` |

### API (JSONPlaceholder)

| Test                                                | Método   | Qué valida                                                                                    |
| --------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------- |
| `test_obtener_post_existente`                       | GET      | Código 200, header JSON y estructura del post                                                 |
| `test_listar_usuarios`                              | GET      | 10 usuarios con los campos esperados                                                          |
| `test_obtener_post_inexistente_devuelve_404`        | GET      | Código 404 y cuerpo vacío                                                                     |
| `test_crear_post`                                   | POST     | Código 201 y datos devueltos (3 casos desde `api.json`)                                       |
| `test_actualizar_post`                              | PUT      | Código 200 y título modificado                                                                |
| `test_eliminar_post`                                | DELETE   | Código 200 y cuerpo vacío                                                                     |
| `test_filtrar_posts_por_usuario`                    | GET      | Todos los posts devueltos pertenecen al usuario filtrado                                      |
| `test_flujo_encadenado_usuario_posts_y_comentarios` | GET/POST | Usuario → sus posts → comentarios del primer post → creación de un post con el id del usuario |

## Instalación

Hace falta tener Python y Google Chrome instalados. Selenium descarga solo el driver que corresponde.

```bash
git clone https://github.com/tomndc/proyecto-final-automation-testing-tomas-manduca.git
cd proyecto-final-automation-testing-tomas-manduca

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

## Ejecución

Todas las pruebas (UI + API). El reporte HTML se genera solo:

```bash
pytest
```

Solo una parte:

```bash
pytest tests/ui
pytest tests/api
pytest -m smoke
pytest -m negativo
pytest tests/ui/test_login.py -k bloqueado
```

Sin abrir la ventana del navegador:

```bash
# Mac / Linux
HEADLESS=1 pytest

# Windows (PowerShell)
$env:HEADLESS="1"; pytest
```

Variables de entorno opcionales: `URL_UI`, `URL_API`, `TIMEOUT`, `TIMEOUT_API` y `HEADLESS`.

## Reportes y evidencias

Al terminar la ejecución se generan estos archivos en `reports/`:

- **`reporte.html`**: reporte de pytest-html, es un único archivo que se abre con el navegador.
- **`ejecucion.log`**: log con los pasos clave de cada test (inicio, páginas visitadas, datos usados, peticiones HTTP con su código de respuesta y tiempo, resultado y detalle del error si falló).
- **`screenshots/`**: una captura por cada test de UI que falla, con el nombre del test y la fecha y hora (por ejemplo `test_login_exitoso_usuario_estandar_20261130_174106.png`).

### Cómo leer el reporte HTML

1. Arriba se ve el resumen: cantidad de tests pasados, fallados y con error, y el tiempo total.
2. La tabla muestra cada test con su estado (`Passed`, `Failed`, `Error`) y su duración. Se puede filtrar por estado con las casillas del encabezado.
3. Al hacer clic en una fila de un test fallado se despliega el detalle: el assert que no se cumplió, el log de esa prueba y la **captura de pantalla** del navegador en el momento del fallo.
4. Para depurar a fondo, se busca el nombre del test en `ejecucion.log`.

## Integración continua

El workflow `.github/workflows/tests.yml` corre todo el conjunto en modo headless con cada push o pull request a `main`. Al finalizar, la carpeta `reports/` se sube como artefacto llamado `reportes`, se puede descargar desde la pestaña **Actions** del repositorio.

## Independencia de las pruebas

Cada test de UI abre su propio navegador en modo incógnito y hace su propio login desde cero, y los tests de API usan una sesión nueva. Si uno falla, no afecta a los demás.

## Flujo de trabajo con Git

El desarrollo se hizo con ramas por funcionalidad (`feature/...`) que luego se fusionaron a `main`.
