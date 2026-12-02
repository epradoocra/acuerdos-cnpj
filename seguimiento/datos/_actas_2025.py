"""Desglose de las 10 sesiones de 2025 de la CNPJ (Asambleas LII y LIII y sesiones de zona).

Fuente: https://www.fgr.org.mx/swb/CNPJ/Acuerdos (PDF descargados el 01/12/2026). Los textos íntegros de cada acuerdo
están en ``textos_2025.json`` (extraídos de los PDF); aquí solo se clasifica cada acuerdo y se desglosan sus
compromisos. Cada sesión se carga con ``manage.py cargar_acta <módulo>`` (p. ej. ``zoc_2025_1``).

Números de reunión: las sesiones de zona de 2025 usan 20251 y 20252 (la 1ª sesión de 2026 ya ocupa el 1).
Todos los compromisos quedan pendientes; los que tienen fecha pasada en el acta aparecerán vencidos.
"""
import json
from datetime import date
from pathlib import Path

from .catalogos import zona
from .liv_2026 import C

TEXTOS = json.loads((Path(__file__).with_name("textos_2025.json")).read_text(encoding="utf-8"))
SIN_PLAZO = "Sin plazo en el acta"
ST_COORDINA = "La obligación recae en las instituciones integrantes (explícito); se asignó a la ST la coordinación del seguimiento."
ST_SIN_SUJETO = "El acuerdo ordena la acción sin nombrar responsable; se asignó a la ST como coordinadora."
SEGUIMIENTO = ("Es una solicitud a una autoridad que no integra la Conferencia; se asignó a la ST el seguimiento "
               "de la respuesta.")

ORGANOS = {
    "ZOC": ("ZOC-CNPJ", "Zona Occidente de la Conferencia Nacional de Procuración de Justicia"),
    "ZC": ("ZC-CNPJ", "Zona Centro de la Conferencia Nacional de Procuración de Justicia"),
    "ZSE": ("ZSE-CNPJ", "Zona Sureste de la Conferencia Nacional de Procuración de Justicia"),
    "ZNN": ("ZNE-ZNO-CNPJ", "Zonas Noreste y Noroeste de la Conferencia Nacional de Procuración de Justicia"),
    "CNPJ": ("CNPJ", "Conferencia Nacional de Procuración de Justicia"),
}
GRUPOS = {"ZOC": zona("Occidente"), "ZC": zona("Centro"), "ZSE": zona("Sureste"),
          "ZNN": zona("Noreste") + zona("Noroeste")}


class Acta:
    """Acumula acuerdos e incisos inferidos con una sintaxis breve."""

    def __init__(self, clave):
        self.clave, self.acuerdos, self.inferidos = clave, [], {}

    def acuerdo(self, n, titulo, naturaleza, temas, *compromisos, responsable="ST-CNPJ"):
        lista = []
        for i, (c, nota) in enumerate(compromisos, 1):
            c["inciso"] = str(i)
            lista.append(c)
            if nota:
                self.inferidos[(n, str(i))] = nota
        self.acuerdos.append({"numero": n, "titulo": titulo, "naturaleza": naturaleza, "temas": list(temas),
                              "responsable": responsable, "texto": TEXTOS[self.clave][str(n)], "compromisos": lista})


def k(descripcion, responsable="ST-CNPJ", corresponsables=(), entregable="", entregas=None, nota="", fecha=None,
      plazo=SIN_PLAZO):
    """Un compromiso; ``nota`` vacía = responsable nombrado en el acta."""
    return C("", descripcion, responsable, list(corresponsables), fecha=fecha, plazo=plazo, entregable=entregable,
             entregas=entregas), nota


def todas(descripcion, entregable, corresponsables=(), **kw):
    """Obligación de cada institución integrante: una entrega por institución; la ST coordina (por validar)."""
    return k(descripcion, corresponsables=corresponsables, entregable=entregable, entregas="zona",
             nota=kw.pop("nota", ST_COORDINA), **kw)


