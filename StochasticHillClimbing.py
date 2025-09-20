import copy
import random

def gerar_vizinhos_knapsack(solucao, n_vizinhos=10):
    """
    Gera vizinhos para o problema knapsack
    Estratégia: flip de um bit aleatório
    """
    vizinhos = []
    n_itens = len(solucao)

    sorted_pos = []
    for i in range(n_vizinhos):
        pos = random.randint(0, n_itens - 1)
        if pos in sorted_pos:
            continue

        vizinho = solucao.copy()
        vizinho[pos] = 1 - vizinho[pos]  # Flip do bit
        vizinhos.append(vizinho)
        sorted_pos.append(pos)

    return vizinhos


class StochasticHillClimbing:
    def __init__(self, funcao_fitness, gerar_vizinhos, maximizar=True):
        """
        Inicializa o algoritmo Stochastic HillClimbing
        """
        self.funcao_fitness = funcao_fitness
        self.gerar_vizinhos = gerar_vizinhos
        self.maximizar = maximizar
        self.historico = []

    def executar(self, solucao_inicial, max_iteracoes=1000, verbose=False):
        """
        Executa o algoritmo Stochastic HillClimbing
        """
        solucao_atual = copy.deepcopy(solucao_inicial)
        fitness_atual = self.funcao_fitness(solucao_atual)

        self.historico = [fitness_atual]
        iteracao = 0
        melhorias = 0

        if verbose:
            print(f"Iteração {iteracao}: Fitness = {fitness_atual:.4f}")

        while iteracao < max_iteracoes:
            iteracao += 1
            vizinhos = self.gerar_vizinhos(solucao_atual)

            # pegando os melhores vizinhos
            candidatos = []
            for vizinho in vizinhos:
                fitness_vizinho = self.funcao_fitness(vizinho)

                eh_melhor = (
                    fitness_vizinho > fitness_atual
                    if self.maximizar
                    else fitness_vizinho < fitness_atual
                )

                if eh_melhor:
                    candidatos.append((vizinho, fitness_vizinho))

            if candidatos:
                # escolhendo aleatoriamente
                escolhido, fitness_escolhido = random.choice(candidatos)
                solucao_atual = copy.deepcopy(escolhido)
                fitness_atual = fitness_escolhido
                melhorias += 1

                if verbose:
                    print(f"Iteração {iteracao}: Fitness = {fitness_atual:.4f}")
            else:
                if verbose:
                    print(f"Convergiu na iteração {iteracao}")
                break

            self.historico.append(fitness_atual)

        if verbose:
            print(f"Melhorias realizadas: {melhorias}")
            print(f"Fitness final: {fitness_atual:.4f}")

        return solucao_atual, fitness_atual, self.historico


if __name__ == "__main__":
    from knapsack import knapsack
    import numpy as np

    DIM = 20
    MAX_ITERACOES = 200

    melhores_fitness = []
    for i in range(30):
        solucao_inicial = [int(random.random() > 0.8) for _ in range(DIM)]

        stochastic = StochasticHillClimbing(
            funcao_fitness=lambda sol: knapsack(sol, dim=DIM)[0],
            gerar_vizinhos=gerar_vizinhos_knapsack,
            maximizar=True,
        )

        melhor_solucao, melhor_fitness, historico = stochastic.executar(
            solucao_inicial, max_iteracoes=MAX_ITERACOES, verbose=True
        )
        melhores_fitness.append(melhor_fitness)

    print(melhores_fitness)

    np.savetxt("resultadosStochasticHillclimbing", melhores_fitness, fmt='%d')

    print("\n=== RESULTADOS FINAIS ===")
    print(f"Desvio padrão: {np.std(melhores_fitness)}")
    print(f"Média: {np.mean(melhores_fitness)}")
   
