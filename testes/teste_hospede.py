import os
import tempfile
import unittest
from dados.entidadeDAO import EntidadeDAO
from dados.persistence_exception import PersistenceException
from modelo.hospede import Hospede


class TesteHospedes(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.arquivo_teste = os.path.join(self.temp_dir.name, "hospedes_teste.txt")
        self.dao = EntidadeDAO(Hospede, self.arquivo_teste)

        self.h1 = Hospede(1, "Ana", "11111111111", 25)
        self.h2 = Hospede(2, "Bruno", "22222222222", 30)
        self.dao.salvar(self.h1)
        self.dao.salvar(self.h2)

    def tearDown(self):
        self.temp_dir.cleanup()

    # --- SALVAR ---
    def test_salvar_id_nao_existente_deve_inserir(self):
        h3 = Hospede(3, "Carla", "33333333333", 22)
        self.dao.salvar(h3)

        encontrado = self.dao.buscar(3)
        self.assertEqual(encontrado, h3)
        self.assertEqual(encontrado.nome, "Carla")
        self.assertIn(h3, self.dao.entidades)

    def test_salvar_id_existente_deve_lancar_excecao_e_nao_inserir(self):
        duplicado = Hospede(1, "Ana Duplicada", "99999999999", 40)
        quantidade_antes = len(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.salvar(duplicado)

        self.assertEqual(len(self.dao.entidades), quantidade_antes)
        self.assertEqual(self.dao.buscar(1).nome, "Ana")

    # --- ATUALIZAR ---
    def test_atualizar_id_nao_existente_deve_lancar_excecao_e_nao_alterar(self):
        inexistente = Hospede(99, "Fantasma", "00000000000", 50)
        itens_antes = set(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.atualizar(inexistente)

        self.assertEqual(self.dao.entidades, itens_antes)

    def test_atualizar_id_existente_deve_alterar(self):
        h1_atualizado = Hospede(1, "Ana Maria", "11111111111", 26)
        self.dao.atualizar(h1_atualizado)

        encontrado = self.dao.buscar(1)
        self.assertEqual(encontrado.nome, "Ana Maria")
        self.assertEqual(encontrado.idade, 26)

    # --- APAGAR ---
    def test_apagar_id_nao_existente_deve_lancar_excecao_e_nao_alterar(self):
        itens_antes = set(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.apagar(99)

        self.assertEqual(self.dao.entidades, itens_antes)

    def test_apagar_id_existente_deve_remover_e_retornar_entidade(self):
        removido = self.dao.apagar(2)

        self.assertEqual(removido, self.h2)
        self.assertNotIn(self.h2, self.dao.entidades)
        with self.assertRaises(PersistenceException):
            self.dao.buscar(2)

    # --- BUSCAR ---
    def test_buscar_id_nao_existente_deve_lancar_excecao(self):
        with self.assertRaises(PersistenceException):
            self.dao.buscar(99)

    def test_buscar_id_existente_deve_retornar_entidade_esperada(self):
        resultado = self.dao.buscar(1)
        self.assertEqual(resultado, self.h1)
        self.assertEqual(resultado.nome, "Ana")


if __name__ == "__main__":
    unittest.main()