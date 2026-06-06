"""
MODELO: Subclasse 'Cliente'
-------------------------------------------------------------------------
Este arquivo define a entidade Cliente, que HERDA as características de Pessoa.
Aplica o ENCAPSULAMENTO com atributos estritamente privados para os dados mínimos 
exigidos: Nome, CPF, Telefone e Endereço.
Utiliza métodos @property para validação de regras de negócio (como o formato do CPF).
"""


from modelos.pessoa import Pessoa
class Cliente(Pessoa):
    def __init__(self, nome, cpf, telefone, endereco):
        super().__init__(nome)
        
        self.cpf = cpf
        self.telefone = telefone
        self.endereco = endereco

    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, novo_cpf):
        cpf_limpo = str(novo_cpf).replace(".", "").replace("-", "").strip()
        
        if len(cpf_limpo) == 11 and cpf_limpo.isdigit():
            self.__cpf = cpf_limpo
        else:
            raise ValueError("Erro: CPF inválido! Deve conter exatamente 11 dígitos numéricos.")

    @property
    def telefone(self):
        return self.__telefone

    @telefone.setter
    def telefone(self, novo_telefone):
        if str(novo_telefone).strip() == "":
            raise ValueError("Erro: O telefone não pode ser vazio.")
        self.__telefone = novo_telefone

    @property
    def endereco(self):
        return self.__endereco

    @endereco.setter
    def endereco(self, novo_endereco):
        if str(novo_endereco).strip() == "":
            raise ValueError("Erro: O endereço não pode ser vazio.")
        self.__endereco = novo_endereco