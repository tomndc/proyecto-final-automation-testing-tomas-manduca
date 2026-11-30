import pytest

from pages.carrito_page import CarritoPage
from pages.checkout_page import CheckoutPage
from utils.datos import leer_json

DATOS = leer_json("checkout.json")
COMPRAS_VALIDAS = DATOS["validos"]
COMPRAS_INVALIDAS = DATOS["invalidos"]


@pytest.mark.ui
@pytest.mark.e2e
@pytest.mark.parametrize("compra", COMPRAS_VALIDAS, ids=[c["caso"] for c in COMPRAS_VALIDAS])
def test_compra_completa(driver, inventario, compra):
    precios = {}
    for producto in compra["productos"]:
        precios[producto] = inventario.obtener_precio_de(producto)
        inventario.agregar_producto(producto)
    assert inventario.obtener_cantidad_carrito() == len(compra["productos"])

    inventario.ir_al_carrito()
    carrito = CarritoPage(driver)
    assert sorted(carrito.obtener_nombres()) == sorted(compra["productos"])
    carrito.ir_a_checkout()

    checkout = CheckoutPage(driver)
    checkout.completar_datos(compra["nombre"], compra["apellido"], compra["codigo_postal"])
    checkout.continuar()
    assert checkout.esta_en_resumen(), "No se llego al resumen de la compra"

    subtotal_esperado = round(sum(precios.values()), 2)
    assert checkout.obtener_subtotal() == subtotal_esperado
    assert checkout.obtener_total() == round(checkout.obtener_subtotal() + checkout.obtener_impuesto(), 2)

    checkout.finalizar_compra()
    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"
    assert inventario.obtener_cantidad_carrito() == 0


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("compra", COMPRAS_INVALIDAS, ids=[c["caso"] for c in COMPRAS_INVALIDAS])
def test_checkout_con_datos_incompletos(driver, inventario, compra):
    inventario.agregar_producto("Sauce Labs Backpack")
    inventario.ir_al_carrito()
    CarritoPage(driver).ir_a_checkout()

    checkout = CheckoutPage(driver)
    checkout.completar_datos(compra["nombre"], compra["apellido"], compra["codigo_postal"])
    checkout.continuar()

    assert checkout.obtener_mensaje_error() == compra["mensaje_esperado"]
    assert checkout.esta_en_datos(), "Avanzo de pantalla con datos incompletos"