# ----------------------------------------------------------------------- piezas repetidas entre sesiones

def rcaf(a, n, fecha=None):
    plazo = "Reunión en la segunda quincena de abril de 2025" if fecha else SIN_PLAZO
    a.acuerdo(n, "Registro Criminal de Armas de Fuego (RCAF): célula focal por entidad", "compromiso",
              ["Innovación tecnológica"],
              todas("Ratificar la designación de la persona titular de la Unidad de Análisis de Información (o de la "
                    "Policía de Investigación) que conformará la célula focal del RCAF.",
                    "Oficio de ratificación o designación", ["CFIC"]),
              k("Proporcionar a las células focales los datos históricos de armas de fuego aseguradas.", "AIC",
                entregable="Datos históricos entregados a cada entidad"),
              k("Coordinarse con las células focales y convocar la reunión para implementar las siguientes etapas "
                "del RCAF.", "CFIC", entregable="Reunión de implementación realizada", fecha=fecha, plazo=plazo))


def senap(a, n, titulo="Sistema Estadístico Nacional de Procuración de Justicia (SENAP)", naturaleza="compromiso"):
    a.acuerdo(n, titulo, naturaleza, ["Estadística e incidencia"],
              todas("Consolidar y entregar la información estadística requerida por el SENAP y fortalecer los "
                    "sistemas de información.", "Información cargada y validada en el SENAP", ["FGR"]))


def instrumento_delitos(a, n):
    a.acuerdo(n, "Actualización del instrumento de registro, clasificación y reporte de delitos y víctimas "
                 "(acuerdo 11/L/2024 del CNSP)", "compromiso", ["Estadística e incidencia"],
              todas("Adecuar procesos y sistemas y remitir la información alineada a los nuevos criterios "
                    "(desagregada con fecha exacta y municipio).", "Información remitida con los nuevos criterios",
                    ["SESNSP"]),
              k("Brindar acompañamiento técnico y supervisar la implementación del acuerdo 11/L/2024.", "SESNSP",
                entregable="Reporte del mecanismo de monitoreo"))


def lineamientos_registros(a, n, titulo="Asuntos generales"):
    return k("Remitir a las fiscalías y procuradurías los proyectos de lineamientos del Registro Nacional de Vehículos "
             "Robados y Recuperados, de Mandamientos Judiciales y de Personal de Seguridad Pública; recabar sus "
             "observaciones y enviarlas al SESNSP.", corresponsables=["SESNSP"],
             entregable="Observaciones enviadas al SESNSP")


def sini(a, n):
    a.acuerdo(n, "Sistema Informático Nacional Interoperable (SINI) como herramienta única de los registros de la CNPJ",
              "compromiso", ["Innovación tecnológica"],
              todas("Designar una persona enlace adscrita a la Unidad de Análisis de Información (o área equivalente) "
                    "para el seguimiento del SINI y mantener el intercambio de información con la AIC.",
                    "Oficio de designación de enlace", ["AIC"]))


def rnd(descripcion_extra=""):
    return todas("Participar en la estrategia de fortalecimiento del Registro Nacional de Detenciones: actualizar "
                 "usuarios, capacitar y concientizar a las personas agentes del Ministerio Público y detectar a quienes "
                 "no actualizan el registro." + descripcion_extra, "Reporte de acciones en el RND", ["SESNSP"])


def rnem():
    return k("Poner a consideración de fiscalías, CFIC e INEGI, en mesas de trabajo, la metodología del Registro "
             "Nacional de Eficiencia Ministerial y brindar acompañamiento técnico.", "SESNSP", ["CFIC"],
             entregable="Mesas de trabajo realizadas y metodología retroalimentada")


def amparo_quejas(a, n):
    a.acuerdo(n, "Nueva operación de los tribunales de amparo", "instruye", ["Reformas legislativas"],
              k("Recabar las denuncias o quejas presentadas ante el Tribunal de Disciplina Judicial por resoluciones "
                "contrarias a la ley, para darles seguimiento.", entregable="Registro de quejas y su seguimiento"),
              k("Compartir con las fiscalías de las entidades federativas un modelo de queja.", "FGR",
                entregable="Modelo de queja compartido"))


