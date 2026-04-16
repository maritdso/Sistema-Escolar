from professor import Professor
from funcionario import Funcionario
from aluno import Aluno

def main():
    aluno1 = Aluno("joao Silva", 20, "123.456.789-10", "Rua A, 123", "+55 21 981345345", "20233001")
    aluno2 = Aluno("Maria Souza", 19, "987.654.321-09", "Rua B, 456", "+55 21 987654321", "20233002")
    professor1 = Professor("Dr. Carlos Mendes", 45, "555.666.777-88", "Rua C, 789", "+55 21 999999999", "Matemitica")
    professor2 = Professor("Prof. Ana Costa", 38, "444.555.666-77", "Rua E, 202", "+55 21 777777777", "Fisica")
    funcionario1 = Funcionario("Ana Oliveira", 30, "111.222.333-44", "Rua D, 101", "+55 21 888888888", "Secretaria")
    funcionario2 = Funcionario("Carlos Santos", 25, "333.444.555-66", "Rua F, 303", "+55 21 666666666", "Porteiro")
    
    print('        Detalhes do Aluno: ')
    print(aluno1.mostrar_detalhes())
    print('\n ---------------------- ')
    print('        Detalhes do segundo Aluno: ')
    print(aluno2.mostrar_detalhes())
    print('        Detalhes do Professor: ')
    print(professor1.mostrar_detalhes())
    print('\n ---------------------- ')
    print('        Detalhes do segundo Professor: ')
    print(professor2.mostrar_detalhes())
    print('\n ---------------------- ')
    print('        Detalhes do Funcionario: ')
    print(funcionario1.mostrar_detalhes())
    print('\n ---------------------- ')
    print('        Detalhes do segundo Funcionario: ')
    print(funcionario2.mostrar_detalhes())

if __name__ == "__main__":
    main()