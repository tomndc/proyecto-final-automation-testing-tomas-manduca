import pytest

from utils.api_client import ClienteAPI


@pytest.fixture
def api():
    cliente = ClienteAPI()
    yield cliente
    cliente.cerrar()
