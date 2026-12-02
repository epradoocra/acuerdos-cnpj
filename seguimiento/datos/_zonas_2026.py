"""Piezas comunes de las actas de las sesiones regionales de 2026 (mismo formato que zc_2026_1)."""
from .liv_2026 import C

ST_SIN_SUJETO = "El acuerdo instruye la acción sin nombrar responsable; se asignó a la ST como coordinadora."
ST_COORDINA = ("La obligación recae en las instituciones de la Zona (explícito); se asignó a la ST la coordinación "
               "del seguimiento.")
SIN_PLAZO = "Sin plazo en el acta"


def difusion(numero, titulo, temas, texto, tema_corto, presenta=None, presenta_nota=""):
    """Toma de conocimiento: quien presentó comparte la documentación y la ST la difunde."""
    compromisos, inferidos = [], {}
    if presenta:
        compromisos.append(C("1", f"Compartir la documentación técnica de {tema_corto} a través de la Secretaría "
                                  "Técnica.", presenta, plazo=SIN_PLAZO,
                             entregable="Documentación técnica enviada a la ST"))
        if presenta_nota:
            inferidos[(numero, "1")] = presenta_nota
    inciso = str(len(compromisos) + 1)
    compromisos.append(C(inciso, f"Compartir y difundir {tema_corto} con las instituciones integrantes del órgano "
                                 "colegiado.", "ST-CNPJ", plazo=SIN_PLAZO,
                         entregable="Oficio de difusión a las instituciones de la Zona"))
    return {"numero": numero, "titulo": titulo, "naturaleza": "conocimiento", "temas": temas,
            "responsable": "ST-CNPJ", "texto": texto, "compromisos": compromisos}, inferidos


def phi(numero, texto, zona_txt):
    nota = ST_COORDINA + f" Una entrega por cada institución de {zona_txt}."
    acuerdo = {
        "numero": numero, "titulo": "Actualización del Protocolo Homologado de Investigación y fortalecimiento de "
                                    "las Fiscalías en búsqueda e investigación de personas desaparecidas",
        "naturaleza": "compromiso", "temas": ["Personas desaparecidas", "Capacitación"], "responsable": "ST-CNPJ",
        "texto": texto,
        "compromisos": [
            C("1", "Dar continuidad al proceso de actualización del Protocolo Homologado de Investigación.",
              "ST-CNPJ", plazo=SIN_PLAZO, entregable="Versión actualizada del PHI"),
            C("2", "Impulsar el fortalecimiento de la fiscalía en materia de búsqueda e investigación de personas "
                   "desaparecidas.", "ST-CNPJ", plazo=SIN_PLAZO,
              entregable="Reporte de acciones de fortalecimiento", entregas="zona"),
            C("3", "Realizar acciones de capacitación y certificación en materia de búsqueda e investigación de "
                   "personas desaparecidas.", "ST-CNPJ", plazo=SIN_PLAZO,
              entregable="Reporte de personas capacitadas y certificadas", entregas="zona"),
        ],
    }
    inferidos = {(numero, "1"): ST_SIN_SUJETO + " El acta dice 'las instituciones integrantes acuerdan'.",
                 (numero, "2"): nota,
                 (numero, "3"): "'Se realizarán acciones de capacitación y certificación' sin sujeto; se asignó "
                                "a la ST." + nota[len(ST_COORDINA):]}
    return acuerdo, inferidos


def forense(numero, texto, zona_txt, nota_extra=""):
    nota = ST_COORDINA + f" AIC y CFIC acompañan (explícito). Una entrega por cada institución de {zona_txt}." + nota_extra
    acuerdo = {
        "numero": numero,
        "titulo": "Diagnóstico de capacidades forenses (Banco Nacional de Datos Forenses y Registros Nacionales Forenses)",
        "naturaleza": "compromiso", "temas": ["Servicios forenses", "Personas desaparecidas"], "responsable": "ST-CNPJ",
        "texto": texto,
        "compromisos": [
            C("1", "Designar a las personas servidoras públicas que fungirán como usuarios institucionales y concluir "
                   "su credencialización y acceso a la plataforma del Banco Nacional de Datos Forenses.",
              "ST-CNPJ", ["AIC", "CFIC"], plazo=SIN_PLAZO,
              entregable="Oficio de designación de usuarios del BNDF y credenciales emitidas", entregas="zona"),
            C("2", "Designar enlaces institucionales responsables de la captura, validación y actualización permanente "
                   "de los Registros Nacionales Forenses, y mantener actualizada la información.",
              "ST-CNPJ", ["AIC", "CFIC"], plazo=SIN_PLAZO,
              entregable="Oficio de designación de enlaces de los Registros Nacionales Forenses", entregas="zona"),
            C("3", "Continuar con la recopilación, validación y entrega de información para consolidar el Diagnóstico "
                   "Nacional de Capacidades Forenses a través del SICAF.",
              "ST-CNPJ", ["AIC", "CFIC"], plazo=SIN_PLAZO,
              entregable="Información validada y entregada en el SICAF", entregas="zona"),
        ],
    }
    return acuerdo, {(numero, i): nota for i in ("1", "2", "3")}


def designacion(numero, titulo, texto, responsable):
    """La designación surte efecto en la sesión: no genera compromisos (el acuerdo queda cumplido)."""
    return {"numero": numero, "titulo": titulo, "naturaleza": "aprueba", "temas": [], "responsable": responsable,
            "texto": texto, "compromisos": []}, {}


def armar(*piezas):
    acuerdos, inferidos = [], {}
    for acuerdo, inf in piezas:
        acuerdos.append(acuerdo)
        inferidos.update(inf)
    return acuerdos, inferidos


TEXTO_PHI = (
    "Las instituciones integrantes acuerdan dar continuidad al proceso de actualización del Protocolo Homologado de "
    "Investigación, así como impulsar el fortalecimiento de las Fiscalías en materia de Búsqueda e Investigación de "
    "Personas Desaparecidas, a fin de garantizar la aplicación uniforme de criterios, técnicas y estándares de "
    "investigación. Asimismo, se realizarán acciones de capacitación y certificación, en la materia.")

TEXTO_FORENSE = (
    "Las y los integrantes de las Zonas Noreste y Noroeste de la Conferencia refrendamos nuestro compromiso con la "
    "Estrategia Nacional de Búsqueda de Personas, fortaleciendo la coordinación e intercambio de información entre "
    "instituciones de procuración de justicia. En consecuencia, acordamos: 1. Designar a las personas servidoras "
    "públicas que fungirán como usuarios institucionales para concluir su credencialización y acceso a la plataforma "
    "del Banco Nacional de Datos Forenses. 2. Integrar y mantener actualizada la información, además, designar enlaces "
    "institucionales responsables de la captura, validación y actualización permanente de los Registros Nacionales "
    "Forenses. 3. Continuar a la recopilación, validación y entrega de información, mediante enlaces institucionales, "
    "para consolidar el Diagnóstico Nacional de Capacidades Forenses a través del Sistema Integral de Capacidades "
    "Forenses (SICAF). La Fiscalía General de la República, a través de la Agencia de Investigación Criminal y el "
    "Centro Federal de Inteligencia Criminal, brindará acompañamiento técnico para la implementación de estos "
    "compromisos, en coordinación con las Fiscalías y Procuradurías estatales.")

COMPARTIR_ST = ("Instruimos a la Secretaría Técnica de la Conferencia que comparta y difunda esta experiencia con las "
                "instituciones integrantes del órgano colegiado, para su conocimiento.")