def difundir(descripcion, entregable="Oficio de envío a las instituciones integrantes", **kw):
    return k(descripcion, entregable=entregable, **kw)


# --------------------------------------------------------------------------------------------- sesiones

def zoc_2025_1():
    a = Acta("zoc_2025_1")
    a.acuerdo(1, "Sinergia por Querétaro: estrategia de coordinación interinstitucional para el combate al delito",
              "conocimiento", [], difundir("Compartir la estrategia «Sinergia por Querétaro» con las instituciones "
                                           "integrantes del órgano colegiado."))
    a.acuerdo(2, "Proyecto de reformas al Código Nacional de Procedimientos Penales", "aprueba",
              ["Reformas legislativas"], responsable="FECOR")
    a.acuerdo(3, "Propuesta de reforma para crear el tipo penal de reclutamiento relacionado con desaparición y trata",
              "conocimiento", ["Reformas legislativas", "Personas desaparecidas"],
              difundir("Compartir la propuesta de reforma con las instituciones integrantes y recopilar sus "
                       "observaciones y aportaciones.", "Observaciones recopiladas"))
    rcaf(a, 4, fecha=date(2025, 4, 30))
    senap(a, 5)
    instrumento_delitos(a, 6)
    a.acuerdo(7, "Asuntos generales: lineamientos de registros nacionales, SIB y representante de zona", "instruye",
              ["Estadística e incidencia"], lineamientos_registros(a, 7),
              k("Informar el estatus de las mesas de trabajo entre la FGR y Plataforma México (SSPC) para la "
                "implementación del Sistema de Identificación Biométrica (SIB).", corresponsables=["FGR"],
                entregable="Informe de estatus de las mesas de trabajo"))
    return a


def zc_2025_1():
    a = Acta("zc_2025_1")
    a.acuerdo(1, "Protocolo de investigación ministerial, policial y pericial de feminicidio y transfeminicidio",
              "conocimiento", ["Feminicidio", "Capacitación"],
              difundir("Compartir el protocolo de la FGJCDMX con las instituciones integrantes del órgano colegiado."),
              k("Coordinar los ejercicios de capacitación con las instituciones que lo soliciten.",
                corresponsables=["FGJCDMX"], entregable="Capacitaciones realizadas"))
    a.acuerdo(2, "Buenas prácticas en búsqueda de personas e identificación de personas fallecidas (FGJCDMX)",
              "compromiso", ["Personas desaparecidas", "Servicios forenses"],
              difundir("Compartir con las fiscalías de la Zona Centro el «Núcleo Mínimo de Información» y las fichas "
                       "de personas fallecidas no identificadas y de búsqueda de familia, para su análisis."),
              todas("Enviar análisis y aportaciones a los formatos para contar con formatos homologados.",
                    "Aportaciones enviadas a la ST"),
              k("Convocar un grupo de trabajo que genere la propuesta de homologación nacional de los formatos.",
                entregable="Propuesta de homologación nacional"),
              todas("Actualizar diariamente y fortalecer la base de datos Ante Mortem Post Mortem que administra la FGR.",
                    "Reporte de actualización AM/PM", ["FGR", "FEMDH"]))
    a.acuerdo(3, "Proyecto de reformas al Código Nacional de Procedimientos Penales", "aprueba",
              ["Reformas legislativas"],
              difundir("Compartir la iniciativa con las instituciones integrantes y solicitar sus propuestas para "
                       "enriquecerla.", "Propuestas recabadas"), responsable="FECOR")
    a.acuerdo(4, "Intercambio de información de bases de datos internas mediante sistemas seguros de consulta",
              "compromiso", ["Innovación tecnológica", "Servicios forenses"],
              todas("Impulsar la operación del Sistema de Consulta Interinstitucional de la Fiscalía de Puebla en los "
                    "términos del convenio suscrito.", "Sistema de consulta en operación", ["F-PUE"]),
              todas("Actualizar usuarios del Banco Nacional de Datos Forenses y ratificar o actualizar enlaces de la Red "
                    "de Inteligencia Criminal, SENAP, Registro Nacional del Delito de Tortura, Base Nacional de "
                    "Información Genética, RCAF y SINI.", "Oficio de usuarios y enlaces actualizados", ["FGR"]),
              k("Organizar mesas de trabajo para la interconexión e integración de información en los sistemas y "
                "registros nacionales.", corresponsables=["FGR"], entregable="Mesas de trabajo realizadas"))
    rcaf(a, 5, fecha=date(2025, 4, 30))
    senap(a, 6)
    instrumento_delitos(a, 7)
    a.acuerdo(8, "Asuntos generales: lineamientos de registros nacionales del SESNSP", "instruye",
              ["Estadística e incidencia"], lineamientos_registros(a, 8))
    return a


