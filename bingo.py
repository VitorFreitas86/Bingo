import random
import csv

class Cartao:
    def __init__(self, jogador):
        self.jogador = jogador
        self.cartao = self.gerar_cartao()
        self.marcacoes = [[False]*5 for _ in range(3)]

    def gerar_cartao(self):
        numeros = random.sample(range(1, 100), 15)
        cartao = [numeros[i*5:(i+1)*5] for i in range(3)]
        return cartao

    def marcar_numero(self, numero):
        for i in range(3):
            for j in range(5):
                if self.cartao[i][j] == numero:
                    self.marcacoes[i][j] = True

    def linha_completa(self):
        for i in range(3):
            if all(self.marcacoes[i]):
                return i + 1
        return 0

    def cartao_completo(self):
        return all(all(row) for row in self.marcacoes)

    def salvar_csv(self, filename, iteracao_linha, iteracao_bingo):
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['jogador', 'coluna1', 'coluna2', 'coluna3', 'coluna4', 'coluna5', 'linha', 'bingo'])
            for i, row in enumerate(self.cartao):
                linha = [self.jogador] + row + ['x' if iteracao_linha and i == iteracao_linha - 1 else '', str(iteracao_bingo) if i == 0 and iteracao_bingo else 'x']
                writer.writerow(linha)

class Bingo:
    def __init__(self):
        self.jogadores = [Cartao(1), Cartao(2)]
        self.numeros_sorteados = random.sample(range(1, 100), 99)

    def jogar(self):
        iteracao_linha = [0, 0]
        iteracao_bingo = [0, 0]

        for i, numero in enumerate(self.numeros_sorteados):
            print(f"Número sorteado: {numero}")
            for jogador in self.jogadores:
                jogador.marcar_numero(numero)
                if not iteracao_linha[jogador.jogador - 1] and jogador.linha_completa():
                    iteracao_linha[jogador.jogador - 1] = i + 1
                    print(f"Jogador {jogador.jogador} completou uma linha na iteração {i + 1}")
                if not iteracao_bingo[jogador.jogador - 1] and jogador.cartao_completo():
                    iteracao_bingo[jogador.jogador - 1] = i + 1
                    print(f"Jogador {jogador.jogador} fez Bingo na iteração {i + 1}")
                    jogador.salvar_csv(f'jogador_{jogador.jogador}.csv', iteracao_linha[jogador.jogador - 1], iteracao_bingo[jogador.jogador - 1])
                    return

if __name__ == "__main__":
    bingo = Bingo()
    bingo.jogar()
