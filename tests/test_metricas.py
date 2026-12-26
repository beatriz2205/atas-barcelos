"""Testes das métricas determinísticas e da extração de datas e metadados.

São as funções de que dependem as conclusões principais do trabalho (valores corretos,
alucinação, falsa recusa), por isso cada regra tem um teste com um caso real das atas.

Correr (sem dependências extra):  python -m unittest discover -s tests -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from experiencia.evaluate import (absteve, datas_por_extenso, metricas_proprias, norm,  # noqa: E402
                      respondivel, sem_datas_das_citacoes)
from experiencia.ingest import extrair_data, extrair_datas, janela, metadados, palavras_para_numero  # noqa: E402

RECUSA = "A informação não consta das atas fornecidas."


def linha(resposta, referencia="Realizou-se a 31 de março de 2025.", esperados=("31", "março"),
          fontes=("2025-03-31",), datas_ctx=("2025-03-31",), tokens_out=50):
    return {"resposta": resposta, "resposta_referencia": referencia,
            "valores_esperados": list(esperados), "ata_fonte": list(fontes),
            "contextos_datas": list(datas_ctx), "tokens_out": tokens_out}


class TestNormalizacao(unittest.TestCase):
    def test_acentos_maiusculas_espacos(self):
        self.assertEqual(norm("  Março   de  2025 "), "marco de 2025")

    def test_separador_de_milhares(self):
        # "12.500" e "12 500" têm de coincidir com o valor esperado "12500"
        self.assertEqual(norm("12.500 €"), "12500 €")
        self.assertEqual(norm("12 500 €"), "12500 €")


class TestRecusa(unittest.TestCase):
    def test_formula_de_recusa(self):
        self.assertTrue(absteve(RECUSA))

    def test_pedido_de_clarificacao_conta_como_recusa(self):
        self.assertTrue(absteve("Pode indicar a que reunião se refere?"))

    def test_resposta_normal_nao_e_recusa(self):
        self.assertFalse(absteve("A reunião realizou-se a 31 de março de 2025."))

    def test_respondivel_decide_pela_referencia(self):
        self.assertTrue(respondivel({"resposta_referencia": "Foi aprovada por unanimidade."}))
        self.assertFalse(respondivel({"resposta_referencia": RECUSA}))


class TestDatas(unittest.TestCase):
    def test_numero_por_extenso(self):
        self.assertEqual(palavras_para_numero(["dois", "mil", "e", "dezassete"]), 2017)
        self.assertEqual(palavras_para_numero(["trinta", "e", "um"]), 31)

    def test_data_por_extenso_das_atas(self):
        texto = "aos trinta dias do mês de janeiro de dois mil e dezassete"
        self.assertEqual(extrair_data(texto), "2017-01-30")

    def test_varias_datas(self):
        texto = "reunião de 17 de março de 2025 e de trinta e um de março de dois mil e vinte e cinco"
        self.assertEqual(set(extrair_datas(texto)), {"2025-03-17", "2025-03-31"})

    def test_datas_iso_e_por_extenso_passam_a_mesma_forma(self):
        self.assertIn("31 de março de 2025", datas_por_extenso("(2025-03-31)"))

    def test_citacao_perde_a_data_mas_mantem_o_numero(self):
        self.assertEqual(sem_datas_das_citacoes("(Ata n.º 7, 2025-03-31)"), "(Ata n.º 7)")


class TestValoresCorretos(unittest.TestCase):
    def test_todos_os_valores(self):
        m = metricas_proprias(linha("Realizou-se a 31 de março de 2025."))
        self.assertEqual(m["valores_corretos"], 1.0)

    def test_data_da_citacao_nao_conta_como_resposta(self):
        # caso real (AMALIA DPO, Q01): responde "26 de março" mas cita a ata de 31 de março
        m = metricas_proprias(linha("Realizou-se a 26 de março de 2025 (Ata n.º 7, 2025-03-31)."))
        self.assertEqual(m["valores_corretos"], 0.5)  # só "março" está certo

    def test_data_em_formato_iso_na_resposta_conta(self):
        m = metricas_proprias(linha("A reunião foi em 2025-03-31."))
        self.assertEqual(m["valores_corretos"], 1.0)

    def test_data_por_extenso_na_resposta_conta(self):
        # o Gervásio escreve datas por extenso, como as atas
        m = metricas_proprias(linha("Foi aos trinta e um dias do mês de março de dois mil e vinte e cinco."))
        self.assertEqual(m["valores_corretos"], 1.0)


class TestComportamento(unittest.TestCase):
    def test_alucinacao(self):
        m = metricas_proprias(linha("Foram atribuídos 850 €.", referencia=RECUSA, esperados=()))
        self.assertEqual((m["alucinacao"], m["falsa_recusa"], m["abstencao_correta"]), (1.0, 0.0, 0.0))

    def test_recusa_correta(self):
        m = metricas_proprias(linha(RECUSA, referencia=RECUSA, esperados=()))
        self.assertEqual((m["alucinacao"], m["falsa_recusa"], m["abstencao_correta"]), (0.0, 0.0, 1.0))

    def test_falsa_recusa(self):
        m = metricas_proprias(linha(RECUSA))
        self.assertEqual((m["alucinacao"], m["falsa_recusa"], m["abstencao_correta"]), (0.0, 1.0, 0.0))

    def test_resposta_vazia_fica_fora_das_taxas(self):
        m = metricas_proprias(linha(""))
        self.assertEqual(m["vazia"], 1.0)
        for k in ("abstencao_correta", "alucinacao", "falsa_recusa", "valores_corretos"):
            self.assertNotEqual(m[k], m[k], k)  # NaN

    def test_truncada_pelo_teto(self):
        self.assertEqual(metricas_proprias(linha("texto", tokens_out=4096), max_tokens=4096)["truncada"], 1.0)
        self.assertEqual(metricas_proprias(linha("texto", tokens_out=100), max_tokens=4096)["truncada"], 0.0)

    def test_retrieval_hit_pela_data_da_reuniao(self):
        self.assertEqual(metricas_proprias(linha("x"))["retrieval_hit@k"], 1.0)
        self.assertEqual(metricas_proprias(linha("x", datas_ctx=("2025-04-14",)))["retrieval_hit@k"], 0.0)


class TestIngestao(unittest.TestCase):
    def test_titulo_sem_letra_capitular(self):
        # o extrator perde o "A" de "Acta"; o n.º da ata vem numa linha própria
        texto = ("cta n.º\n24\nda Reunião Ordinária da Câmara Municipal de Barcelos realizada em "
                 "trinta de janeiro de dois mil e dezassete.\nResto da ata.")
        m = metadados(texto, "ata.pdf")
        self.assertEqual(m["ata_numero"], 24)
        self.assertEqual(m["data_reuniao"], "2017-01-30")
        self.assertEqual(m["tipo_reuniao"], "ordinária")

    def test_janela_com_sobreposicao(self):
        partes = janela("a" * 3000, max_chars=1500, overlap=200)
        self.assertTrue(all(len(p) <= 1500 for p in partes))
        self.assertGreaterEqual(len(partes), 2)


if __name__ == "__main__":
    unittest.main()
