import os
import unittest
from dados.entidadeDAO import EntidadeDAO
from dados.persistence_exception import PersistenceException
from modelo.quarto import Quarto


class TestQuarto(unittest.TestCase):
    def setUp(self):
        self.arquivo = "teste_quartos.txt"
        if os.path.exists(self.arquivo):
            os.remove(self.arquivo)

        self.dao = EntidadeDAO(Quarto, self.arquivo)

        self.q1 = Quarto(1, 101, "Solteiro", 120.0, False)
        self.q2 = Quarto(2, 102, "Casal", 200.0, True)
        self.dao.salvar(self.q1)
        self.dao.salvar(self.q2)

    def tearDown(self):
        if os.path.exists(self.arquivo):
            os.remove(self.arquivo)

    # SALVAR
    def test_salvar_novo(self):
        q3 = Quarto(3, 103, "Luxo", 350.0, False)
        self.dao.salvar(q3)

        achou = self.dao.buscar(3)
        self.assertEqual(achou.tipo, "Luxo")
        self.assertEqual(achou.preco, 350.0)

    def test_salvar_id_repetido(self):
        q_repetido = Quarto(1, 999, "Duplicado", 500.0, False)
        qtd_antes = len(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.salvar(q_repetido)

        self.assertEqual(len(self.dao.entidades), qtd_antes)
        self.assertEqual(self.dao.buscar(1).tipo, "Solteiro")

    # ATUALIZAR
    def test_atualizar_nao_existe(self):
        q_fake = Quarto(99, 999, "Inexistente", 100.0, False)
        antes = set(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.atualizar(q_fake)

        self.assertEqual(self.dao.entidades, antes)

    def test_atualizar_existe(self):
        q1_novo = Quarto(1, 101, "Solteiro Premium", 150.0, True)
        self.dao.atualizar(q1_novo)

        achou = self.dao.buscar(1)
        self.assertEqual(achou.tipo, "Solteiro Premium")
        self.assertEqual(achou.preco, 150.0)
        self.assertTrue(achou.ocupado)

    # APAGAR
    def test_apagar_nao_existe(self):
        antes = set(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.apagar(99)

        self.assertEqual(self.dao.entidades, antes)

    def test_apagar_existe(self):
        removido = self.dao.apagar(2)

        self.assertEqual(removido, self.q2)
        with self.assertRaises(PersistenceException):
            self.dao.buscar(2)

    # BUSCAR
    def test_buscar_nao_existe(self):
        with self.assertRaises(PersistenceException):
            self.dao.buscar(99)

    def test_buscar_existe(self):
        achou = self.dao.buscar(1)
        self.assertEqual(achou, self.q1)
        self.assertEqual(achou.numero, 101)


if __name__ == "__main__":
    unittest.main()