"""Sesión cnpj_lii de la CNPJ (2025). Desglose en _actas_2025.py; se carga con ``manage.py cargar_acta cnpj_lii``."""
from ._actas_2025 import acta

REUNION, ACUERDOS, INFERIDOS, GRUPOS_ENTREGA = acta("cnpj_lii")
