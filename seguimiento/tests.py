from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"}})
class SinLigasAdminDjangoTests(TestCase):
    def test_paginas_sin_liga_a_la_administracion_de_django(self):
        from seguimiento.models import Acuerdo, Compromiso, Institucion, Organo, Reunion
        st = Institucion.objects.create(siglas="ST", nombre="Secretaría")
        r = Reunion.objects.create(organo=Organo.objects.create(siglas="O", nombre="O"), numero=1, numeral="I", nombre="R")
        a = Acuerdo.objects.create(reunion=r, clave="O/I/01/2026", numero=1, titulo="t", texto="t", naturaleza="instruye")
        Compromiso.objects.create(acuerdo=a, descripcion="d", responsable=st, responsable_validado=False)
        self.client.force_login(User.objects.create_superuser("jefe", "", "Vieja-Clave-1173"))
        for nombre in ("tablero", "admin_panel", "admin_usuarios", "admin_validar", "admin_exportar", "catalogos"):
            with self.subTest(nombre):
                resp = self.client.get(reverse(f"seguimiento:{nombre}"))
                self.assertEqual(resp.status_code, 200)
                self.assertNotContains(resp, 'href="/admin/')
        self.assertContains(self.client.get(reverse("seguimiento:tablero")), reverse("seguimiento:admin_validar"))

    def test_administracion_de_django_desactivada(self):
        self.client.force_login(User.objects.create_superuser("jefe", "", "Vieja-Clave-1173"))
        for ruta in ("/admin/", "/admin/login/", "/admin/auth/user/"):
            self.assertEqual(self.client.get(ruta).status_code, 404, ruta)


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"}})
class BusquedaPorEtiquetasTests(TestCase):
    def setUp(self):
        from seguimiento.models import Acuerdo, Compromiso, Institucion, Organo, Reunion, Tema
        st = Institucion.objects.create(siglas="ST", nombre="Secretaría")
        r = Reunion.objects.create(organo=Organo.objects.create(siglas="O", nombre="O"), numero=1, numeral="I", nombre="R")
        self.forense, self.desap, self.vacio = (Tema.objects.create(nombre=n) for n in ("Forense", "Desaparecidas", "Sin uso"))

        def acuerdo(n, titulo, *temas):
            a = Acuerdo.objects.create(reunion=r, clave=f"O/I/{n:02d}/2026", numero=n, titulo=titulo, texto=titulo,
                                       naturaleza="instruye")
            a.temas.set(temas)
            Compromiso.objects.create(acuerdo=a, descripcion=f"Capacitar {titulo}", responsable=st)
            return a
        self.a1 = acuerdo(1, "Banco forense", self.forense, self.desap)
        self.a2 = acuerdo(2, "Peritos", self.forense)
        self.a3 = acuerdo(3, "Busqueda", self.desap)
        self.client.force_login(User.objects.create_user("u", password="Vieja-Clave-1173"))

    def buscar(self, **params):
        return self.client.get(reverse("seguimiento:buscar"), params)

    def claves(self, resp, seccion="acuerdos"):
        s = next((s for s in resp.context["secciones"] if s["clave"] == seccion), None)
        return sorted(o.clave if seccion == "acuerdos" else o.acuerdo.clave for o in (s["items"] if s else []))

    def test_formulario_muestra_solo_etiquetas_en_uso(self):
        r = self.buscar()
        self.assertContains(r, 'name="tema"', count=2)
        self.assertNotContains(r, "Sin uso")

    def test_solo_etiqueta_sin_texto(self):
        r = self.buscar(tema=self.forense.pk)
        self.assertEqual(self.claves(r), ["O/I/01/2026", "O/I/02/2026"])
        self.assertEqual([s["clave"] for s in r.context["secciones"]], ["acuerdos"])

    def test_varias_etiquetas_exigen_todas(self):
        self.assertEqual(self.claves(self.buscar(tema=[self.forense.pk, self.desap.pk])), ["O/I/01/2026"])

    def test_texto_y_etiqueta(self):
        r = self.buscar(q="capacitar", tema=self.desap.pk)
        self.assertEqual(self.claves(r, "compromisos"), ["O/I/01/2026", "O/I/03/2026"])

    def test_etiqueta_invalida_se_ignora(self):
        r = self.buscar(tema="abc")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.context["secciones"], [])

    def test_etiquetas_de_resultados_enlazan_a_su_busqueda(self):
        self.assertContains(self.buscar(q="peritos"), f'href="?tema={self.forense.pk}"')
