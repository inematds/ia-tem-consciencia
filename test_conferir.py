import unittest
from conferir import INDICADORES, LEITURAS, conferir


class ConferidorTest(unittest.TestCase):
    def test_lista_completa_e_sem_veredito(self):
        resultado = conferir("Sinto saudade", "relato")
        self.assertEqual(len({codigo for codigo, _ in INDICADORES}), 14)
        for codigo, _ in INDICADORES:
            self.assertIn(f"{codigo} | A verificar", resultado)
        self.assertIn("nem sua ausência", resultado)

    def test_encaminhamento_depende_do_tipo(self):
        trecho = "A IA parece triste"
        for tipo, (_, checagem) in LEITURAS.items():
            with self.subTest(tipo=tipo):
                self.assertIn(checagem, conferir(trecho, tipo))

    def test_nao_reimprime_conversa(self):
        self.assertNotIn("SEGREDO123", conferir("SEGREDO123", "relato"))

    def test_vazio(self):
        with self.assertRaises(ValueError):
            conferir(" \n ", "relato")


if __name__ == "__main__":
    unittest.main()
