"""
UTILITÁRIOS: Módulo 'Menu'
-------------------------------------------------------------------------
Este arquivo desenha a interface do utilizador no terminal (console).
É responsável por renderizar as opções do menu principal e garantir que
o sistema capture e compreenda a opção escolhida pelo utilizador.
"""
from util.formatador import Formatador

class Menu:

    @staticmethod
    def exibir_menu_principal():
        """
        Exibe na tela as opções principais de gerenciamento do sistema FastDelivery Express.
        """
        print(Formatador.criar_cabecalho("FastDelivery Express - Menu Principal"))
        print("1. Cadastrar Cliente")
        print("2. Listar Clientes")
        print("3. Buscar Cliente por CPF")
        print("4. Cadastrar Entregador")
        print("5. Criar Novo Pedido")
        print("6. Listar Todos os Pedidos")
        print("7. Atualizar Status de um Pedido")
        print("0. Sair do Sistema")
        print("=" * 50)
        
        # Recolhe e retorna a opção digitada pelo utilizador
        opcao = input("Selecione a opção desejada: ").strip()
        return opcao

    @staticmethod
    def aguardar_enter():
        """
        Faz uma pausa no terminal para que o utilizador consiga ler o resultado 
        de uma operação antes de limpar o ecrã ou voltar ao menu principal.
        """
        print("\n" + "-" * 50)
        input("Pressione ENTER para continuar...")