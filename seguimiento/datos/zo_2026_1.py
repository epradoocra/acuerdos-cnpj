"""Acuerdos de la Primera Sesión Ordinaria 2026 de la Zona Occidente de la CNPJ (14 de julio de 2026).

Fuente: documentos/1ª Sesión Ordinaria 2026 de la Zona Occidente de la Conferencia Nacional de Procuración de Justicia.pdf
Se carga con ``manage.py cargar_acta zo_2026_1``.
"""
from datetime import date

from . import _zonas_2026 as z
from .catalogos import zona

REUNION = {
    "organo": ("ZOC-CNPJ", "Zona Occidente de la Conferencia Nacional de Procuración de Justicia"),
    "numero": 1, "numeral": "I", "anio": 2026, "tipo": "ordinaria", "fecha": date(2026, 7, 14), "sede": "",
    "nombre": "Primera Sesión Ordinaria 2026 de la Zona Occidente de la Conferencia Nacional de Procuración de Justicia",
    "observaciones": (
        "El acta no indica sede ni modalidad. Integrantes de la Zona Occidente (regionalización de la CNPJ): "
        "Aguascalientes, Colima, Guanajuato, Jalisco, Michoacán, Nayarit y Querétaro. El acuerdo SEXTO del acta dice "
        "«las Zonas Noreste y Noroeste»: parece un error de copia; se cargó como acuerdo de la Zona Occidente."
    ),
}
GRUPOS_ENTREGA = {"zona": zona("Occidente")}
ZONA = "la Zona Occidente (7)"

ACUERDOS, INFERIDOS = z.armar(
    z.difusion(1, "Difusión de la iniciativa en materia de combate a la delincuencia organizada",
               ["Reformas legislativas"],
               "PRIMERO. DIFUSIÓN DE LA INICIATIVA EN MATERIA DE COMBATE A LA DELINCUENCIA ORGANIZADA. Las personas "
               "integrantes de la Zona Occidente de la Conferencia Nacional de Procuración de Justicia tomamos "
               "conocimiento de “Iniciativa sobre competencia concurrente y fortalecimiento de colaboración entre la "
               "Federación y Estados en materia de combate a la Delincuencia Organizada”. Para tal efecto, la Fiscalía "
               "General del Estado de Guanajuato compartirá la documentación técnica correspondiente a través de la "
               "Secretaría Técnica de la Conferencia Nacional de Procuración de Justicia. " + z.COMPARTIR_ST,
               "la iniciativa sobre competencia concurrente en materia de delincuencia organizada", presenta="F-GTO"),
    z.difusion(2, "Difusión de modelos en materia de búsqueda de personas", ["Personas desaparecidas"],
               "SEGUNDO.- DIFUSIÓN DE MODELOS EN MATERIA DE BÚSQUEDA DE PERSONAS. Las personas integrantes de la Zona "
               "Occidente de la Conferencia Nacional de Procuración de Justicia tomamos conocimiento de “Modelos en "
               "materia de búsqueda, investigación, localización e identificación de personas”. Para tal efecto, la "
               "Fiscalía General del Estado de Guanajuato compartirá la documentación técnica correspondiente a través "
               "de la Secretaría Técnica de la Conferencia Nacional de Procuración de Justicia. " + z.COMPARTIR_ST,
               "los modelos en materia de búsqueda, investigación, localización e identificación de personas",
               presenta="F-GTO"),
    z.difusion(3, "Difusión del tema de recuperación patrimonial para el Estado", [],
               "TERCERO.- DIFUSIÓN DEL TEMA DE RECUPERACIÓN PATRIMONIAL PARA EL ESTADO. Las personas integrantes de la "
               "Zona Occidente de la Conferencia Nacional de Procuración de Justicia tomamos conocimiento de "
               "“Recuperación patrimonial para el Estado”. Para tal efecto, la Fiscalía General del Estado de Nayarit "
               "compartirá la documentación técnica correspondiente a través de la Secretaría Técnica de la "
               "Conferencia Nacional de Procuración de Justicia. " + z.COMPARTIR_ST,
               "el tema de recuperación patrimonial para el Estado", presenta="F-NAY"),
    z.difusion(4, "Difusión del Modelo de Coordinación Regional", [],
               "CUARTO.- DIFUSIÓN DEL MODELO DE COORDINACIÓN REGIONAL. Las personas integrantes de la Zona Occidente de "
               "la Conferencia Nacional de Procuración de Justicia tomamos conocimiento del “Modelo de Coordinación "
               "Regional”. Para tal efecto, el Centro de Investigación Criminal compartirá la documentación técnica "
               "correspondiente a través de la Secretaría Técnica de la Conferencia Nacional de Procuración de "
               "Justicia. " + z.COMPARTIR_ST,
               "el Modelo de Coordinación Regional", presenta="CFIC",
               presenta_nota="El acta dice «Centro de Investigación Criminal», que no está en el catálogo; se asignó "
                             "al Centro Federal de Inteligencia Criminal (CFIC) por similitud. Confirmar."),
    z.phi(5, "QUINTO.- ACTUALIZACIÓN DEL PROTOCOLO HOMOLOGADO DE INVESTIGACIÓN Y FORTALECIMIENTO A FISCALÍAS. "
             + z.TEXTO_PHI, ZONA),
    z.forense(6, "SEXTO.- DIAGNÓSTICO DE CAPACIDADES FORENSES (BANCO NACIONAL DE DATOS FORENSES Y REGISTROS NACIONALES "
                 "FORENSES). " + z.TEXTO_FORENSE, ZONA,
              " El acta dice «Zonas Noreste y Noroeste» en este acuerdo (probable error de copia)."),
    z.designacion(7, "Designación del representante de la Zona Occidente",
                  "SÉPTIMO.- DESIGNACIÓN DE REPRESENTANTE DE ZONA. Las personas integrantes de la Zona Occidente de la "
                  "Conferencia Nacional de Procuración de Justicia, por consenso, designamos al Mtro. Bryant Alejandro "
                  "García Ramírez, Fiscal General del Estado de Colima como Representante de la Zona Occidente, de "
                  "conformidad con lo dispuesto en los artículos 35 y 43, fracción IV de los Estatutos de la "
                  "Conferencia Nacional de Procuración de Justicia.", "F-COL"),
)
