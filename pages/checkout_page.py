import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    ETIQUETA_SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    ETIQUETA_IMPUESTO = (By.CLASS_NAME, "summary_tax_label")
    ETIQUETA_TOTAL = (By.CLASS_NAME, "summary_total_label")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, codigo_postal):
        self.logger.info("Completando datos del comprador: %s %s (%s)", nombre, apellido, codigo_postal)
        self.escribir(self.CAMPO_NOMBRE, nombre)
        self.escribir(self.CAMPO_APELLIDO, apellido)
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)

    def continuar(self):
        self.hacer_click(self.BOTON_CONTINUAR)

    def obtener_mensaje_error(self):
        return self.obtener_texto(self.MENSAJE_ERROR)

    def esta_en_resumen(self):
        return self.url_contiene("/checkout-step-two.html")

    def esta_en_datos(self):
        return self.url_contiene("/checkout-step-one.html")

    @staticmethod
    def _extraer_monto(texto):
        return float(re.search(r"\$(\d+(?:\.\d+)?)", texto).group(1))

    def obtener_subtotal(self):
        return self._extraer_monto(self.obtener_texto(self.ETIQUETA_SUBTOTAL))

    def obtener_impuesto(self):
        return self._extraer_monto(self.obtener_texto(self.ETIQUETA_IMPUESTO))

    def obtener_total(self):
        return self._extraer_monto(self.obtener_texto(self.ETIQUETA_TOTAL))

    def finalizar_compra(self):
        self.hacer_click(self.BOTON_FINALIZAR)

    def obtener_mensaje_confirmacion(self):
        return self.obtener_texto(self.MENSAJE_CONFIRMACION)
