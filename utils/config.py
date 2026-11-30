import os

URL_UI = os.getenv("URL_UI", "https://www.saucedemo.com/")
URL_API = os.getenv("URL_API", "https://jsonplaceholder.typicode.com")
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
TIMEOUT_API = int(os.getenv("TIMEOUT_API", "10"))
HEADLESS = os.getenv("HEADLESS", "0") == "1"
USUARIO_ESTANDAR = "standard_user"
PASSWORD_ESTANDAR = "secret_sauce"
