"""
MODELO: Superclasse 'Pessoa
-------------------------------------------------------------------------
Este arquivo define a classe base (pai) do sistema.
Sua principal função é aplicar o conceito de REUTILIZAÇÃO DE CÓDIGO e HERANÇA.
Aqui centralizamos o atributo comum 'nome' de forma PRIVADA (Encapsulamento),
disponibilizando seu acesso seguro através de @property (Getters e Setters).
"""


class Pessoa:
    def __init__(self, nome):
        self.__nome = nome


    @property
    def nome(self):
        return self.__nome

    # --- SETTER ---
    @nome.setter
    def nome(self, novo_nome):
    
        
        if str(novo_nome).strip() == "":
            raise ValueError("Erro: O nome não pode ser vazio.")
        
        self.__nome = novo_nome