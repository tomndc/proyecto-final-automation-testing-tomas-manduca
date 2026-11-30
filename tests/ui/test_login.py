import pytest

from pages.inventario_page import InventarioPage
from utils.datos import leer_csv

CASOS = leer_csv("login.csv")
CASOS_EXITOSOS = [caso for caso in CASOS if caso["resultado"] == "exito"]
CASOS_CON_ERROR = [caso for caso in CASOS if caso["resultado"] == "error"]


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.parametrize("caso", CASOS_EXITOSOS, ids=[c["caso"] for c in CASOS_EXITOSOS])
def test_login_exitoso(driver, login_page, caso):
    login_page.iniciar_sesion(caso["usuario"], caso["password"])

    assert login_page.ingreso_al_inventario(), f"No redirigio al inventario: {login_page.url_actual()}"
    assert InventarioPage(driver).obtener_titulo() == "Products"


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("caso", CASOS_CON_ERROR, ids=[c["caso"] for c in CASOS_CON_ERROR])
def test_login_con_datos_invalidos(login_page, caso):
    login_page.iniciar_sesion(caso["usuario"], caso["password"])

    mensaje = login_page.obtener_mensaje_error()
    assert mensaje == caso["mensaje_esperado"], f"Mensaje inesperado: '{mensaje}'"
    assert "/inventory.html" not in login_page.url_actual()


@pytest.mark.ui
def test_logout_vuelve_al_login(driver, login_page, inventario):
    inventario.cerrar_sesion()

    assert login_page.esta_en_login(), "Despues del logout no se mostro el formulario de login"
