"""Acuerdos de la Primera Sesión Ordinaria 2026 de las Zonas Noreste y Noroeste de la CNPJ (9 de julio de 2026).

Fuente: documentos/1ª Sesión Ordinaria 2026 de las Zonas Noreste y Noroeste de la Conferencia Nacional de Procuración de Justicia.pdf
Las dos zonas sesionaron juntas: se registra un órgano conjunto y las entregas van a las 11 instituciones de ambas.
Se carga con ``manage.py cargar_acta znn_2026_1``.
"""
from datetime import date

from . import _zonas_2026 as z
from .catalogos import zona

REUNION = {
    "organo": ("ZNE-ZNO-CNPJ", "Zonas Noreste y Noroeste de la Conferencia Nacional de Procuración de Justicia"),
    "numero": 1, "numeral": "I", "anio": 2026, "tipo": "ordinaria", "fecha": date(2026, 7, 9), "sede": "",
    "nombre": ("Primera Sesión Ordinaria 2026 de las Zonas Noreste y Noroeste de la Conferencia Nacional de "
               "Procuración de Justicia"),
    "observaciones": (
        "El acta no indica sede ni modalidad. Sesión conjunta. Zona Noreste: Coahuila, Durango, Nuevo León, San Luis "
        "Potosí, Tamaulipas y Zacatecas. Zona Noroeste: Baja California, Baja California Sur, Chihuahua, Sinaloa y "
        "Sonora. En el acta solo se designa representante de la Zona Noreste."
    ),
}
GRUPOS_ENTREGA = {"zona": zona("Noreste") + zona("Noroeste")}
ZONAS = "las Zonas Noreste y Noroeste (11)"

ACUERDOS, INFERIDOS = z.armar(
    z.difusion(1, "Plataforma de inteligencia viva para la investigación de búsqueda de personas (Nuevo León)",
               ["Personas desaparecidas", "Innovación tecnológica"],
               "PRIMERO. Las personas integrantes de la Zona Noroeste y Noreste de la Conferencia Nacional de "
               "Procuración de Justicia tomamos conocimiento de la metodología “Plataforma de inteligencia viva, como "
               "mejora en el proceso de investigación de búsqueda de personas”, presentada por la Fiscalía General de "
               "Justicia del Estado de Nuevo León. Para tal efecto, la Fiscalía General de Justicia del Estado de Nuevo "
               "León compartirá la documentación técnica correspondiente a través de la Secretaría Técnica de la "
               "Conferencia Nacional de Procuración de Justicia. Instruimos a la Secretaría Técnica de la Conferencia "
               "que comparta esta experiencia con las instituciones integrantes del órgano colegiado, para su "
               "conocimiento.",
               "la metodología «Plataforma de inteligencia viva»", presenta="F-NL"),
    z.phi(2, "SEGUNDO.- " + z.TEXTO_PHI, ZONAS),
    z.forense(3, "TERCERO. - " + z.TEXTO_FORENSE, ZONAS),
    z.difusion(4, "Estrategia para el Fortalecimiento de Procuración de Justicia (Sonora)", [],
               "CUARTO. - Las personas integrantes de la Zona Noroeste y Noreste de la Conferencia Nacional de "
               "Procuración de Justicia tomamos conocimiento de la Estrategia para el Fortalecimiento de Procuración de "
               "Justicia presentada por el Dr. Gustavo Rómulo Salas Chávez, Fiscal General del Estado de Sonora. "
               "Instruimos a la Secretaría Técnica de la Conferencia que comparta esta experiencia con las instituciones "
               "integrantes del órgano colegiado, para su conocimiento.",
               "la Estrategia para el Fortalecimiento de Procuración de Justicia de Sonora"),
    z.designacion(5, "Designación de la representante de la Zona Noreste",
                  "QUINTO.- Las personas integrantes de la Zona Noreste de la Conferencia Nacional de Procuración de "
                  "Justicia, por consenso, designamos a la Mtra. Sonia Yadira de la Garza Fragoso, Fiscal General del "
                  "Estado de Durango como Representante de la Zona Noreste, de conformidad con lo dispuesto en los "
                  "artículos 35 y 43, fracción IV de los Estatutos de la Conferencia Nacional de Procuración de "
                  "Justicia.", "F-DGO"),
)
