# Projeto Prático: Sistema de Cadastro de Alunos
# Descrição: Sistema que gerencia o cadastro de alunos utilizando uma classe Aluno. 
# Os alunos serão armazenados em uma lista para manipulação, como adição, visualização e busca.

class Aluno:
    def __init__ (self, nome, idade, matricula):
        self.nome = nome
        self.idade = idade
        self.matricula = matricula
    
    def __str__(self): #metodo especial para exibir o objeto
        return f"Nome: {self.nome}, Idade: {self.idade}, Matricula: {self.matricula}"


class SistemaCadastro():

    def __init__(self):
        self.alunos = []
    
    def matricular_aluno(self):
        nome = input("Digite o nome do aluno: ")
        idade = input("Digite a idade do aluno: ")
        matricula = input("Digite número de matricula: ")

        aluno = Aluno(nome, idade, matricula)

        self.alunos.append(aluno)
        print("=== O aluno foi matriculado com sucesso ===")

    def exibir_alunos(self):
        if not self.alunos:
            print("Nenhum aluno foi encontrado...")

        else:
            for aluno in self.alunos:
                print(aluno)

    def buscar_aluno(self):
        matricula = input("Digite o número da matricula: ")
            
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                print("=== Aluno encontrado ===")
                print(aluno)
                return
            
        print("Aluno não encontrado...")

    def deletar_aluno(self):
        matricula = input("Digite o número de matricula do aluno: ")

        for aluno in self.alunos:
            if aluno.matricula == matricula:
                print(aluno)
                self.alunos.remove(aluno)
                print("O aluno foi removido com sucesso")
                return
        print("Matricula não encontrada...")
        

    def menu(self):
        while True:
            print("=== Menu Sistema de Cadastro ===")
            print("1. Cadastrar Alunos")
            print("2. Exibir Alunos")
            print("3. Buscar Aluno")
            print("4. Deletar Aluno")
            print("5. Sair do Sistema")

            opcao = input("Selecione uma opção: ")

            if opcao == "1":
                self.matricular_aluno()
            elif opcao == "2":
                self.exibir_alunos()
            elif opcao == "3":
                self.buscar_aluno()
            elif opcao == "4":
                self.deletar_aluno()
            elif opcao == "5":
                print("Encerrando o sistema...")
                break
            else:
                print("Opção invalida! Escolha entre 1 a 5")

if __name__ == "__main__":
    sistema = SistemaCadastro()

    sistema.menu()