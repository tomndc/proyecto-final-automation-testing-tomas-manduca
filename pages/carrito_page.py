from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CarritoPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")
    BOTON_SEGUIR_COMPRANDO = (By.ID, "continue-shopping")

    def esta_abierto(self):
        return self.url_contiene("/cart.html")

    def obtener_nombres(self):
        return [elemento.text for elemento in self.buscar_todos(self.NOMBRES)]

    def cantidad_de_items(self):
        return len(self.buscar_todos(self.ITEMS))

    def quitar_producto(self, nombre):
        self.logger.info("Quitando del carrito: %s", nombre)
        for item in self.buscar_todos(self.ITEMS):
            if item.find_element(*self.NOMBRES).text == nombre:
                item.find_element(By.TAG_NAME, "button").click()
                return
        raise ValueError(f"El producto '{nombre}' no esta en el carrito")

    def seguir_comprando(self):
        self.hacer_click(self.BOTON_SEGUIR_COMPRANDO)

    def ir_a_checkout(self):
        self.hacer_click(self.BOTON_CHECKOUT)
