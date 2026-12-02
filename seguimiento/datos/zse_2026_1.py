"""Acuerdos de la Primera Sesión Ordinaria 2026 de la Zona Sureste de la CNPJ (7 de julio de 2026).

Fuente: documentos/1ª Sesión Ordinaria 2026 de la Zona Sureste de la Conferencia Nacional de Procuración de Justicia.pdf
Se carga con ``manage.py cargar_acta zse_2026_1``.
"""
from datetime import date

from . import _zonas_2026 as z
from .catalogos import zona
from .liv_2026 import C

REUNION = {
    "organo": ("ZSE-CNPJ", "Zona Sureste de la Conferencia Nacional de Procuración de Justicia"),
    "numero": 1, "numeral": "I", "anio": 2026, "tipo": "ordinaria", "fecha": date(2026, 7, 7), "sede": "",
    "nombre": "Primera Sesión Ordinaria 2026 de la Zona Sureste de la Conferencia Nacional de Procuración de Justicia",
    "observaciones": ("El acta no indica sede ni modalidad. Integrantes (según el acta): Campeche, Chiapas, Guerrero, "
                      "Oaxaca, Quintana Roo, Tabasco, Veracruz y Yucatán."),
}
GRUPOS_ENTREGA = {"zona": zona("Sureste")}
NOTA = z.ST_COORDINA + " Una entrega por cada una de las 8 fiscalías de la Zona Sureste."

ACUERDOS, INFERIDOS = z.armar(
    z.difusion(1, "Modernización tecnológica de la Fiscalía de Veracruz: Ventanilla Digital y órdenes de protección",
               ["Innovación tecnológica", "Violencia contra las mujeres"],
               "PRIMERO. Las personas integrantes de la Zona Sureste de la Conferencia Nacional de Procuración de "
               "Justicia tomamos conocimiento de la estrategia de modernización tecnológica implementada por la "
               "Fiscalía General del Estado de Veracruz, que comprende la operación de la Ventanilla Digital para la "
               "gestión de órdenes de cateo, órdenes de aprehensión y demás diligencias sujetas a control judicial, así "
               "como la incorporación al mecanismo tecnológico interinstitucional para la solicitud, emisión, "
               "notificación, ejecución y seguimiento de órdenes de protección en tiempo real, en el marco de la Ley "
               "del Sistema de Órdenes de Protección Inmediata para el Estado de Veracruz de Ignacio de la Llave "
               "(Veracruzana Protegida), presentada por la Mtra. Lisbeth Aurelia Jiménez Aguirre, Fiscal General del "
               "Estado de Veracruz. Instruimos a la Secretaría Técnica de la Conferencia que comparta esta experiencia "
               "con las instituciones integrantes del órgano colegiado, para su conocimiento.",
               "la estrategia de modernización tecnológica de la Fiscalía General del Estado de Veracruz"),
    z.designacion(2, "Designación del representante de la Zona Sureste",
                  "SEGUNDO. Las personas integrantes de la Zona Sureste de la Conferencia Nacional de Procuración de "
                  "Justicia, por consenso, designamos al Mtro. Juan Manuel León León, Fiscal General del Estado de "
                  "Yucatán como Representante de la Zona Sureste, de conformidad con lo dispuesto en los artículos 35 "
                  "y 43, fracción IV, de los Estatutos de la Conferencia Nacional de Procuración de Justicia.", "F-YUC"),
    ({"numero": 3,
      "titulo": "Coordinación regional: búsqueda de personas, Banco Nacional de Datos Forenses y capacitación",
      "naturaleza": "compromiso", "temas": ["Personas desaparecidas", "Servicios forenses", "Capacitación"],
      "responsable": "ST-CNPJ",
      "texto": ("TERCERO. Los integrantes reconocen la necesidad de mantener una coordinación permanente entre las "
                "instituciones de procuración de justicia de la región y las instancias federales competentes, para "
                "fortalecer los resultados obtenidos hasta la fecha y garantizar la continuidad de las acciones "
                "emprendidas en la zona sureste del país, por lo anterior, las Fiscalías Generales que integramos la "
                "zona Sureste acuerdan dar continuidad a la Estrategia Nacional de atención en la investigación de los "
                "delitos de desaparición de personas, asimismo en el ámbito de sus respectivas competencias, acuerdan "
                "fortalecer los mecanismos de coordinación para la carga y actualización de información en el Banco "
                "Nacional de Datos Forenses y por último acuerdan impulsar una serie de acciones de manera conjunta "
                "para la capacitación y certificación del personal ministerial, policial y pericial conforme al nuevo "
                "Modelo de Investigación e Inteligencia."),
      "compromisos": [
          C("1", "Dar continuidad a la Estrategia Nacional de atención en la investigación de los delitos de "
                 "desaparición de personas.", "ST-CNPJ", plazo=z.SIN_PLAZO,
            entregable="Reporte de acciones de la Estrategia Nacional", entregas="zona"),
          C("2", "Fortalecer los mecanismos de coordinación para la carga y actualización de información en el Banco "
                 "Nacional de Datos Forenses.", "ST-CNPJ", plazo=z.SIN_PLAZO,
            entregable="Reporte de carga y actualización en el BNDF", entregas="zona"),
          C("3", "Impulsar acciones conjuntas de capacitación y certificación del personal ministerial, policial y "
                 "pericial conforme al nuevo Modelo de Investigación e Inteligencia.", "ST-CNPJ", plazo=z.SIN_PLAZO,
            entregable="Reporte de personas capacitadas y certificadas", entregas="zona"),
      ]}, {(3, i): NOTA for i in ("1", "2", "3")}),
)
