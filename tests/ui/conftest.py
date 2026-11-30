import pytest

from pages.inventario_page import InventarioPage
from pages.login_page import LoginPage
from utils.config import PASSWORD_ESTANDAR, USUARIO_ESTANDAR


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).abrir()


@pytest.fixture
def inventario(driver, login_page):
    login_page.iniciar_sesion(USUARIO_ESTANDAR, PASSWORD_ESTANDAR)
    assert login_page.ingreso_al_inventario(), "No se pudo llegar al inventario despues del login"
    return InventarioPage(driver)
