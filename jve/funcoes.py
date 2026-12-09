class FUNCOES:

    def verificar_casa(self, X, O, indice):
        bit = 1 << indice
        if X & bit:
            return "X"
        elif O & bit:
            return "O"
        else:
            return "." 
        
    def limites_tabuleiro(self, N, indice):
        return 0 <= indice <= (N**2) - 1
        
    def posicionar_sinal(self, X, O, casas_congeladas, jogador, indice):
        tabuleiro = X | O
        bit = 1 << indice
        if not(tabuleiro & bit) and not(indice in casas_congeladas):
            if jogador == 1:
                X |= bit
            elif jogador == -1:
                O |= bit
        return X, O

    def tabuleiro_lista(self, N, X, O, casas_congeladas):
        tabuleiro = []
        for indice in range(N**2):
            bit = 1 << indice
            if X & bit:
                tabuleiro.append("X")
            elif O & bit:
                tabuleiro.append("O")
            elif indice in casas_congeladas:
                tabuleiro.append("#")            
            else:
                tabuleiro.append(".")

        return tabuleiro
                   

    def verificar_sem_pulos(self, N, lista_indices):
        coluna1, linha1 = lista_indices[0] % N, lista_indices[0] // N
        coluna2, linha2 = lista_indices[1] % N, lista_indices[1] // N
        coluna3, linha3 = lista_indices[2] % N, lista_indices[2] // N
        if coluna1 == coluna2 == coluna3:
            return True
        else:
            inclinacao1 = (linha2 - linha1)/(coluna2 - coluna1) 
            inclinacao2 = (linha3 - linha2)/(coluna3 - coluna2)
            if inclinacao1 == inclinacao2:
                return True
        return False

    def verificar_sequencia(self, estado, N, jogador, indice):
        X = estado.X
        O = estado.O
        casas_congeladas = estado.casas_congeladas
        sinal = "X" if jogador == 1 else "O"
        casas = [(-1, -2), (-(N-1), -2*(N-1)), (-N, -2*N), (-(N+1), -2*(N+1)), 
                        (1, 2), (N-1, 2*(N-1)), (N, 2*N), (N+1, 2*(N+1)),
                        (-1, 1), (-(N-1), (N-1)), (-N, N), (-(N+1), (N+1))]
        sequencias = []
        for casa in casas:
            indice_novo1 = indice + casa[0]
            indice_novo2 = indice + casa[1]
            seq = sorted([indice, indice_novo1, indice_novo2])
            if self.limites_tabuleiro(N, indice_novo1) and self.limites_tabuleiro(N, indice_novo2):
                if self.verificar_sem_pulos(N, seq):
                    if self.verificar_casa(X, O, indice_novo1) == sinal:
                        if self.verificar_casa(X, O, indice_novo2) == sinal:
                            if not any([posicao in casas_congeladas for posicao in seq]):
                                sequencias.append(seq)
        return sequencias
                    
    def filtrar_movimentos(self, N, estado):
        X_atual = estado.X
        O_atual = estado.O
        movimentos = []
        for linha in range(0, N):
            for coluna in range(0, N):
                indice = coluna + linha*N
                sinal = self.verificar_casa(X_atual, O_atual, indice)
                if sinal == ".":
                    movimentos.append(indice)
                else:
                    continue
        return movimentos

    def processar_movimento(self, N, estado, indice, sequencia=None):
        estado_novo = estado.copiar_tabuleiro()
        X_atual = estado_novo.X
        O_atual = estado_novo.O 
        jogador = estado_novo.jogador_atual
        casas_congeladas = estado_novo.casas_congeladas
        if self.limites_tabuleiro(N, indice):
            if self.verificar_casa(X_atual, O_atual, indice) == '.':
                estado_novo.X, estado_novo.O = self.posicionar_sinal(X_atual, O_atual, casas_congeladas, jogador, indice)
                if sequencia is not None:
                    for elemento in sequencia:
                        estado_novo.casas_congeladas.add(elemento)
                    estado_novo.pontuacao[0 if jogador == 1 else 1] += 1
                estado_novo.jogador_atual = -1 if jogador == 1 else 1
                estado_novo.jogada_atual += 1 
        return estado_novo

    def terminou(self, N, estado):
        return True if estado.jogada_atual > N**2 else False