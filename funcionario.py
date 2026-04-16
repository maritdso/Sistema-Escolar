from pessoa import Pessoa


class Funcionario(Pessoa):
    def __init__(self, nome, idade, cpf, endereco, telefone, Cargo,):
        super().__init__(nome, idade, cpf, endereco, telefone)
        self.Cargo = Cargo
        
    def mostrar_detalhes(self):
        detalhes_pessoa = super().mostrar_detalhes()
        return f''' 
        {detalhes_pessoa}
        Cargo: {self.Cargo}
    '''