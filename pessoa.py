# É uma classe abstract, ou seja, não pode ser instânciada(clonada)
# É uma superclass(Herança)

class Pessoa:
    def __init__(self, nome, idade, cpf, endereco, telefone): # Método construtor
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.endereco = endereco
        self.telefone = telefone
        
    def mostrar_detalhes(self):
        return f'''
        nome: {self.nome}
        idade: {self.idade}
        CPF: {self.cpf}
        Endereco: {self.endereco}
        Telefone: {self.telefone}
    
    ''' 