import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from pytest_metadata.plugin import metadata_key
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils import config as ajustes
from utils.logger import configurar_logging, obtener_logger

RAIZ = Path(__file__).resolve().parent
CARPETA_CAPTURAS = RAIZ / "reports" / "screenshots"

configurar_logging()
logger = obtener_logger("conftest")


def pytest_configure(config):
    metadatos = config.stash[metadata_key]
    metadatos["Proyecto"] = "Framework de Automatizacion de Pruebas"
    metadatos["Autor"] = "Tomas Manduca"
    metadatos["Sitio UI"] = ajustes.URL_UI
    metadatos["API"] = ajustes.URL_API
    metadatos["Headless"] = str(ajustes.HEADLESS)


def pytest_html_report_title(report):
    report.title = "Reporte de pruebas - Proyecto Final Automation Testing"


@pytest.fixture
def driver():
    opciones = Options()
    opciones.add_argument("--window-size=1366,768")
    opciones.add_argument("--incognito")
    opciones.add_experimental_option("excludeSwitches", ["enable-automation"])
    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    if ajustes.HEADLESS:
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")

    navegador = webdriver.Chrome(options=opciones)
    logger.info("Navegador iniciado")
    yield navegador
    navegador.quit()
    logger.info("Navegador cerrado")


def _nombre_seguro(texto):
    return re.sub(r"[^A-Za-z0-9_-]+", "_", texto).strip("_")


def _guardar_captura(navegador, nombre_test):
    CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)
    marca = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = CARPETA_CAPTURAS / f"{_nombre_seguro(nombre_test)}_{marca}.png"
    navegador.save_screenshot(str(ruta))
    logger.info("Captura guardada en %s", ruta)
    return ruta


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_logstart(nodeid, location):
    logger.info("========== INICIO: %s ==========", nodeid)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" or (reporte.when == "setup" and reporte.failed):
        logger.info("Resultado de %s: %s", item.name, reporte.outcome.upper())

    if reporte.failed and reporte.when in ("setup", "call"):
        if reporte.longrepr is not None:
            logger.error("Detalle del fallo en %s:\n%s", item.name, reporte.longreprtext)

        navegador = item.funcargs.get("driver")
        if navegador is None:
            return

        try:
            _guardar_captura(navegador, item.name)
            imagen = navegador.get_screenshot_as_base64()
        except Exception as error:
            logger.error("No se pudo tomar la captura: %s", error)
            return

        extras = getattr(reporte, "extras", [])
        extras.append(pytest_html.extras.image(imagen, name=item.name))
        reporte.extras = extras
