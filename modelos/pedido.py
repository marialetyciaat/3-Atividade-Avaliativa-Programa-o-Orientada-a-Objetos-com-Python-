"""
MODELO: Classe 'Pedido'
-------------------------------------------------------------------------
Este arquivo funciona como o agregador central do modelo de negócios do sistema.
Um Pedido associa de forma organizada: um Código único, um objeto Cliente, o Peso, 
a Distância e o Objeto de Entrega selecionado.
Também gerencia o ciclo de vida do Status do pedido (Em preparação, Saiu para entrega, etc.).
"""

class Pedido:
    def __init__(self, codigo, cliente, peso, distancia, tipo_entrega):
        self.__codigo = codigo
        self.__cliente = cliente  # Aqui recebemos um objeto da classe Cliente
        self.__peso = peso
        self.__distancia = distancia
        self.__tipo_entrega = tipo_entrega  # Aqui recebemos um objeto de Entrega (Comum, Expressa ou Premium)
        self.__status = "Em preparação"  # Status inicial padrão

    @property
    def codigo(self):
        return self.__codigo

    @property
    def cliente(self):
        return self.__cliente

    @property
    def peso(self):
        return self.__peso

    @property
    def distancia(self):
        return self.__distancia

    @property
    def tipo_entrega(self):
        return self.__tipo_entrega

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, novo_status):
        status_validos = ["Em preparação", "Saiu para entrega", "Entregue", "Cancelado"]
        
        if novo_status in status_validos:
            self.__status = novo_status
        else:
            raise ValueError(f"Status inválido! Use um destes: {status_validos}")


    def obter_valor_frete(self):
        return self.__tipo_entrega.calcular_frete()