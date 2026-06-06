"""
MODELO: Subclasse 'Entregador'
-------------------------------------------------------------------------
Este arquivo define a entidade Entregador, que também HERDA as características de Pessoa.
Responsável por gerenciar os dados privados e protegidos do profissional de entrega,
garantindo o preenchimento obrigatório dos campos: Nome, Veículo e CNH.
"""

from modelos.pessoa import Pessoa

class Entregador(Pessoa):
    def __init__(self, nome, veiculo, cnh):
        super().__init__(nome)
        
        self.veiculo = veiculo
        self.cnh = cnh

    @property
    def veiculo(self):
        return self.__veiculo

    @veiculo.setter
    def veiculo(self, novo_veiculo):
        if str(novo_veiculo).strip() == "":
            raise ValueError("Erro: O veículo não pode ser vazio.")
        self.__veiculo = novo_veiculo

    @property
    def cnh(self):
        return self.__cnh

    @cnh.setter
    def cnh(self, nova_cnh):
        if str(nova_cnh).strip() == "":
            raise ValueError("Erro: A CNH não pode ser vazia.")
        self.__cnh = nova_cnh