"""
SERVIÇOS: Módulo 'EntregaService'
-------------------------------------------------------------------------
Este arquivo atua como uma fábrica (Factory Pattern simplificado) para as entregas.
Sua função é receber a opção escolhida pelo utilizador e a distância,
e devolver o objeto de entrega correto (Comum, Expressa ou Premium).
"""
from modelos.entrega import EntregaComum, EntregaExpressa, EntregaPremium

class EntregaService:
    
    @staticmethod
    def criar_entrega(tipo_opcao, distancia):
        """
        Recebe um texto ou número identificando o tipo e a distância,
        e instancia a classe de entrega correta aplicando o polimorfismo.
        """
        try:
            distancia_float = float(distancia)
            if distancia_float <= 0:
                raise ValueError("A distância deve ser maior que zero.")
        except ValueError:
            raise ValueError("Erro: Distância informada de forma inválida.")

        # Estrutura de decisão para instanciar a classe correspondente
        if tipo_opcao == "1":
            return EntregaComum(distancia_float)
        elif tipo_opcao == "2":
            return EntregaExpressa(distancia_float)
        elif tipo_opcao == "3":
            return EntregaPremium(distancia_float)
        else:
            raise ValueError("Erro: Tipo de entrega selecionado é inválido.")