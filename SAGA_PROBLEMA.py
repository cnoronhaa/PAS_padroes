# --- PROBLEMA SEM O PADRÃO SAGA ---

# Simulação de Bancos de Dados
DB_ARTIGOS_PROBLEM = {}
DB_INDICES_PROBLEM = {}

def submeter_artigo_inconsistente(artigo_data, deve_falhar_indexacao=False):
    artigo_id = len(DB_ARTIGOS_PROBLEM) + 1
    
    # 1. Transação Local Artigos (Sucesso)
    DB_ARTIGOS_PROBLEM[artigo_id] = artigo_data
    print(f"[Artigo Service] Artigo {artigo_id} salvo com sucesso.")
    
    # 2. Transação Local Indexação (Falha)
    if deve_falhar_indexacao:
        print(f"!!! [Indexação Service] FALHA na indexação (simulada).")
        # O Artigo fica salvo (DB_ARTIGOS), mas não pode ser buscado (DB_INDICES).
        # ESTADO INCONSISTENTE - Falha na Integridade dos Dados.
        return

    DB_INDICES_PROBLEM[artigo_id] = artigo_data["titulo"].upper()
    print(f"[Indexação Service] Artigo {artigo_id} indexado com sucesso.")

print("--- Cenário Problema (Transação Falha) ---")
submeter_artigo_inconsistente({"titulo": "Arquitetura e Padrões", "autor": "Equipe A"}, deve_falhar_indexacao=True)
print(f"Artigos (DB_ARTIGOS): {DB_ARTIGOS_PROBLEM}")
print(f"Índices (DB_INDICES): {DB_INDICES_PROBLEM}") 
# Resultado: Artigo está em DB_ARTIGOS, mas não em DB_INDICES. INCONSISTÊNCIA!
print("-" * 35)

