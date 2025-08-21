class NomeVetor:
    def __init__(self, nome):
        self.nome = nome
        self.vetor = []

    def inserir_caracteres(self):
        for letra in self.nome:
            self.vetor.append(letra)
        print("Vetor após inserção:", self.vetor)

    def imprimir_vetor(self):
        print("Vetor atual:", self.vetor)

    def pesquisar_caracteres(self, lista_caracteres):
        for char in lista_caracteres:
            if char in self.vetor:
                print(f"Caractere '{char}' encontrado no vetor.")
            else:
                print(f"Caractere '{char}' não encontrado no vetor.")

    def remover_inicio(self):
        if self.vetor:
            removido = self.vetor.pop(0)
            print(f"Removido do início: {removido}")

    def remover_meio(self):
        if len(self.vetor) > 1:
            meio = len(self.vetor) // 2
            removido = self.vetor.pop(meio)
            print(f"Removido do meio: {removido}")

    def remover_fim(self):
        if self.vetor:
            removido = self.vetor.pop(-1)
            print(f"Removido do final: {removido}")


nome_usuario = input("Digite seu primeiro nome: ")


nv = NomeVetor(nome_usuario)


nv.inserir_caracteres()


nv.imprimir_vetor()


nv.pesquisar_caracteres([nome_usuario[0], nome_usuario[-1], nome_usuario[1]])


nv.remover_inicio()
nv.remover_meio()
nv.remover_fim()


nv.imprimir_vetor()