def znn_2025_1():
    a = Acta("znn_2025_1")
    a.acuerdo(1, "Propuestas de reformas legales para enfrentar la impunidad y la violencia (Sonora)", "aprueba",
              ["Reformas legislativas"],
              todas("Enviar a la ST propuestas para enriquecer el proyecto de reformas de Sonora.",
                    "Propuestas enviadas a la ST", ["F-SON"]), responsable="F-SON")
    a.acuerdo(2, "Proyecto de reformas al Código Nacional de Procedimientos Penales y a la Ley de Amparo", "aprueba",
              ["Reformas legislativas"],
              todas("Enviar a la ST propuestas para enriquecer el proyecto de reformas al CNPP y a la Ley de Amparo.",
                    "Propuestas enviadas a la ST", ["FECOR"]), responsable="FECOR")
    a.acuerdo(3, "Modelo de ciberseguridad para la protección de la información (Sonora)", "conocimiento",
              ["Innovación tecnológica"],
              difundir("Compartir el modelo de ciberseguridad con las instituciones integrantes del órgano colegiado."))
    a.acuerdo(4, "Plataforma de Colaboración Inmediata entre Fiscalías (Baja California)", "compromiso",
              ["Innovación tecnológica"],
              todas("Establecer la coordinación necesaria para replicar la Plataforma de Colaboración Inmediata "
                    "entre Fiscalías.", "Plataforma replicada en la institución", ["F-BC"]))
    a.acuerdo(5, "Identificación humana para la localización de personas desaparecidas (Zacatecas)", "compromiso",
              ["Personas desaparecidas", "Servicios forenses"],
              difundir("Compartir con las instituciones integrantes de la Conferencia las buenas prácticas de Zacatecas."),
              todas("Continuar el suministro de información a los registros nacionales que alimentan el Banco Nacional "
                    "de Datos Forenses y participar en la implementación de los módulos estatales que donará la FGR.",
                    "Reporte de suministro y módulo estatal implementado", ["FGR"]))
    senap(a, 6)
    rcaf(a, 7)
    instrumento_delitos(a, 8)
    a.acuerdo(9, "Asuntos generales: lineamientos de registros nacionales y representante de la Zona Noreste",
              "instruye", ["Estadística e incidencia"], lineamientos_registros(a, 9))
    return a


def zse_2025_1():
    a = Acta("zse_2025_1")
    a.acuerdo(1, "Propuestas de reformas a la Constitución, al CNPP y a la Ley de Amparo", "aprueba",
              ["Reformas legislativas"], responsable="FGR")
    rcaf(a, 2)
    senap(a, 3)
    instrumento_delitos(a, 4)
    a.acuerdo(5, "Asuntos generales: lineamientos de registros nacionales que presentará el SESNSP", "conocimiento",
              ["Estadística e incidencia"])
    return a


