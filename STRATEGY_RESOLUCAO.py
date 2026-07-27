# --- RESOLUÇÃO COM O PADRÃO STRATEGY ---

from abc import ABC, abstractmethod

# 1. Interface Strategy
class AlgoritmoRecomendacao(ABC):
    """Define a interface para todos os algoritmos de recomendação."""
    @abstractmethod
    def recomendar(self, usuario_id):
        pass

# 2. Concrete Strategies (Fáceis de testar e modificar)
class RecomendacaoArtigosColaborativa(AlgoritmoRecomendacao):
    """Estratégia para recomendar artigos (Modificabilidade atendida)."""
    def recomendar(self, usuario_id):
        print(f"-> [Strategy] Algoritmo Colaborativo: Analisando padrões de leitura para {usuario_id}.")
        return ["Artigo A (Collaborative)", "Artigo B (Collaborative)"]

class RecomendacaoEditaisBaseadaConteudo(AlgoritmoRecomendacao):
    """Estratégia para recomendar editais (Precisão de Recomendação atendida)."""
    def recomendar(self, usuario_id):
        print(f"-> [Strategy] Algoritmo Baseado em Conteúdo: Matching perfil/edital para {usuario_id}.")
        return ["Edital CAPES (Content)", "Edital FAPESP (Content)"]

# 3. Context
class MotorDeRecomendacao_SOLUTION:
    """O Contexto delega a execução, permitindo a troca da estratégia em runtime."""
    def __init__(self, estrategia: AlgoritmoRecomendacao):
        self._estrategia = estrategia
        
    def set_estrategia(self, estrategia: AlgoritmoRecomendacao):
        self._estrategia = estrategia
        
    def executar_recomendacao(self, usuario_id):
        print(f"\n[Motor de IA] Iniciando a recomendação para o usuário {usuario_id}...")
        return self._estrategia.recomendar(usuario_id)

print("--- Resolução (Padrão Strategy) ---")

# Aluno precisa de Artigos
motor_ia = MotorDeRecomendacao_SOLUTION(RecomendacaoArtigosColaborativa())
print(f"Recomendações finais para Aluno: {motor_ia.executar_recomendacao('AL001')}")

# Professor precisa de Editais (Estratégia trocada)
motor_ia.set_estrategia(RecomendacaoEditaisBaseadaConteudo()) 
print(f"Recomendações finais para Professor: {motor_ia.executar_recomendacao('PR002')}")
print("-" * 35)