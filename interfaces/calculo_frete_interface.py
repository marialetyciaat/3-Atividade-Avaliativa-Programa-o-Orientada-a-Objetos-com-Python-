"""
INTERFACES: Módulo 'CalculoFreteInterface'
-------------------------------------------------------------------------
Este arquivo define o contrato (Classe Abstrata) para o cálculo de frete.
ATENÇÃO: Ele é totalmente isolado e NÃO pode importar nada de outras pastas
do projeto para evitar erros de importação circular.
"""
from abc import ABC, abstractmethod

class CalculoFreteInterface(ABC):

    @abstractmethod
    def calcular_frete(self):
        """
        Método abstrato que será obrigatoriamente sobrescrito pelas subclasses
        para calcular o valor final do frete com base na distância.
        """
        pass