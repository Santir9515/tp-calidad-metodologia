import unittest

from descuento import calcular_descuento


class TestDescuento(unittest.TestCase):
    def test_vip_con_cupon(self):
        self.assertAlmostEqual(calcular_descuento(2000, True, 10, True), 1500.0)

    def test_no_vip_sin_cupon(self):
        self.assertAlmostEqual(calcular_descuento(2000, False, 1, False), 1900.0)

    def test_monto_bajo(self):
        self.assertAlmostEqual(calcular_descuento(500, False, 1, False), 500.0)
