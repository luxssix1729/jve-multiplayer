import copy

class ESTADO:
    def __init__(self, X=None, O=None, jogada=None, jogador=None, casas_congeladas=None, pontuacao=None):
        self.X = 0 if X is None else X
        self.O = 0 if O is None else O
        self.jogada_atual = 1 if jogada is None else jogada
        self.jogador_atual = 1 if jogador is None else jogador
        self.casas_congeladas = set() if casas_congeladas is None else casas_congeladas
        self.pontuacao = [0, 0] if pontuacao is None else pontuacao
        
    def copiar_tabuleiro(self):
        casas_congeladas_novo = copy.deepcopy(self.casas_congeladas)
        pontuacao_novo = copy.deepcopy(self.pontuacao)
        return ESTADO(self.X, self.O, self.jogada_atual, self.jogador_atual, casas_congeladas_novo, pontuacao_novo)