def cnpj_lii():
    a = Acta("cnpj_lii")
    a.acuerdo(1, "Sistema Estadístico Nacional de Procuración de Justicia: transmisión de variables de nivel 1",
              "compromiso", ["Estadística e incidencia"],
              todas("Concluir la transmisión y validación de los datos de las variables de nivel 1 a la plataforma "
                    "del SENAP.", "Variables de nivel 1 transmitidas y validadas", ["FGR"],
                    fecha=date(2025, 7, 31), plazo="En el mes de julio de 2025"),
              k("Realizar una Asamblea Plenaria extraordinaria para conocer los avances en la transmisión al SENAP.",
                entregable="Asamblea Plenaria extraordinaria realizada", nota=ST_SIN_SUJETO,
                fecha=date(2025, 8, 31), plazo="Agosto de 2025"))
    a.acuerdo(2, "Diagnóstico del fenómeno criminal", "compromiso", ["Estadística e incidencia"],
              k("Realizar un diagnóstico del fenómeno criminal con los tramos de responsabilidad de procuración e "
                "impartición de justicia, para validarlo en la Asamblea extraordinaria.", corresponsables=["FGR"],
                entregable="Diagnóstico del fenómeno criminal", nota=ST_SIN_SUJETO))
    a.acuerdo(3, "Justicia alternativa: estrategia para la reparación del daño", "compromiso", [],
              k("Inscribir en el orden del día de la Asamblea extraordinaria el desarrollo de una estrategia para "
                "promover la justicia alternativa.", entregable="Orden del día con el tema inscrito",
                nota=ST_SIN_SUJETO))
    a.acuerdo(4, "Actualización del instrumento de registro, clasificación y reporte de delitos y víctimas",
              "conocimiento", ["Estadística e incidencia"],
              todas("Continuar la adecuación de procesos y sistemas y remitir la información con los nuevos criterios "
                    "(fecha exacta y municipio).", "Información remitida con los nuevos criterios", ["SESNSP"]))
    return a


def cnpj_liii():
    a = Acta("cnpj_liii")
    a.acuerdo(1, "Implementación nacional del Registro Criminal de Armas de Fuego como primer módulo del SINI",
              "aprueba", ["Innovación tecnológica"],
              todas("Implementar y operar el RCAF a través de la Unidad de Análisis de Información (o área "
                    "equivalente), mantener la ingesta de información con la AIC, credencializar usuarios y "
                    "retroalimentar la herramienta.", "Reporte de implementación del RCAF", ["AIC", "CFIC"]))
    a.acuerdo(2, "Actualización de la metodología de recopilación de datos de homicidio doloso", "aprueba",
              ["Estadística e incidencia"],
              todas("Implementar la metodología de recopilación de datos de homicidio doloso para garantizar la "
                    "completitud de los reportes diarios.", "Reporte de implementación de la metodología", ["SESNSP"]))
    senap(a, 3)
    a.acuerdo(4, "Asuntos generales: convenio con la Secretaría de las Mujeres", "instruye",
              ["Violencia contra las mujeres"],
              k("Remitir a las instituciones integrantes el proyecto de convenio con la Secretaría de las Mujeres y "
                "recabar sus observaciones para la versión final que se someterá al Pleno.",
                entregable="Versión final del convenio con observaciones"))
    return a


