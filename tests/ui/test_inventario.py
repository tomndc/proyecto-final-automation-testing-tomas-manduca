import pytest

from pages.inventario_page import InventarioPage


@pytest.mark.ui
@pytest.mark.smoke
def test_catalogo_muestra_seis_productos(inventario):
    nombres = inventario.obtener_nombres()

    assert len(nombres) == 6, f"Se esperaban 6 productos y hay {len(nombres)}"
    assert len(set(nombres)) == len(nombres), "Hay productos repetidos en el catalogo"
    assert all(precio > 0 for precio in inventario.obtener_precios())


@pytest.mark.ui
@pytest.mark.parametrize(
    "criterio, invertir",
    [("lohi", False), ("hilo", True)],
    ids=["precio_menor_a_mayor", "precio_mayor_a_menor"],
)
def test_ordenar_por_precio(inventario, criterio, invertir):
    inventario.ordenar_por(criterio)

    precios = inventario.obtener_precios()
    assert precios == sorted(precios, reverse=invertir), f"Precios mal ordenados: {precios}"


@pytest.mark.ui
@pytest.mark.parametrize(
    "criterio, invertir",
    [("az", False), ("za", True)],
    ids=["nombre_a_z", "nombre_z_a"],
)
def test_ordenar_por_nombre(inventario, criterio, invertir):
    inventario.ordenar_por(criterio)

    nombres = inventario.obtener_nombres()
    assert nombres == sorted(nombres, reverse=invertir), f"Nombres mal ordenados: {nombres}"
