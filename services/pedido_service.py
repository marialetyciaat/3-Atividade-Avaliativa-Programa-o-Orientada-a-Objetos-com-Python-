"""
SERVIÇOS: Módulo 'PedidoService'
-------------------------------------------------------------------------
Este arquivo gerencia o ciclo de vida e o armazenamento dos Pedidos.
Controla a geração automática de códigos identificadores, a listagem 
geral e as atualizações de status de entrega do sistema.
"""
from modelos.pedido import Pedido

class PedidoService:
    def __init__(self):
        # Lista em memória que armazenará todos os objetos do tipo Pedido
        self.__pedidos = []
        # Contador interno para gerar códigos sequenciais automáticos (ex: 1, 2, 3...)
        self.__proximo_codigo = 1

    def criar_pedido(self, cliente_objeto, peso, distancia, tipo_entrega_objeto):
        """
        Cria um novo pedido associando o cliente e o tipo de entrega configurado.
        """
        try:
            peso_float = float(peso)
            distancia_float = float(distancia)
        except ValueError:
            raise ValueError("Erro: Peso ou distância contêm valores numéricos inválidos.")

        # Cria o pedido passando o código gerado automaticamente
        novo_pedido = Pedido(self.__proximo_codigo, cliente_objeto, peso_float, distancia_float, tipo_entrega_objeto)
        
        self.__pedidos.append(novo_pedido)
        self.__proximo_codigo += 1 # Incrementa para o próximo pedido ter um ID diferente
        
        print(f"\nPedido N° {novo_pedido.codigo} criado com sucesso para o cliente {cliente_objeto.nome}!")
        return novo_pedido

    def listar_pedidos(self):
        """
        Retorna todos os pedidos guardados no sistema.
        """
        return self.__pedidos

    def buscar_por_codigo(self, codigo):
        """
        Busca um pedido na lista pelo seu número identificador (ID).
        """
        try:
            codigo_int = int(codigo)
        except ValueError:
            return None

        for pedido in self.__pedidos:
            if pedido.codigo == codigo_int:
                return pedido
        return None

    def atualizar_status(self, codigo, novo_status):
        """
        Localiza o pedido pelo código e tenta alterar o seu status.
        As validações de strings permitidas ocorrem dentro do Setter do próprio modelo Pedido.
        """
        pedido = self.buscar_por_codigo(codigo)
        if pedido is None:
            raise ValueError(f"Erro: Nenhum pedido encontrado com o código {codigo}.")
        
        # O próprio setter da classe Pedido vai validar se o texto enviado é permitido
        pedido.status = novo_status
        print(f"\nStatus do pedido N° {codigo} atualizado para: '{novo_status}'")