def zc_2025_2():
    a = Acta("zc_2025_2")
    a.acuerdo(1, "Lineamientos para la exhumación de cadáveres o restos humanos no identificados o no reclamados (Morelos)",
              "instruye", ["Servicios forenses", "Personas desaparecidas"],
              difundir("Compartir los lineamientos de Morelos con el resto de las zonas."),
              k("Analizar los lineamientos y elaborar un proyecto de instrumento normativo nacional para la exhumación "
                "homologada (Grupo Nacional de Servicios Periciales).", corresponsables=["CFPF"],
                entregable="Proyecto de instrumento normativo",
                nota="El acta lo encarga al Grupo Nacional de Servicios Periciales de la Conferencia, que no está en "
                     "el catálogo; se asignó a la ST con el CFPF como corresponsable. Confirmar."))
    a.acuerdo(2, "Reforma al Código Penal de Morelos contra la extorsión", "conocimiento",
              ["Extorsión", "Reformas legislativas"],
              difundir("Compartir la reforma de Morelos con las personas integrantes de la Conferencia y con la "
                       "Consejería Jurídica del Ejecutivo Federal."))
    a.acuerdo(3, "Proyecto de Ley General para Prevenir, Investigar y Sancionar los Delitos en materia de Extorsión",
              "compromiso", ["Extorsión", "Reformas legislativas"],
              todas("Analizar el anteproyecto y enviar propuestas a la ST.", "Propuestas enviadas a la ST",
                    fecha=date(2025, 10, 4), plazo="No mayor a ocho días"),
              k("Remitir las propuestas a la Consejería Jurídica del Ejecutivo Federal.",
                entregable="Oficio de remisión a la Consejería Jurídica", nota=ST_SIN_SUJETO))
    a.acuerdo(4, "Nueva operación de los tribunales de amparo", "conocimiento", ["Reformas legislativas"])
    a.acuerdo(5, "Reformas legales recientes en materia de seguridad", "compromiso", ["Reformas legislativas"],
              k("Dar seguimiento a la solicitud a la SSPC para que informe el proceso de implementación y aclare la "
                "intervención en juicio de quienes generan productos de inteligencia.",
                entregable="Respuesta de la SSPC", nota=SEGUIMIENTO))
    sini(a, 6)
    senap(a, 7)
    a.acuerdo(8, "Acuerdos de la LI Sesión Ordinaria del Consejo Nacional de Seguridad Pública", "compromiso",
              ["Estadística e incidencia"],
              todas("Informar periódicamente al Sistema Nacional de Seguridad Pública, a través de la ST, los avances "
                    "en el cumplimiento de los acuerdos de la LI Sesión del CNSP.", "Informe periódico de avances",
                    ["SESNSP"]),
              rnem())
    a.acuerdo(9, "Asuntos generales: fortalecimiento del Registro Nacional de Detenciones", "compromiso",
              ["Estadística e incidencia"], rnd())
    return a


def zse_2025_2():
    a = Acta("zse_2025_2")
    a.acuerdo(1, "Iniciativa de Ley General contra la extorsión: coordinación con autoridades federales",
              "compromiso", ["Extorsión", "Reformas legislativas"])
    a.acuerdo(2, "Nueva operación de los tribunales de amparo", "conocimiento", ["Reformas legislativas"])
    a.acuerdo(3, "Reformas legales recientes en materia de seguridad y recursos para las fiscalías", "compromiso",
              ["Reformas legislativas", "Presupuesto"],
              k("Facilitar una reunión de trabajo con la persona titular del SESNSP y, en su caso, con el Secretario "
                "de Seguridad y Protección Ciudadana, para exponer las necesidades de las fiscalías.", "SESNSP",
                entregable="Reunión de trabajo realizada"),
              k("Dar seguimiento a la solicitud de etiquetar al menos el 40% del FASP y de otros fondos federales para "
                "las instituciones de procuración de justicia, y a la aclaración sobre productos de inteligencia en "
                "juicio.", corresponsables=["SESNSP"], entregable="Respuesta de la SSPC y el SESNSP",
                nota=SEGUIMIENTO))
    sini(a, 4)
    a.acuerdo(5, "Acuerdos de la LI Sesión Ordinaria del Consejo Nacional de Seguridad Pública", "instruye",
              ["Estadística e incidencia"],
              k("Realizar mesas periódicas con el SESNSP y el CFIC para dar seguimiento a los acuerdos del CNSP y "
                "alinear los registros nacionales con los aprobados por la CNPJ.", corresponsables=["SESNSP", "CFIC"],
                entregable="Primera mesa realizada y minutas", fecha=date(2025, 10, 28),
                plazo="Primera reunión el 28 de octubre de 2025"),
              rnem(),
              k("Mantener informadas a las personas integrantes de la Conferencia sobre los resultados de los trabajos "
                "con el SESNSP.", entregable="Informes a las instituciones integrantes"))
    senap(a, 6)
    a.acuerdo(7, "Asuntos generales: fortalecimiento del Registro Nacional de Detenciones", "compromiso",
              ["Estadística e incidencia"], rnd())
    return a


