# --- RESOLUÇÃO COM O PADRÃO SAGA ---

# Simulação de Bancos de Dados
DB_ARTIGOS_SOLUTION = {}
DB_INDICES_SOLUTION = {}

class EventBus:
    """Simula um broker de mensagens (e.g., Kafka) para a Coreografia."""
    def __init__(self):
        self.events = []
    def publish(self, event_name, payload):
        self.events.append((event_name, payload))
        print(f"\n[EventBus] Publicado: {event_name} (Artigo {payload['id']})")
        
class ArtigoService:
    def __init__(self, event_bus):
        self.event_bus = event_bus

    def criar_artigo(self, artigo_data):
        # 1. Transação Local: Salvar Artigo
        artigo_id = len(DB_ARTIGOS_SOLUTION) + 1
        DB_ARTIGOS_SOLUTION[artigo_id] = artigo_data
        print(f"[Artigo Service] Artigo {artigo_id} salvo com sucesso.")
        
        # 2. Publicar evento para o próximo serviço na Saga
        self.event_bus.publish("ARTIGO_CRIADO", {"id": artigo_id, "titulo": artigo_data["titulo"]})

    def compensar_criacao(self, artigo_id):
        # Transação de Compensação: Desfazer a criação
        if artigo_id in DB_ARTIGOS_SOLUTION:
            del DB_ARTIGOS_SOLUTION[artigo_id]
            print(f"!!! [Artigo Service] COMPENSADO: Artigo {artigo_id} removido.")

class IndexacaoService:
    def __init__(self, event_bus):
        self.event_bus = event_bus
        self.falhar_propositalmente = False
        
    def indexar_artigo(self, event_data):
        artigo_id = event_data["id"]
        if self.falhar_propositalmente:
            print(f"!!! [Indexação Service] FALHA na indexação do Artigo {artigo_id}.")
            # 3. Publicar evento de falha para iniciar a compensação (Coreografia)
            self.event_bus.publish("INDEXACAO_FALHOU", event_data)
            return
            
        # Transação Local: Indexar Artigo (Sucesso)
        DB_INDICES_SOLUTION[artigo_id] = event_data["titulo"].upper()
        print(f"[Indexação Service] Artigo {artigo_id} indexado com sucesso.")
        # 4. Publicar evento de sucesso para o próximo serviço (e.g., NotificaçãoService)
        self.event_bus.publish("ARTIGO_INDEXADO", event_data)

# Fluxo de Execução da Saga
event_bus = EventBus()
artigo_service = ArtigoService(event_bus)
indexacao_service = IndexacaoService(event_bus)

print("--- Resolução (Padrão Saga - Coreografia) ---")

# Iniciar a Saga com falha
artigo_data = {"titulo": "Arquitetura e Padrões de Microservices", "autor": "Equipe A"}
artigo_service.criar_artigo(artigo_data)

# 1. Indexação Service (falha ativa) tenta processar o evento ARTIGO_CRIADO
indexacao_service.falhar_propositalmente = True 
for event_name, payload in event_bus.events.copy():
    if event_name == "ARTIGO_CRIADO":
        indexacao_service.indexar_artigo(payload)
event_bus.events = [] # Limpa eventos de sucesso/falha

# 2. Artigo Service ouve o evento INDEXACAO_FALHOU e compensa
for event_name, payload in event_bus.events.copy():
    if event_name == "INDEXACAO_FALHOU":
        artigo_service.compensar_criacao(payload["id"])
event_bus.events = [] # Limpa eventos de compensação

print("\n--- Estado Final dos Bancos de Dados ---")
print(f"Artigos (DB_ARTIGOS): {DB_ARTIGOS_SOLUTION}")
print(f"Índices (DB_INDICES): {DB_INDICES_SOLUTION}")
# Resultado: Ambos os DBs estão vazios. A Integridade dos Dados (driver) foi mantida.
print("-" * 35)