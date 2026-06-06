"""
SERVIÇOS: Módulo 'ClienteService'
-------------------------------------------------------------------------
Este arquivo gerencia todas as operações de negócio ligadas aos Clientes.
É responsável por armazenar a lista de clientes em memória, realizar 
cadastros com validações e fazer buscas eficientes por CPF.
"""
from modelos.cliente import Cliente

class ClienteService:
    def __init__(self):
        # Lista em memória que armazenará todos os objetos do tipo Cliente
        self.__clientes = []

    def cadastrar_cliente(self, nome, cpf, telefone, endereco):
        """
        Cria um novo objeto Cliente e adiciona à lista.
        Antes de salvar, verifica se já existe alguém cadastrado com o mesmo CPF.
        """
        # Remove formatações para comparar apenas os números do CPF
        cpf_limpo = str(cpf).replace(".", "").replace("-", "").strip()
        
        # Verifica duplicidade
        if self.buscar_por_cpf(cpf_limpo) is not None:
            raise ValueError("Erro: Já existe um cliente cadastrado com este CPF.")
        
        # Instancia o novo modelo de cliente (o próprio modelo já valida os dados no construtor)
        novo_cliente = Cliente(nome, cpf_limpo, telefone, endereco)
        self.__clientes.append(novo_cliente)
        print(f"\nCliente '{nome}' cadastrado com sucesso!")

    def listar_clientes(self):
        """
        Retorna a lista completa de clientes cadastrados.
        """
        return self.__clientes

    def buscar_por_cpf(self, cpf):
        """
        Procura na lista e retorna o objeto Cliente que possui o CPF informado.
        Caso não encontre, retorna None.
        """
        cpf_limpo = str(cpf).replace(".", "").replace("-", "").strip()
        for cliente in self.__clientes:
            if cliente.cpf == cpf_limpo:
                return cliente
        return None