def znn_2025_2():
    a = Acta("znn_2025_2")
    a.acuerdo(1, "Coordinación nacional para el combate integral a la extorsión", "compromiso",
              ["Extorsión", "Reformas legislativas"],
              k("Remitir a la Consejería Jurídica, a la SSPC y al Senado las observaciones a la minuta de Ley General "
                "contra la extorsión y las propuestas de Zacatecas y Nuevo León.", corresponsables=["F-ZAC", "F-NL"],
                entregable="Oficios de remisión"),
              todas("Fortalecer la coordinación con los Centros de Comando y Control C4 y C5 para investigar y "
                    "perseguir la extorsión.", "Reporte de coordinación con C4/C5"))
    amparo_quejas(a, 2)
    a.acuerdo(3, "Reformas legales recientes en materia de seguridad", "instruye", ["Reformas legislativas"],
              k("Convocar un grupo de trabajo con la Subsecretaría de Inteligencia e Investigación Policial de la SSPC "
                "para la atención de solicitudes y el uso de productos de inteligencia en el proceso penal.",
                entregable="Grupo de trabajo instalado"))
    sini(a, 4)
    senap(a, 5)
    a.acuerdo(6, "Acuerdos de la LI Sesión Ordinaria del Consejo Nacional de Seguridad Pública", "compromiso",
              ["Estadística e incidencia", "Presupuesto"],
              rnem(),
              k("Analizar las limitaciones de la Ley de Disciplina Financiera para cumplir los acuerdos del CNSP y las "
                "nuevas leyes, y proponer una solución.", "SESNSP", entregable="Propuesta de solución"))
    a.acuerdo(7, "Asuntos generales: Ley de Justicia Penal para Adolescentes y Registro Nacional de Detenciones",
              "compromiso", ["Reformas legislativas", "Estadística e incidencia"],
              k("Integrar las propuestas de la sesión al proyecto de reforma a la Ley Nacional del Sistema Integral de "
                "Justicia Penal para Adolescentes y ponerlo a consideración de las instituciones integrantes.",
                corresponsables=["F-SON"], entregable="Proyecto integrado y enviado"),
              rnd())
    return a


def zoc_2025_2():
    a = Acta("zoc_2025_2")
    a.acuerdo(1, "Coordinación nacional para el combate integral a la extorsión", "compromiso",
              ["Extorsión", "Reformas legislativas"],
              todas("Enviar a la ST propuestas para fortalecer el dictamen de Ley General en materia de extorsión y "
                    "reglas procesales para el CNPP.", "Propuestas enviadas a la ST"),
              k("Remitir las propuestas a la Consejería Jurídica, a la SSPC y al Senado de la República.",
                entregable="Oficios de remisión"))
    a.acuerdo(2, "Casos de éxito en mecanismos alternativos de solución de controversias penales (Guanajuato)",
              "conocimiento", [],
              difundir("Compartir con las personas integrantes de la Conferencia las buenas prácticas de Guanajuato."))
    amparo_quejas(a, 3)
    a.acuerdo(4, "Reformas legales recientes en materia de seguridad", "conocimiento", ["Reformas legislativas"])
    sini(a, 5)
    senap(a, 6)
    a.acuerdo(7, "Acuerdos de la LI Sesión Ordinaria del Consejo Nacional de Seguridad Pública", "compromiso",
              ["Estadística e incidencia", "Presupuesto"],
              rnem(),
              k("Analizar las limitaciones de la Ley de Disciplina Financiera y coordinar con la SHCP una solución que "
                "habilite de forma excepcional el capítulo 1000.", "SESNSP", entregable="Propuesta de solución"),
              k("Dar seguimiento a la solicitud de etiquetar al menos el 40% del FASP y de otros fondos federales para "
                "las instituciones de procuración de justicia.", corresponsables=["SESNSP"],
                entregable="Respuesta de la SSPC", nota=SEGUIMIENTO))
    a.acuerdo(8, "Asuntos generales: fortalecimiento del Registro Nacional de Detenciones", "compromiso",
              ["Estadística e incidencia"], rnd())
    return a


