import unittest

import pandas as pd

from dashboard_utils import COLUNAS, carregar_dados, limites_slider


class SliderRangeTests(unittest.TestCase):
    def test_single_slider_value_returns_valid_fixed_range(self):
        self.assertEqual(limites_slider([1]), (1, 1))

    def test_empty_slider_values_are_safe(self):
        self.assertIsNone(limites_slider([]))

    def test_equal_slider_values_are_not_inverted(self):
        self.assertEqual(limites_slider([7, 7, 7]), (7, 7))

    def test_multiple_slider_values_preserve_range(self):
        self.assertEqual(limites_slider([1, 4, 10]), (1, 10))

    def test_zero_order_count_is_not_allowed_as_minimum(self):
        self.assertEqual(limites_slider([0]), (1, 1))


class DataLoadingTests(unittest.TestCase):
    def test_loads_treated_csv_from_bytes(self):
        valores = {
            coluna: ["2024-01-01" if coluna == "order_purchase_timestamp" else "1"]
            for coluna in COLUNAS
        }
        conteudo = pd.DataFrame(valores).to_csv(index=False).encode("utf-8")

        dados = carregar_dados(conteudo)

        self.assertEqual(list(dados.columns), COLUNAS)
        self.assertEqual(len(dados), 1)

    def test_rejects_uploaded_csv_missing_required_columns(self):
        with self.assertRaisesRegex(ValueError, "Colunas não encontradas"):
            carregar_dados(b"order_id\n1\n")

    def test_loads_official_csv_from_repository(self):
        dados = carregar_dados("dados/base_analitica.csv")

        self.assertEqual(dados.shape, (110197, len(COLUNAS)))


if __name__ == "__main__":
    unittest.main()
