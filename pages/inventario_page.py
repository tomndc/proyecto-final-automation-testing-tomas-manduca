from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventarioPage(BasePage):
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    SELECTOR_ORDEN = (By.CLASS_NAME, "product_sort_container")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    LINK_LOGOUT = (By.ID, "logout_sidebar_link")

    def obtener_titulo(self):
        return self.obtener_texto(self.TITULO)

    def obtener_productos(self):
        self.esperar_visible(self.PRODUCTOS)
        return self.buscar_todos(self.PRODUCTOS)

    def obtener_nombres(self):
        self.esperar_visible(self.NOMBRES)
        return [elemento.text for elemento in self.buscar_todos(self.NOMBRES)]

    def obtener_precios(self):
        self.esperar_visible(self.PRECIOS)
        return [float(elemento.text.replace("$", "")) for elemento in self.buscar_todos(self.PRECIOS)]

    def obtener_precio_de(self, nombre):
        for producto in self.obtener_productos():
            if producto.find_element(*self.NOMBRES).text == nombre:
                return float(producto.find_element(*self.PRECIOS).text.replace("$", ""))
        raise ValueError(f"No existe el producto '{nombre}' en el catalogo")

    def _boton_de(self, nombre):
        for producto in self.obtener_productos():
            if producto.find_element(*self.NOMBRES).text == nombre:
                return producto.find_element(By.TAG_NAME, "button")
        raise ValueError(f"No existe el producto '{nombre}' en el catalogo")

    def agregar_producto(self, nombre):
        self.logger.info("Agregando al carrito: %s", nombre)
        self._boton_de(nombre).click()

    def quitar_producto(self, nombre):
        self.logger.info("Quitando del carrito: %s", nombre)
        self._boton_de(nombre).click()

    def texto_boton_de(self, nombre):
        return self._boton_de(nombre).text

    def obtener_cantidad_carrito(self):
        badges = self.buscar_todos(self.CONTADOR_CARRITO)
        if not badges:
            return 0
        return int(badges[0].text)

    def ordenar_por(self, valor):
        self.logger.info("Ordenando productos por '%s'", valor)
        Select(self.esperar_visible(self.SELECTOR_ORDEN)).select_by_value(valor)

    def ir_al_carrito(self):
        self.hacer_click(self.ICONO_CARRITO)

    def cerrar_sesion(self):
        self.logger.info("Cerrando sesion")
        self.hacer_click(self.BOTON_MENU)
        self.hacer_click(self.LINK_LOGOUT)
