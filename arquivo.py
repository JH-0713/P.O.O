class Pessoa:
    # Class quase igual a uma Biblioteca
    def __init__(self,nome,data_nacimento,codigo,trabalhando = False,estudando = True,salario = 0):
        # __init__ uma função de criação
        # self acessa variaveis dentro da Classe e as cria tambem
        self.nome = nome
        self.data_nacimento = data_nacimento
        self.codigo = codigo
        self.trabalhando = trabalhando
        self.estudando = estudando
        self.salario = salario

    def apresentar(self):
        # Função criada para apresentar as Variaveis
        print('-' * 30)
        print(f'Nome: {self.nome}')
        print(f'Data de Nacimento: {self.data_nacimento}')
        print(f'Codigo: {self.codigo}')
        print(f'Trabalhando: {self.trabalhando}')
        print(f'Estudando: {self.estudando}')
        print(f'Salario: {self.salario}')
        # Este Print cria uma linha com exatamente 20 traçinhos
        print('-' * 30)

    def trabalhar(self):
        # Verificação se a pessoa esta Trabalhando
        if self.trabalhando == True:
            # Se estiver Continue
            self.salario = 1500
            print(f'{self.nome} Já esta Trabalhando')
        else:
            # Se não ela DEVE trabalhar agora
            self.trabalhando = True
            print(f'{self.nome} Ira Trabalhar')

    def estudadar(self):
        # Verificação se a pessoa esta Estudado
        if self.estudando == True and self.trabalhando == True:
            # Se tiver um caso em que a Pessoa estiver Trabalhando e Estudando
            # Seu salario aumenta
            print(f'{self.nome} teve um Aumentado de Sálario')
            self.salario += 250
        elif self.estudando == True:
            # Se estiver Continue
            print(f'{self.nome} Já esta Estudado')
        else:
            # Se não ela DEVE estudar agora
            self.estudando = True
            print(f'{self.nome} Ira Estudadar')

# Definindo valores das Variaveis na Função __init__
# !Atenção¡ siga a ordem dos selfs se nao seguir pode inverter os valores nas variaveis

# PS: caso queira especificar o valor na variavel apenas defina com o nome da respectiva variavel
# EX: nome=JOAO

p1 = Pessoa('Joao Hélio','07/11/2008','36')

p2 = Pessoa('Takase','24/01/2087','000',True,True)

p3 = Pessoa(codigo='666' ,nome='Geraldo Mal',data_nacimento='66/66/6666',estudando=False,trabalhando=False)# Definindo de formas diferentes e de ordems diferentes


print('-' * 30)
# Fazendo a Verificação de Trabalho e Estudo
p1.estudadar()
p1.trabalhar()
print('-' * 30)
p2.estudadar()
p2.trabalhar()
print('-' * 30)
p3.estudadar()
p3.trabalhar()

# Apresentado Com as alterações de salario
p1.apresentar()
p2.apresentar()
p3.apresentar()