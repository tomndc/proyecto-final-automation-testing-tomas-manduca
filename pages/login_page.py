from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import URL_UI


class LoginPage(BasePage):
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        self.abrir_url(URL_UI)
        self.esperar_visible(self.BOTON_LOGIN)
        return self

    def iniciar_sesion(self, usuario, password):
        self.logger.info("Iniciando sesion con el usuario '%s'", usuario)
        self.escribir(self.CAMPO_USUARIO, usuario)
        self.escribir(self.CAMPO_PASSWORD, password)
        self.hacer_click(self.BOTON_LOGIN)

    def ingreso_al_inventario(self):
        return self.url_contiene("/inventory.html")

    def obtener_mensaje_error(self):
        return self.obtener_texto(self.MENSAJE_ERROR)

    def esta_en_login(self):
        return self.esta_visible(self.BOTON_LOGIN)
