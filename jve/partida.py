from .estado import ESTADO
from .funcoes import FUNCOES 

funcoes = FUNCOES()

class PARTIDA:

    def __init__(self, N):
        self.estado = ESTADO()
        self.N = N

    def jogar(self, indice, sequencia=None):
        self.estado = funcoes.processar_movimento(self.N, self.estado, indice, sequencia)
        return self.estado

    def estado_dict(self):
        if self.terminou():
            if self.estado.pontuacao[0] > self.estado.pontuacao[1]:
                vencedor = "X"
            elif self.estado.pontuacao[1] > self.estado.pontuacao[0]:
                vencedor = "O"
            else:
                vencedor = "Empate"
        else:
            vencedor = None

        return {
            'tabuleiro' : funcoes.tabuleiro_lista(
                self.N, self.estado.X, self.estado.O, self.estado.casas_congeladas),
            'jogador_atual' : self.estado.jogador_atual,
            'pontuacao' : self.estado.pontuacao,
            'casas_congeladas' : list(self.estado.casas_congeladas),
            'terminou' : self.terminou(),
            'vencedor' : vencedor
        }
    
    def terminou(self):
        return funcoes.terminou(self.N, self.estado)

    def sequencias_possiveis(self, indice):
        return funcoes.verificar_sequencia(
        self.estado, self.N, self.estado.jogador_atual, indice
    )

    def movimentos_validos(self):
        return funcoes.filtrar_movimentos(self.N, self.estado)