from django.test import TestCase
from django.contrib.auth.models import User
from .models import Producto, Pedido

class CinnarollsTests(TestCase):

    def setUp(self):
        # Creamos un usuario de prueba
        self.user = User.objects.create_user(username='testuser', password='password')
        # Creamos un producto de prueba
        self.producto = Producto.objects.create(
            nombre='Rollos Clasico', 
            categoria='clasicos', 
            precio=2500, 
            disponible=True
        )

    def test_producto_creation(self):
        """Verifica que el producto se cree correctamente"""
        self.assertEqual(self.producto.nombre, 'Rollos Clasico')
        self.assertEqual(self.producto.precio, 2500)

    def test_pedido_creation(self):
        """Verifica la creación de un pedido"""
        pedido = Pedido.objects.create(
            usuario=self.user,
            metodo_pago='efectivo',
            subtotal=2500,
            total=2500
        )
        self.assertEqual(pedido.usuario.username, 'testuser')
        self.assertEqual(pedido.total, 2500)

    def test_menu_view(self):
        """Verifica que la página del menú cargue correctamente"""
        response = self.client.get('/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rollos Clasico')