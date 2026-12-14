import unittest

from consulta import executar


class RankingTest(unittest.TestCase):
    def test_amostra_contem_tres_campanhas(self):
        self.assertEqual(len(executar()), 3)

    def test_calçados_sobe_e_moda_feminina_cai_ao_ordenar_por_lucro(self):
        r = {row["categoria"]: row for row in executar()}
        self.assertEqual((r["Moda Feminina"]["rank_receita"], r["Moda Feminina"]["rank_lucro"]), (1, 2))
        self.assertEqual((r["Calçados"]["rank_receita"], r["Calçados"]["rank_lucro"]), (2, 1))

    def test_moda_masculina_mantem_prejuizo_da_captura(self):
        self.assertEqual(executar()[2]["lucro_total_mi"], -2)
