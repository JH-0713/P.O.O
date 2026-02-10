from random import randint

class Funcionario:

    def __init__(self, nome, codigo_id, funcao, salario=0, trabalhando=True, hora_extra=False, presenca=True,
                 faltas_trabalho=0, carga_horaria=6):
        self.nome = nome
        self.codigo_id = codigo_id
        self.funcao = funcao
        self.salario = salario
        self.trabalhando = trabalhando
        self.carga_horaria = carga_horaria
        self.presenca = presenca
        self.hora_extra = hora_extra
        self.faltas_trabalho = faltas_trabalho

    def apresentar(self):
        print('-' * 30)
        print(f'Nome: {self.nome}')
        print(f'ID: {self.codigo_id}')
        print(f'Função: {self.funcao}')
        print(f'Sálario: {self.salario}')
        print(f'Trabalhando: {self.trabalhando}')
        print(f'Carga Horária: {self.carga_horaria}')
        print(f'Horas Extras: {self.hora_extra}')
        print(f'Presença no Trabalho: {self.presenca}')
        print(f'Faltas no Trabalho: {self.faltas_trabalho}')
        print('-' * 30)

    def trabalhar(self):
        if self.presenca == True:
            if self.trabalhando == True:
                print('Já está trabalhado')
                print('-' * 30)
                self.salario += 1620
            else:
                print('Vai Trabalhar')
                print('-' * 30)
                self.trabalhando = True
        else:
            print('Falta no Trabalho!')
            print('')
            self.faltas_trabalho += 1
            self.trabalhando = False
            self.presenca = False

    def sequencia_faltas(self):
        if not self.trabalhando == True:
            if self.faltas_trabalho >= 5:
                print('Demitido...')
                print('-' * 30)
                self.salario = 0
                self.trabalhando = False
                self.funcao = 'Desenpregado'
            else:
                print('Falta no Trabalho!')
                print('-' * 30)
                self.trabalhando = False
                self.presenca = False
        else:
            print('Trabalhando...')
            print('-' * 30)
            self.presenca = True

    def horario_trabalho(self):
        if self.trabalhando == True and self.presenca == True:
            status_trabalhando = randint(0, 1)
            self.carga_horaria += status_trabalhando
            if self.carga_horaria == 6:
                print('Fim do Expediente...')
                print('-' * 30)
                self.trabalhando = False
            elif self.carga_horaria > 6:
                print('Hora Extra!!')
                print('')
                self.trabalhando = True
                self.hora_extra = True
                self.salario += 135
                print('Aumento do Sálario')
                print('-' * 30)

        elif not self.presenca == True and self.trabalhando == True:
            self.presenca = True
            status_trabalhando = randint(0, 1)
            self.carga_horaria += status_trabalhando
            if self.carga_horaria == 6:
                print('Fim do Expediente...')
                print('-' * 30)
                self.trabalhando = False
            elif self.carga_horaria > 6:
                print('Hora Extra!!')
                print('')
                self.trabalhando = True
                self.hora_extra = True
                self.salario += 135
                print('Aumento do Sálario')
                print('-' * 30)

        else:
            print('Faltou no Trabalho')
            print('-' * 30)
            self.trabalhando = False
            self.faltas_trabalho += 1


def demonstracao(dem1):
    print('-' * 30)
    dem1.trabalhar()
    dem1.sequencia_faltas()
    dem1.horario_trabalho()
    dem1.apresentar()
    print('-' * 173)
    print('#' * 173)
    print('-' * 173)


f1 = Funcionario('John', '1', 'Enpacotador')
f2 = Funcionario('Geraldo Mal', '2', 'Encorporador', faltas_trabalho=6)
f3 = Funcionario('Jeraldo Bem', '3', 'Padre')

demonstracao(f1)
demonstracao(f2)
demonstracao(f3)
