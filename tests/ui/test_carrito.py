import pytest

from pages.carrito_page import CarritoPage

PRODUCTO_A = "Sauce Labs Backpack"
PRODUCTO_B = "Sauce Labs Bike Light"


@pytest.mark.ui
@pytest.mark.smoke
def test_agregar_producto_actualiza_contador(inventario):
    assert inventario.obtener_cantidad_carrito() == 0

    inventario.agregar_producto(PRODUCTO_A)

    assert inventario.obtener_cantidad_carrito() == 1
    assert inventario.texto_boton_de(PRODUCTO_A) == "Remove"


@pytest.mark.ui
def test_producto_agregado_aparece_en_el_carrito(driver, inventario):
    inventario.agregar_producto(PRODUCTO_A)
    inventario.agregar_producto(PRODUCTO_B)
    inventario.ir_al_carrito()

    carrito = CarritoPage(driver)
    assert carrito.esta_abierto()
    assert sorted(carrito.obtener_nombres()) == sorted([PRODUCTO_A, PRODUCTO_B])


@pytest.mark.ui
def test_quitar_producto_desde_el_inventario(inventario):
    inventario.agregar_producto(PRODUCTO_A)
    inventario.agregar_producto(PRODUCTO_B)

    inventario.quitar_producto(PRODUCTO_A)

    assert inventario.obtener_cantidad_carrito() == 1
    assert inventario.texto_boton_de(PRODUCTO_A) == "Add to cart"


@pytest.mark.ui
def test_quitar_producto_desde_el_carrito(driver, inventario):
    inventario.agregar_producto(PRODUCTO_A)
    inventario.agregar_producto(PRODUCTO_B)
    inventario.ir_al_carrito()

    carrito = CarritoPage(driver)
    carrito.quitar_producto(PRODUCTO_A)

    assert carrito.obtener_nombres() == [PRODUCTO_B]
    assert carrito.cantidad_de_items() == 1
