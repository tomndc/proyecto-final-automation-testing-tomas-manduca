from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import TIMEOUT
from utils.logger import obtener_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.logger = obtener_logger(self.__class__.__name__)

    def _esperar(self, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout)

    def abrir_url(self, url):
        self.logger.info("Abriendo %s", url)
        self.driver.get(url)

    def esperar_visible(self, locator, timeout=TIMEOUT):
        return self._esperar(timeout).until(EC.visibility_of_element_located(locator))

    def esperar_clickeable(self, locator, timeout=TIMEOUT):
        return self._esperar(timeout).until(EC.element_to_be_clickable(locator))

    def buscar_todos(self, locator):
        return self.driver.find_elements(*locator)

    def hacer_click(self, locator):
        self.logger.info("Click en %s", locator)
        self.esperar_clickeable(locator).click()

    def escribir(self, locator, texto):
        self.logger.info("Escribiendo '%s' en %s", texto, locator)
        campo = self.esperar_visible(locator)
        campo.clear()
        campo.send_keys(texto)

    def obtener_texto(self, locator):
        return self.esperar_visible(locator).text

    def esta_visible(self, locator, timeout=3):
        try:
            self.esperar_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def url_contiene(self, fragmento, timeout=TIMEOUT):
        try:
            self._esperar(timeout).until(EC.url_contains(fragmento))
            return True
        except TimeoutException:
            return False

    def url_actual(self):
        return self.driver.current_url