# ------------------------------------------------------------------------------------- datos de reunión

SESIONES = {
    # clave: (órgano, número, numeral, fecha, sede, nombre, función, observaciones)
    "zoc_2025_1": ("ZOC", 20251, "I", date(2025, 3, 14), "", "Primera Sesión Ordinaria 2025 de la Zona Occidente",
                   zoc_2025_1, "Se designó representante de la Zona Occidente al Fiscal General de Nayarit."),
    "zc_2025_1": ("ZC", 20251, "I", date(2025, 3, 21), "", "Primera Sesión Ordinaria 2025 de la Zona Centro",
                  zc_2025_1, ""),
    "znn_2025_1": ("ZNN", 20251, "I", date(2025, 5, 23), "",
                   "Primera Sesión Ordinaria 2025 de las Zonas Noreste y Noroeste", znn_2025_1,
                   "Se designó representante de la Zona Noreste al Fiscal General de Tamaulipas."),
    "zse_2025_1": ("ZSE", 20251, "I", date(2025, 5, 30), "", "Primera Sesión Ordinaria 2025 de la Zona Sureste",
                   zse_2025_1, ""),
    "cnpj_lii": ("CNPJ", 52, "LII", date(2025, 7, 4), "", "LII Asamblea Plenaria", cnpj_lii, ""),
    "zc_2025_2": ("ZC", 20252, "II", date(2025, 9, 26), "", "Segunda Sesión Ordinaria 2025 de la Zona Centro",
                  zc_2025_2, ""),
    "zse_2025_2": ("ZSE", 20252, "II", date(2025, 10, 24), "Tuxtla Gutiérrez, Chiapas",
                   "Segunda Sesión Ordinaria 2025 de la Zona Sureste", zse_2025_2, ""),
    "znn_2025_2": ("ZNN", 20252, "II", date(2025, 10, 31), "Durango, Durango",
                   "Segunda Sesión Ordinaria 2025 de las Zonas Noreste y Noroeste", znn_2025_2, ""),
    "zoc_2025_2": ("ZOC", 20252, "II", date(2025, 11, 7), "Manzanillo, Colima",
                   "Segunda Sesión Ordinaria 2025 de la Zona Occidente", zoc_2025_2, ""),
    "cnpj_liii": ("CNPJ", 53, "LIII", date(2025, 12, 5), "", "LIII Asamblea Plenaria", cnpj_liii, ""),
}


def acta(clave):
    """Devuelve REUNION, ACUERDOS, INFERIDOS y GRUPOS_ENTREGA de una sesión, en el formato de ``cargar_acta``."""
    organo, numero, numeral, fecha, sede, nombre, funcion, obs = SESIONES[clave]
    a = funcion()
    pleno = organo == "CNPJ"
    reunion = {
        "organo": ORGANOS[organo], "numero": numero, "numeral": numeral, "anio": 2025, "tipo": "ordinaria",
        "fecha": fecha, "sede": sede, "nombre": nombre + " de la Conferencia Nacional de Procuración de Justicia",
        "observaciones": " ".join(x for x in [
            "Fuente: https://www.fgr.org.mx/swb/CNPJ/Acuerdos.", "" if sede else "El acta no indica la sede.",
            "Entregas: las 32 fiscalías y procuradurías estatales." if pleno else "", obs] if x),
    }
    grupos = {"zona": [] if pleno else GRUPOS[organo]}
    if pleno:  # en el Pleno, "cada institución" = las 32 estatales
        for acuerdo in a.acuerdos:
            for c in acuerdo["compromisos"]:
                if c["entregas"] == "zona":
                    c["entregas"] = "estatales"
    return reunion, a.acuerdos, a.inferidos, grupos
