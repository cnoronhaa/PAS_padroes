# --- PROBLEMA SEM O PADRÃO STRATEGY ---

class MotorDeRecomendacao_PROBLEM:
    def recomendar(self, usuario_id, tipo_recurso):
        if tipo_recurso == "artigo":
            # Lógica complexa de Filtragem Colaborativa para artigos
            print(f"Buscando histórico do usuário {usuario_id}...")
            # ... Linhas e linhas de código do algoritmo de artigos ...
            return ["Artigo A", "Artigo B"]
        
        elif tipo_recurso == "edital":
            # Lógica complexa de Matching Baseado em Conteúdo para editais
            print(f"Buscando área de pesquisa do usuário {usuario_id}...")
            # ... Linhas e linhas de código do algoritmo de editais ...
            return ["Edital FAPERJ", "Edital CNPq"]
        
        # O sistema fica difícil de evoluir: adicionar um algoritmo de Deep Learning 
        # exigiria modificar esta classe central, aumentando o risco de impactar o portal web. 
        
        else:
            return []

print("--- Cenário Problema ---")
motor_problema = MotorDeRecomendacao_PROBLEM()
print(f"Resultado: {motor_problema.recomendar('AL001', 'artigo')}")
print("-" * 35)

