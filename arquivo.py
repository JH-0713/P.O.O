class Pessoa:
    def __init__(self,nome,data_nacimento,codigo,trabalhando = False,estudando = True,salario = 0):
        self.nome = nome
        self.data_nacimento = data_nacimento
        self.codigo = codigo
        self.trabalhando = trabalhando
        self.estudando = estudando
        self.salario = salario

    def apresentar(self):
