"""
 Módulo 'Validador'
-------------------------------------------------------------------------
Este arquivo centraliza as funções de validação de dados do sistema.
A sua função é garantir a integridade dos dados inseridos pelo utilizador
antes que estes sejam transformados em objetos ou guardados nas listas.
"""

class Validador:
    
    @staticmethod
    def validar_cpf(cpf):
        """
        Garante que o CPF inserido contém apenas números e tem exatamente 11 dígitos.
        Remove pontos e traços automaticamente antes de validar.
        """
        cpf_limpo = str(cpf).replace(".", "").replace("-", "").strip()
        return len(cpf_limpo) == 11 and cpf_limpo.isdigit()

    @staticmethod
    def validar_numero_positivo(valor):
        """
        Verifica se um determinado valor (como peso ou distância) é um número
        válido e se é maior do que zero.
        """
        try:
            numero = float(valor)
            return numero > 0
        except ValueError:
            return False

    @staticmethod
    def campo_preenchido(texto):
        """
        Verifica se o utilizador escreveu algo válido ou se apenas pressionou 
        Enter deixando o campo em branco ou cheio de espaços.
        """
        return bool(str(texto).strip())