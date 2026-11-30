import logging
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO_LOG = RAIZ / "reports" / "ejecucion.log"
FORMATO = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
NOMBRE_BASE = "automation"


def configurar_logging():
    logger_base = logging.getLogger(NOMBRE_BASE)
    if logger_base.handlers:
        return logger_base

    ARCHIVO_LOG.parent.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(ARCHIVO_LOG, mode="w", encoding="utf-8")
    handler.setFormatter(logging.Formatter(FORMATO))
    logger_base.setLevel(logging.DEBUG)
    logger_base.addHandler(handler)
    return logger_base


def obtener_logger(nombre):
    return logging.getLogger(f"{NOMBRE_BASE}.{nombre}")
