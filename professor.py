from pessoa import Pessoa

class Professor(Pessoa):
    def __init__(self, nome, idade, cpf, endereco, telefone, disciplina,):
        super().__init__(nome, idade, cpf, endereco, telefone)
        self.disciplina = disciplina
        
    def mostrar_detalhes(self):
        detalhes_pessoa = super().mostrar_detalhes()
        return f''' 
        {detalhes_pessoa}
        Disciplina: {self.disciplina}
    '''