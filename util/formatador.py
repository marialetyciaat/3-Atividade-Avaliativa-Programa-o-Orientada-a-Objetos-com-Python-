"""
UTILITÁRIOS: Módulo 'Formatador'
-------------------------------------------------------------------------
Este arquivo é responsável pela formatação visual dos dados do sistema.
Centraliza funções que transformam dados puros em textos fáceis de ler
no terminal (como formatar valores em Euros/Moeda ou aplicar máscaras em CPFs).
"""

class Formatador:

    @staticmethod
    def formatar_moeda(valor):
        """
        Transforma um número decimal num texto formatado como moeda (Ex: 10.5 -> R$ 10,50).
        """
        try:
            return f"R$ {float(valor):.2f}".replace(".", ",")
        except (ValueError, TypeError):
            return "R$ 0,00"

    @staticmethod
    def formatar_cpf(cpf):
        """
        Coloca a máscara padrão de CPF (000.000.000-00) num texto que contenha 11 números.
        """
        cpf_limpo = str(cpf).replace(".", "").replace("-", "").strip()
        if len(cpf_limpo) == 11 and cpf_limpo.isdigit():
            return f"{cpf_limpo[:3]}.{cpf_limpo[3:6]}.{cpf_limpo[6:9]}-{cpf_limpo[9:]}"
        return cpf # Retorna o texto original caso não consiga formatar

    @staticmethod
    def criar_cabecalho(titulo):
        """
        Gera uma moldura visual bonita em texto para destacar os títulos dos menus no terminal.
        """
        linha = "=" * 50
        return f"\n{linha}\n{str(titulo).upper().center(50)}\n{linha}"