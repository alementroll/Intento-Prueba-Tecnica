from rest_framework.test import APITestCase
from .models import Categoria, Producto

class ProductoAPITests(APITestCase):
    def test_crear_producto_valido(self):
        categoria = Categoria.objects.create(nombre="bebestibles")
        datos = {
            "nombre": "jugo",
            "descripcion":"un jugo para beber",
            "precio": "1500.0",
            "stock": 3,
            "categoria":categoria.id,
        }
        respuesta = self.client.post("/api/productos/", datos, format="json")
        self.assertEqual(respuesta.status_code,201)
        self.assertEqual(Producto.objects.count(),1)

    def test_rechazar_producto_negativo(self):
        categoria = Categoria.objects.create(nombre="bebestibles")
        datos = {
            "nombre": "jugo",
            "descripcion":"un jugo para beber",
            "precio": "-1500.0",
            "stock": 3,
            "categoria":categoria.id,
        }
        respuesta = self.client.post("/api/productos/", datos, format="json")
        self.assertEqual(respuesta.status_code,400)
        self.assertIn("precio", respuesta.data)
        self.assertEqual(Producto.objects.count(),0)
