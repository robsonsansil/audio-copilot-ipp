# Arquitetura Oficial do Audio Copilot IPP
## I-070 — Consolidação da Modelagem
### Versão 1.0

**Produto:** Audio Copilot IPP  
**Escopo:** plataforma de assistência à operação de áudio para igrejas  
**Primeira integração:** Soundcraft Ui24R  
**Primeira plataforma:** Windows  
**Documento:** arquitetura oficial, princípios, módulos, contratos e fluxos  
**Versão:** 1.0 — I-070  
**Data:** 28/11/2026

## Missão deste documento

Este documento estabelece a arquitetura oficial do Audio Copilot IPP. Toda nova funcionalidade, módulo, integração, refatoração ou decisão técnica deverá respeitar as definições aqui estabelecidas. Quando houver conflito entre uma implementação existente e este manual, prevalece a arquitetura definida neste documento, salvo decisão arquitetural posterior formalmente registada.

A arquitetura não descreve apenas como o sistema está hoje. Ela define como o Audio Copilot deverá evoluir durante todo o ciclo de vida do produto, desde a fundação inicial até IA, simulador, operação ao vivo, mobile, integrações e versões futuras.

> Este documento não é um relatório de defeitos. É a definição oficial de como o Audio Copilot deve ser construído, organizado, integrado, testado e expandido. O código e a documentação existentes são a base de transição para esta arquitetura.

---

## Como utilizar este documento

Este manual deve ser usado em quatro situações:

1. **Criar um módulo:** consultar a camada correta, o contrato e as dependências permitidas.
2. **Adicionar uma funcionalidade:** identificar o caso de uso, as entidades envolvidas, os eventos e a persistência.
3. **Integrar um equipamento:** implementar um adapter que cumpra o contrato de integração, sem contaminar o domínio.
4. **Avaliar uma decisão técnica:** verificar se a decisão respeita as regras arquiteturais e os princípios do produto.

A arquitetura define o **destino oficial**. A implementação atual pode avançar por etapas, desde que cada etapa preserve os contratos descritos aqui.

## Glossário essencial

| Termo | Definição oficial |
|---|---|
| Domínio | Vocabulário, entidades e regras próprias do Audio Copilot, independente de tecnologias externas |
| Entidade | Objeto com identidade estável e ciclo de vida próprio |
| Aggregate | Limite de consistência e transação de um conjunto de entidades |
| Model | Representação de domínio; não é sinónimo de tabela nem de componente visual |
| Repository | Contrato para guardar e recuperar agregados |
| Service | Caso de uso ou regra que coordena operações do sistema |
| Adapter | Implementação que traduz um contrato interno para uma tecnologia externa |
| Policy | Regra que decide se uma ação é permitida, segura ou adequada |
| Port | Interface/contrato que isola o núcleo de uma implementação externa |
| Template | Pacote versionado e reutilizável para criação inicial de configuração |
| Scene | Configuração coordenada de vários canais e recursos |
| Preset | Configuração técnica reutilizável para uma fonte ou tipo de canal |
| Event | Ocorrência concreta de uma programação ou facto publicado pelo sistema |
| Command | Intenção de alteração enviada para um caso de uso |
| Query | Consulta de leitura que não altera estado |
| Gateway | Port de comunicação com mixer, áudio ou outro sistema externo |
| Simulator | Implementação determinística de um Gateway para desenvolvimento e testes |
| DTO | Objeto de transporte entre camadas, sem regras de negócio |
| ViewModel | Projeção do estado e dos comandos necessários para uma Page |

## Índice

1. [Visão Geral da Arquitetura](#1-visão-geral-da-arquitetura)  
2. [Estrutura Oficial de Diretórios](#2-estrutura-oficial-de-diretórios)  
3. [Convenções do Projeto](#3-convenções-do-projeto)  
4. [Padrão dos Models](#4-padrão-dos-models)  
5. [Padrão dos Repositories](#5-padrão-dos-repositories)  
6. [Padrão dos Services](#6-padrão-dos-services)  
7. [Padrão do Storage](#7-padrão-do-storage)  
8. [Padrão dos Dialogs](#8-padrão-dos-dialogs)  
9. [Padrão das Pages](#9-padrão-das-pages)  
10. [Padrão dos Templates](#10-padrão-dos-templates)  
11. [Padrão dos Resources](#11-padrão-dos-resources)  
12. [Fluxo Oficial da Aplicação](#12-fluxo-oficial-da-aplicação)  
13. [Regras Arquiteturais](#13-regras-arquiteturais)  
14. [Checklist de Conformidade](#14-checklist-de-conformidade)  
15. [Ajustes Recomendados e Plano de Evolução](#15-ajustes-recomendados-e-plano-de-evolução)  
16. [Arquitetura Oficial v1.0](#16-arquitetura-oficial-v10)

---

# 1. Visão Geral da Arquitetura

## 1.1 Propósito da plataforma

O Audio Copilot é um sistema operacional de apoio ao técnico de áudio. Ele conhece o contexto da igreja, os equipamentos disponíveis, os participantes, os canais, os presets, as cenas, a liturgia e o estado real da mesa. A partir desse contexto, apresenta informação útil, antecipa problemas, sugere ações e, quando explicitamente autorizado, executa operações controladas.

O produto não é apenas um controlador remoto da mesa. A mesa é um dos recursos operacionais da plataforma. O núcleo do Audio Copilot é o conhecimento estruturado sobre:

- quem participa de cada programação;
- quais recursos existem na igreja;
- como cada evento deve ser preparado;
- quais configurações são esperadas;
- o que está acontecendo na operação;
- quais alterações foram realizadas;
- quais recomendações podem ajudar o operador;
- como aprender com ensaios, cultos e históricos.

## 1.2 Princípios de produto incorporados na arquitetura

### O operador permanece no controle

A arquitetura nunca permite que um componente de IA converse diretamente com o hardware. A IA produz uma recomendação. Um componente de política decide se a recomendação pode ser exibida ou convertida num comando. O operador ou o modo operacional autorizado decide se o comando pode ser executado.

### Toda ação é explicável

Uma alteração deve possuir origem e contexto. A plataforma deve ser capaz de responder:

- quem iniciou a alteração;
- qual foi o valor anterior;
- qual foi o novo valor;
- em que momento ocorreu;
- qual evento e canal estavam envolvidos;
- se foi uma ação manual, automática, importada ou sugerida pela IA;
- qual regra, evidência ou recomendação originou a ação;
- se a mesa confirmou ou rejeitou a alteração.

### A automação é graduada

Os modos de operação são uma política arquitetural, não apenas uma opção de interface:

| Modo | Comportamento oficial |
|---|---|
| Manual | O sistema observa e regista; não sugere nem executa automaticamente |
| Assistido | O sistema observa e sugere; o operador executa |
| Semiautomático | O sistema executa apenas ações previamente autorizadas |
| Automático | O sistema pode executar ações dentro de políticas e limites definidos |
| Treinamento | O sistema observa decisões do operador para aprender padrões e preferências |

### A plataforma deve sobreviver à troca de hardware

A Ui24R é a primeira integração. O domínio deve funcionar com simulator e outros mixers no futuro, sem que `Event`, `Preset`, `Scene`, `AiRecommendation` ou `OperationSession` saibam qual protocolo foi utilizado.

## 1.2.1 Princípios arquiteturais oficiais

Além dos princípios de produto, a implementação deve respeitar os seguintes princípios estruturais:

- **Hardware desacoplado do domínio:** nenhuma entidade de negócio conhece a Ui24R, sockets, WebSocket, HTTP ou outra mesa específica.
- **IA desacoplada da persistência:** engines de IA recebem contexto e devolvem recomendações; não leem SQLite nem escrevem ficheiros diretamente.
- **Recursos reutilizáveis:** componentes, templates, presets, cenas e recursos visuais devem possuir contratos reutilizáveis e versionados.
- **Toda operação rastreável:** comandos, eventos, alterações externas, recomendações e decisões formam uma linha de auditoria.
- **Nenhuma camada conhece responsabilidades superiores:** modelos não conhecem services; repositories não conhecem Pages; services não conhecem Dialogs.
- **Uma responsabilidade por camada:** cada camada resolve o seu problema e delega os restantes através de contratos.
- **Composição na borda:** implementações concretas são montadas no bootstrap/container, nunca escondidas dentro de entidades ou componentes de UI.
- **Evolução compatível:** novos módulos devem poder ser introduzidos sem quebrar os contratos existentes.
- **Falha segura:** quando conexão, IA ou integração falhar, a operação manual deve continuar disponível sempre que tecnicamente possível.

## 1.3 Estilo arquitetural

A arquitetura oficial combina:

- **arquitetura em camadas**, para separar interface, aplicação, domínio e infraestrutura;
- **arquitetura hexagonal**, para isolar storage, mixer, áudio, IA e serviços externos através de ports;
- **event-driven interno**, para propagar alterações operacionais, telemetria, auditoria e atualizações de interface;
- **modular monolith**, para a primeira plataforma desktop, evitando microserviços prematuros;
- **CQRS leve**, separando comandos que alteram estado de queries que leem e projetam estado;
- **adapters substituíveis**, permitindo simulator, Ui24R e futuras mesas.

A aplicação será inicialmente um único processo desktop, mas os limites internos devem permitir que API, mobile, servidor local e integrações sejam adicionados sem reescrever o domínio.

## 1.4 Camadas oficiais

```text
┌────────────────────────────────────────────────────────────┐
│ Interface                                                   │
│ Pages · Dialogs · Components · ViewModels · Navigation     │
├────────────────────────────────────────────────────────────┤
│ Application                                                 │
│ Commands · Queries · Handlers · DTOs · Policies · Ports    │
├────────────────────────────────────────────────────────────┤
│ Domain                                                      │
│ Entities · Aggregates · Value Objects · Rules · Events     │
├────────────────────────────────────────────────────────────┤
│ Infrastructure                                              │
│ SQLite · Files · Logging · Settings · Migrations           │
├────────────────────────────────────────────────────────────┤
│ Integrations                                                │
│ Ui24R · Simulator · Audio Device · Export · External APIs  │
└────────────────────────────────────────────────────────────┘
```

### Interface

Apresenta o estado da aplicação e recolhe decisões do operador. Não possui regras de persistência, protocolo ou inteligência.

### Application

Transforma intenções em casos de uso. Valida comandos, carrega agregados, aplica políticas, persiste alterações e publica eventos.

### Domain

Contém o vocabulário e as regras próprias do Audio Copilot. Deve ser testável sem Qt, SQLite, rede, filesystem ou hardware.

### Infrastructure

Fornece os detalhes técnicos para persistência, configuração, logs, cache, arquivos e execução local.

### Integrations

Traduz contratos internos para protocolos externos: Ui24R, simulator, dispositivos de áudio, APIs móveis e sistemas de terceiros.

## 1.4.1 Leitura rápida da arquitetura

O fluxo principal de uma alteração iniciada pelo operador é:

```text
Operador
   ↓
Dialog / Component
   ↓
Page / ViewModel
   ↓
CommandBus
   ↓
Application Service / Handler
   ↓
Domain Model + Policy
   ↓
Repository ───────────────→ Storage
   ↓
Gateway de integração ────→ Ui24R / Simulator / Áudio
```

O caminho de retorno é igualmente oficial:

```text
Storage / Ui24R / Simulator
   ↓
Repository / Gateway
   ↓
State Store + EventBus
   ↓
Query / ViewModel
   ↓
Page / Component
   ↓
Operador
```

O caminho de ida representa intenção e execução. O caminho de retorno representa confirmação, estado observado, atualização visual e auditoria.

## 1.4.2 Contrato-resumo das camadas

| Camada | Responsável por | Pode fazer | Não pode fazer |
|---|---|---|---|
| Model/Domain | identidade, estado e invariantes | validar regras, emitir eventos de domínio | importar UI, SQL, rede, IA concreta ou filesystem |
| Repository | guardar e recuperar agregados | executar queries, transações e mapeamentos | conhecer Pages, Dialogs ou decisões de apresentação |
| Service/Application | orquestrar casos de uso | validar commands, chamar policies, persistir e publicar eventos | importar Dialog ou manipular widgets |
| Integration/Gateway | traduzir protocolos externos | conectar mixer, normalizar mensagens e executar comandos | decidir regras de negócio ou alterar UI diretamente |
| Interface | apresentar e recolher decisões | renderizar DTOs, enviar commands e mostrar feedback | abrir DB, chamar hardware ou implementar regra de domínio |
| AI Engine | gerar contexto e recomendações | analisar sinais e explicar sugestões | escrever storage diretamente ou executar hardware |
| Storage | persistir dados e histórico | transacionar, versionar e restaurar | decidir o que o operador deve fazer |

## 1.4.3 Dependências permitidas

A direção oficial de dependências é:

```text
Domain / Models
      ↑
Application / Services / Ports
      ↑
Infrastructure / Repositories / Gateways
      ↑
Interface / Pages / Dialogs
```

As setas representam dependência de contratos. As implementações concretas são injetadas de baixo para cima pelo `ApplicationContainer`.

Regras explícitas:

- Model nunca importa Service.
- Model nunca importa Repository concreto.
- Repository nunca importa Page ou Dialog.
- Service nunca importa Dialog ou widget.
- Page nunca importa SQLite, `sqlite3` ou protocolo Ui24R.
- AI Engine nunca importa `StorageInitializer` nem escreve diretamente no banco.
- Gateway nunca publica diretamente numa Page; publica eventos através do EventBus.
- Resources não importam models de domínio.

## 1.5 Contextos funcionais

O sistema é organizado pelos seguintes contextos:

1. **Configuração da Igreja:** pessoas, funções, instrumentos, microfones, equipamentos, canais, mesas e recursos do templo.
2. **Biblioteca:** presets, cenas, perfis, templates, categorias, tags e favoritos.
3. **Planejamento:** projetos, programações, eventos, liturgias, participantes, banda e checklists.
4. **Ensaio:** sessão de ensaio, observações, alterações, gravações e aprendizagem.
5. **Operação ao Vivo:** console, estado da mesa, liturgia em execução, alertas, medidores e histórico.
6. **Áudio:** captura, buffers, marcadores, replay, comparação, exportação e análise.
7. **Inteligência:** contexto, regras, recomendações, explicações, segurança e aprendizagem.
8. **Relatórios:** histórico, auditoria, estatísticas, relatórios técnicos e exportações.
9. **Integrações:** mesas, mobile, OBS, ProPresenter, iluminação e plataforma de desenvolvedores.

Esses contextos são módulos dentro da aplicação. Não são serviços independentes nesta fase.

## 1.6 Componentes centrais

| Componente | Responsabilidade |
|---|---|
| `ApplicationBootstrap` | Inicializar configurações, storage, logs, adapters e interface |
| `ApplicationContainer` | Montar dependências e disponibilizar ports |
| `CommandBus` | Encaminhar comandos aos handlers |
| `QueryBus` | Encaminhar queries e devolver DTOs |
| `EventBus` | Publicar eventos internos e atualizar projeções |
| `OperationStateStore` | Manter estado operacional observável |
| `AuditRecorder` | Registar alterações e decisões de forma imutável |
| `MixerGateway` | Contrato para Ui24R, simulator e outros mixers |
| `AudioGateway` | Contrato para captura, medição e reprodução |
| `AiRecommendationEngine` | Gerar sugestões explicáveis e versionadas |
| `AuthorizationPolicy` | Decidir se uma ação pode ser apresentada ou executada |
| `ResourceCatalog` | Resolver icons, themes, illustrations e templates |

---

# 2. Estrutura Oficial de Diretórios

## 2.1 Estrutura oficial do código

```text
src/audio_copilot/
├── main.py
├── app/
│   ├── __init__.py
│   ├── bootstrap.py
│   ├── container.py
│   ├── settings.py
│   └── lifecycle.py
├── domain/
│   ├── __init__.py
│   ├── common/
│   │   ├── entity.py
│   │   ├── aggregate.py
│   │   ├── identifiers.py
│   │   ├── result.py
│   │   ├── errors.py
│   │   └── clock.py
│   ├── models/
│   │   ├── church.py
│   │   ├── person.py
│   │   ├── equipment.py
│   │   ├── mixer.py
│   │   ├── channel.py
│   │   ├── profile.py
│   │   ├── preset.py
│   │   ├── scene.py
│   │   ├── project.py
│   │   ├── event.py
│   │   ├── liturgy.py
│   │   ├── rehearsal.py
│   │   ├── operation_session.py
│   │   ├── recording_session.py
│   │   ├── alert.py
│   │   └── ai_recommendation.py
│   ├── value_objects/
│   │   ├── audio_level.py
│   │   ├── channel_number.py
│   │   ├── date_range.py
│   │   ├── mixer_parameter.py
│   │   ├── version.py
│   │   └── tags.py
│   ├── policies/
│   │   ├── operation_mode_policy.py
│   │   ├── command_safety_policy.py
│   │   ├── recommendation_policy.py
│   │   └── conflict_policy.py
│   └── events/
│       ├── event_types.py
│       ├── mixer_events.py
│       ├── operation_events.py
│       └── ai_events.py
├── application/
│   ├── commands/
│   │   ├── church/
│   │   ├── library/
│   │   ├── planning/
│   │   ├── operation/
│   │   ├── audio/
│   │   └── ai/
│   ├── queries/
│   ├── handlers/
│   ├── dto/
│   ├── mappers/
│   └── ports/
│       ├── repositories.py
│       ├── mixer_gateway.py
│       ├── audio_gateway.py
│       ├── ai_engine.py
│       ├── event_bus.py
│       └── unit_of_work.py
├── infrastructure/
│   ├── persistence/
│   │   ├── database.py
│   │   ├── unit_of_work.py
│   │   ├── sqlite_repositories/
│   │   └── migrations/
│   ├── files/
│   │   ├── json_storage.py
│   │   ├── template_storage.py
│   │   └── atomic_writer.py
│   ├── config/
│   ├── logging/
│   └── clock.py
├── integrations/
│   ├── ui24r/
│   │   ├── client.py
│   │   ├── protocol.py
│   │   ├── messages.py
│   │   ├── mapper.py
│   │   ├── session.py
│   │   └── gateway.py
│   ├── simulator/
│   │   ├── simulator_gateway.py
│   │   ├── scenarios.py
│   │   └── fixtures/
│   └── external/
├── audio/
│   ├── capture/
│   ├── playback/
│   ├── buffers/
│   ├── analysis/
│   └── recording/
├── ai/
│   ├── context/
│   ├── rules/
│   ├── recommendations/
│   ├── explanation/
│   ├── safety/
│   └── learning/
├── interface/
│   ├── pages/
│   ├── dialogs/
│   ├── components/
│   ├── viewmodels/
│   ├── navigation/
│   ├── themes/
│   └── presenters/
├── resources/
└── utils/
```

## 2.2 Estrutura oficial de documentação

```text
docs/
├── architecture/
│   ├── decisions/              # ADRs
│   ├── domain/
│   ├── application/
│   ├── integrations/
│   ├── ui/
│   └── operations/
├── api/
│   ├── ui24r/
│   └── internal/
├── phases/
├── ux/
├── user-guide/
└── testing/
```

A documentação de cada módulo deve explicar: objetivo, limites, entidades, comandos, queries, eventos, ports, persistência, UI, testes e dependências.

## 2.3 Estrutura oficial de dados e recursos

```text
resources/
├── icons/
├── illustrations/
├── logos/
├── themes/
├── templates/
└── source/

user_data/
├── config/
├── databases/
├── backups/
├── cache/
├── exports/
├── imports/
├── logs/
├── recordings/
├── projects/
└── temp/
```

`resources/` pertence à distribuição da aplicação. `user_data/` pertence ao utilizador e nunca deve ser misturado com o código-fonte.

---

# 3. Convenções do Projeto

## 3.1 Linguagem de código

O código usa inglês técnico para preservar consistência com bibliotecas e protocolos:

- `Event`, `OperationSession`, `MixerGateway`, `AiRecommendation`;
- `event_date`, `operation_mode`, `channel_number`;
- `CreateEventCommand`, `ApplySceneCommand`.

A interface, os templates de texto, mensagens ao operador e documentação de uso usam português definido pela política de localização do produto. A configuração deve suportar `pt-PT` e permitir futura inclusão de `pt-BR` sem alterar o domínio.

## 3.2 Naming

| Elemento | Convenção | Exemplo |
|---|---|---|
| Módulo Python | `snake_case` | `operation_session.py` |
| Classe | `PascalCase` | `OperationSession` |
| Função/método | `snake_case` | `apply_scene()` |
| Constante | `UPPER_SNAKE_CASE` | `DEFAULT_SAMPLE_RATE` |
| Enum | `PascalCase` | `OperationMode` |
| Valor de enum | `UPPER_SNAKE_CASE` | `ASSISTED` |
| Command | verbo + substantivo | `ApplySceneCommand` |
| Query | `Get/List/Search` + substantivo | `ListEventsQuery` |
| Handler | `Handle` ou sufixo `Handler` | `ApplySceneHandler` |
| Repository | substantivo + `Repository` | `EventRepository` |
| Gateway | recurso + `Gateway` | `MixerGateway` |
| Page | substantivo + `Page` | `ConsolePage` |
| Dialog | substantivo + `Dialog` | `PresetDialog` |
| ViewModel | contexto + `ViewModel` | `ConsoleViewModel` |
| Evento | passado | `SceneApplied` |

## 3.3 Imports e empacotamento

O projeto deve usar um namespace único, por exemplo `audio_copilot`. Nenhum módulo deve depender da forma como o diretório foi adicionado ao `PYTHONPATH`. Imports relativos e absolutos devem seguir uma política única definida no `pyproject.toml`.

A camada de domínio não importa Qt, PySide, SQLite, `Path`, sockets, requests, arquivos ou classes de integração. A camada de interface não importa repositories concretos. A composição acontece em `app/container.py`.

## 3.4 Versionamento

Há três versões distintas:

- **versão da aplicação:** compatibilidade global do Audio Copilot;
- **versão do schema:** compatibilidade de banco e JSON;
- **versão de conteúdo:** compatibilidade de templates, presets, cenas e snapshots.

Toda alteração incompatível deve possuir migration, nota de decisão arquitetural e estratégia de rollback.

---

# 4. Padrão dos Models

## 4.1 Tipos de model

O projeto diferencia quatro tipos:

### Entidade

Possui identidade estável e ciclo de vida. Exemplos: `Person`, `Equipment`, `Event`, `Preset`.

### Value object

É definido pelos seus valores e não possui identidade própria. Exemplos: `AudioLevel`, `ChannelNumber`, `DateRange`, `MixerParameter`.

### Aggregate

É o limite de consistência e alteração transacional. Exemplos: `Event`, `OperationSession`, `Project`, `RecordingSession`.

### DTO

Transporta dados entre application, interface e integrações. Não contém regras de negócio nem referências a objetos de infraestrutura.

## 4.2 Entidades oficiais

### `ChurchConfiguration`

Representa a configuração permanente de uma igreja. Agrega recursos, convenções, categorias e preferências. A primeira instalação é a IPP, mas o modelo não deve codificar o nome da igreja como regra.

### `Person`

Representa uma pessoa e as suas funções. Funções devem ser enum ou entidade configurável, não apenas uma lista de textos livres. A participação em eventos pertence ao planejamento, não ao cadastro permanente.

### `Equipment`

Representa um equipamento físico ou lógico: microfone, instrumento, DI Box, tablet, notebook, monitor, playback, caixa, mesa ou interface.

### `Mixer`

Representa uma mesa suportada, as suas capacidades e o perfil de conexão. Não contém o socket nem o protocolo.

### `Channel`

Representa a definição lógica de um canal. O canal deve distinguir:

- identidade e número físico;
- fonte associada;
- roteamento;
- configuração desejada;
- estado observado;
- capacidade do mixer.

### `Profile`

Define um perfil semântico de operação, como vocal, pastor, violão ou playback. É uma camada de intenção e não deve ser confundido com um preset técnico.

### `Preset`

Define parâmetros técnicos reutilizáveis para uma fonte ou tipo de canal. Deve possuir schema, limites, versão, autor e compatibilidade de mixer.

### `Scene`

Representa uma configuração coordenada de vários canais e recursos. Deve ser aplicada como operação versionada, com pré-visualização e histórico.

### `Project`

Modelo permanente de programação, como Culto Domingo, Ensaio ou Conferência. Pode nascer de um template.

### `Event`

Execução concreta de um project em determinado período. Guarda o contexto planeado e a referência para snapshots, participantes, liturgia e sessões.

### `OperationSession`

Sessão real de ensaio, culto ou operação técnica. É onde existe estado vivo, modo operacional, operador, mixer conectado, alertas e alterações.

### `RecordingSession`

Representa uma captura associada a uma sessão ou evento. Inclui fonte, timestamps, marcadores, segmentos, análise e exportação.

### `AiRecommendation`

Sugestão produzida pela camada de inteligência. Nunca é um comando implícito.

## 4.3 Contrato base

```python
@dataclass(slots=True)
class Entity:
    id: str
    created_at: datetime
    updated_at: datetime
    version: int = 1
```

Entidades de domínio devem possuir métodos que preservem invariantes:

```python
session.change_mode(new_mode, actor)
scene.prepare_for(event)
preset.validate_for(channel, mixer_capabilities)
recommendation.accepted_by(actor)
```

A aplicação não deve alterar campos críticos por atribuição indiscriminada.

## 4.4 Estado desejado e estado observado

O Audio Copilot precisa representar dois estados diferentes:

```text
DesiredMixerState      configuração que o evento pretende usar
ObservedMixerState     configuração que a mesa informa atualmente
ReconciledMixerState    resultado da comparação entre os dois
```

Nunca substituir silenciosamente o desejado pelo observado. Uma alteração externa deve gerar evento, indicação visual e decisão de reconciliação.

## 4.5 Estados operacionais

`OperationSession` deve usar uma máquina de estados:

```text
PLANNED
  → PREPARING
  → READY
  → REHEARSAL
  → LIVE
  → PAUSED
  → FINISHED
  → ARCHIVED
```

Transições inválidas devem gerar erro de domínio. O modo de IA é independente do estado da sessão.

---

# 5. Padrão dos Repositories

## 5.1 Responsabilidade

Repository é uma abstração de coleção de agregados. Ele sabe guardar e recuperar entidades, mas não sabe desenhar telas, sugerir decisões ou falar com o operador.

A interface do repository pertence à camada `application.ports` ou `domain`, enquanto a implementação pertence a `infrastructure.persistence`.

## 5.2 Contratos oficiais

```python
class EventRepository(Protocol):
    def get(self, event_id: str) -> Event | None: ...
    def list(self, filters: EventFilters) -> list[Event]: ...
    def save(self, event: Event) -> None: ...
    def delete(self, event_id: str) -> None: ...
```

```python
class MixerStateRepository(Protocol):
    def save_snapshot(self, snapshot: MixerSnapshot) -> None: ...
    def latest(self, mixer_id: str) -> MixerSnapshot | None: ...
    def list_changes(self, session_id: str) -> list[ChangeRecord]: ...
```

Repositories oficiais previstos:

- `PersonRepository`
- `EquipmentRepository`
- `MixerRepository`
- `ChannelRepository`
- `ProfileRepository`
- `PresetRepository`
- `SceneRepository`
- `ProjectRepository`
- `EventRepository`
- `LiturgyRepository`
- `OperationSessionRepository`
- `RecordingRepository`
- `AlertRepository`
- `RecommendationRepository`
- `AuditRepository`

## 5.3 Regras de consulta

Queries devem aceitar filtros tipados, paginação, ordenação e projeção quando necessário. A UI não deve carregar a base inteira para filtrar em memória, exceto catálogos pequenos e imutáveis.

O repository não devolve entidades parcialmente inicializadas sem contrato explícito. Para listas, pode devolver DTOs de resumo. Para edição e alteração, deve devolver o agregado completo.

## 5.4 Unit of Work

Alterações que envolvem mais de um repository devem usar `UnitOfWork`:

```text
begin
  carregar Event
  carregar Project
  alterar Event
  criar OperationSession
  guardar histórico
  publicar evento de domínio na outbox
commit
```

Se qualquer etapa falhar, a transação é revertida. A publicação externa só ocorre após o commit.

## 5.5 Template repository

Templates são um caso especial: são recursos de distribuição e podem ser carregados do filesystem. Devem possuir um `TemplateCatalogRepository` com índice em memória, validação de manifest e compatibilidade de schema. Ao criar um projeto, o template deixa de ser a fonte mutável: o sistema cria uma cópia versionada no storage do utilizador.

---

# 6. Padrão dos Services

## 6.1 Application services e domain services

### Application service

Orquestra um caso de uso completo. Exemplo: `CreateEventFromProjectHandler`.

### Domain service

Contém regra de domínio que não pertence naturalmente a uma entidade. Exemplo: `SceneCompatibilityService` ou `RecommendationScoringService`.

### Integration service

Coordena uma tecnologia externa. Exemplo: `Ui24RSessionService`. Não deve ser chamado diretamente pela interface.

## 6.2 Commands

Commands representam intenção de alteração:

```text
CreateProjectCommand
CreateEventCommand
AssignParticipantCommand
PrepareChecklistCommand
StartOperationSessionCommand
ApplyPresetCommand
ApplySceneCommand
SetChannelFaderCommand
MuteChannelCommand
AcceptRecommendationCommand
RejectRecommendationCommand
StartRecordingCommand
```

Cada command possui actor, correlation ID, timestamp e payload validado.

## 6.3 Queries

Queries são somente leitura:

```text
GetDashboardQuery
GetProjectDetailsQuery
ListEventsQuery
GetOperationStateQuery
GetChannelStripQuery
ListActiveAlertsQuery
ListRecommendationsQuery
GetRecordingTimelineQuery
GetAuditHistoryQuery
```

As queries devolvem DTOs adequados à interface. Não expõem entidades mutáveis.

## 6.4 Exemplo de aplicação de uma cena

```text
ApplySceneCommand
  → validar sessão e modo operacional
  → carregar Scene
  → carregar OperationSession
  → obter MixerCapabilities
  → validar compatibilidade
  → gerar plano de comandos
  → apresentar preview ou solicitar autorização
  → enviar pelo MixerGateway
  → confirmar resultado
  → atualizar Desired/Observed state
  → registar AuditRecord
  → publicar SceneApplied
```

## 6.5 Segurança dos services

Nenhum service de IA pode chamar `MixerGateway.send()` diretamente. A única entrada para alterações de hardware é um application service autorizado, que verifica:

- modo operacional;
- permissão do actor;
- criticidade do parâmetro;
- limites técnicos;
- estado de conexão;
- conflito entre desired e observed state;
- confirmação necessária;
- possibilidade de rollback.

---

# 7. Padrão do Storage

## 7.1 Fonte de verdade

O storage oficial é híbrido por responsabilidade:

| Dado | Storage oficial |
|---|---|
| Entidades e relações | SQLite |
| Histórico e auditoria | SQLite append-only |
| Estado atual de sessão | SQLite + memória controlada |
| Cache de telemetria | memória/cache, com retenção definida |
| Configurações simples | JSON versionado |
| Templates de distribuição | diretórios em `resources/templates` |
| Projetos do utilizador | SQLite, com export JSON opcional |
| Gravações | ficheiros binários + metadata SQLite |
| Logs técnicos | ficheiros rotativos |
| Backups | cópia consistente do DB + manifest |

## 7.2 SQLite

O banco deve possuir migrations numeradas:

```text
infrastructure/persistence/migrations/
├── 0001_initial_schema.sql
├── 0002_library.sql
├── 0003_planning.sql
├── 0004_operation.sql
├── 0005_recording.sql
└── 0006_ai_audit.sql
```

Tabelas principais:

```text
churches
people
roles
person_roles
equipment
mixers
channels
profiles
presets
scenes
projects
project_channels
events
event_participants
liturgies
liturgy_steps
operation_sessions
mixer_snapshots
mixer_changes
alerts
recording_sessions
recording_markers
ai_recommendations
audit_records
outbox_events
```

Toda tabela deve ter chave primária estável, timestamps e, quando aplicável, `version`, `status` e `deleted_at`.

## 7.3 Configuração

Configurações devem ser carregadas por `SettingsProvider` e validadas. Exemplo:

```json
{
  "schema_version": 1,
  "locale": "pt-PT",
  "theme": "dark",
  "operation": {
    "default_mode": "assisted",
    "confirm_critical_actions": true
  },
  "audio": {
    "sample_rate": 48000,
    "buffer_size": 256
  }
}
```

Configuração inválida deve gerar erro visível e defaults seguros. Não devolver `{}` silenciosamente quando um ficheiro está ausente ou inválido.

## 7.4 Atomicidade e backup

Escritas JSON devem ser temporárias e atómicas. O backup deve conter:

- cópia consistente do SQLite;
- configurações;
- manifest de versão;
- lista de templates/projetos;
- checksum;
- data e origem do backup.

## 7.5 Retenção

A telemetria de alta frequência não deve crescer indefinidamente. Deve haver políticas separadas para:

- estado atual;
- eventos de alteração;
- alertas;
- medidores agregados;
- áudio bruto;
- relatórios.

---

# 8. Padrão dos Dialogs

## 8.1 Papel dos dialogs

Dialogs são fluxos curtos de decisão ou edição. Eles devem ser rápidos, previsíveis, canceláveis e seguros para operação em ambiente de culto.

Um dialog nunca persiste diretamente. Ele devolve um DTO ou command.

## 8.2 Tipos oficiais

- `PersonDialog`
- `EquipmentDialog`
- `ChannelDialog`
- `ProfileDialog`
- `PresetDialog`
- `SceneDialog`
- `ProjectDialog`
- `EventDialog`
- `ParticipantDialog`
- `ChecklistDialog`
- `ConnectionDialog`
- `RecommendationDetailsDialog`
- `ConfirmOperationDialog`

## 8.3 Ciclo de vida

```text
open(initial_state)
  → load reference data
  → user edits
  → validate locally
  → show warnings/errors
  → emit accepted(dto)
  → handler executes command
  → show result
  → close
```

Validações de formato podem ocorrer no dialog. Validações de negócio devem ocorrer novamente no handler.

## 8.4 Dialogs de operação

Dialogs durante culto devem minimizar bloqueio. Uma ação crítica deve usar confirmação contextual com:

- ação que será executada;
- canais/parâmetros afetados;
- estado anterior e novo estado;
- origem da sugestão;
- botão de cancelar;
- indicação de conexão e possibilidade de rollback.

---

# 9. Padrão das Pages

## 9.1 Shell da aplicação

A aplicação possui um `MainWindow` com:

- barra lateral de navegação;
- área principal de conteúdo;
- barra de estado de conexão;
- indicador do evento/sessão atual;
- painel de alertas prioritários;
- acesso rápido ao modo de operação;
- área de notificações e histórico.

## 9.2 Pages oficiais

### `DashboardPage`

Apresenta próximos eventos, estado da mesa, checklist, alertas, recomendações pendentes e atalhos.

### `ProjectsPage`

Gerencia modelos permanentes de programação e criação a partir de templates.

### `EventsPage`

Lista eventos, permite planear participantes, liturgia, recursos, ensaio e preparação.

### `ResourcesPage`

Centraliza pessoas, instrumentos, microfones, equipamentos, canais, perfis, presets e cenas.

### `PreparationPage`

Conduz o operador pelo checklist pré-evento, conexão, canais, microfones, retornos, cenas e presets.

### `ConsolePage`

É a interface de operação ao vivo. Mostra canais, faders, mute, medidores, liturgia, alertas, alterações e IA.

### `RehearsalPage`

Regista ensaio, comparações, observações, gravações e pontos de aprendizagem.

### `RecordingsPage`

Navega pela biblioteca de áudio, marcadores, replay, análise e exportação.

### `AiAssistantPage`

Apresenta recomendações, explicações, confiança, evidências, histórico e configurações de autonomia.

### `ReportsPage`

Produz relatórios de evento, alterações, saúde da operação, áudio e aprendizagem.

### `SettingsPage`

Configura idioma, tema, áudio, conexão, backups, retenção, modos e permissões.

## 9.3 ViewModels

Cada Page recebe um ViewModel que:

- expõe DTOs observáveis;
- transforma eventos em estado de apresentação;
- envia commands;
- controla loading, erro, vazio e sucesso;
- não conhece repositories concretos.

## 9.4 Console e atualização em tempo real

A `ConsolePage` não deve repintar todos os componentes a cada mensagem bruta. O fluxo recomendado é:

```text
mensagem Ui24R
  → normalização
  → atualização do OperationStateStore
  → diff de estado
  → evento semântico
  → ViewModel
  → atualização somente dos componentes afetados
```

---

# 10. Padrão dos Templates

## 10.1 Papel dos templates

Templates são pacotes reutilizáveis que aceleram a configuração inicial. Um template não é um evento vivo e não é um projeto mutável. Ao ser utilizado, gera uma nova cópia versionada.

Categorias oficiais:

- `project`
- `event`
- `library`
- `profile`
- `preset`
- `system`

## 10.2 Estrutura

```text
resources/templates/projects/small_church/
├── manifest.json
├── content.json
├── README.md
└── thumbnail.png
```

## 10.3 Manifest

```json
{
  "schema_version": 1,
  "id": "small_church",
  "name": "Igreja pequena",
  "description": "Configuração inicial para uma igreja pequena",
  "category": "project",
  "version": "1.0.0",
  "min_app_version": "1.0.0",
  "author": "Audio Copilot",
  "system": true,
  "tags": ["igreja", "inicial", "ui24r"]
}
```

## 10.4 Processo de criação

```text
selecionar template
  → validar manifest e content
  → verificar compatibilidade da aplicação
  → apresentar preview
  → criar Project/Library no storage do utilizador
  → atribuir novos IDs onde necessário
  → registar origem e versão do template
  → publicar ProjectCreatedFromTemplate
```

O projeto criado deve guardar `source_template_id` e `source_template_version`, para permitir rastreabilidade sem ficar dependente do ficheiro original.

## 10.5 Compatibilidade

Templates precisam de migrations de conteúdo. Um template de versão anterior deve ser atualizado por um `TemplateMigrationService` antes de entrar no domínio.

---

# 11. Padrão dos Resources

## 11.1 Catálogo único

Todos os recursos devem ser acedidos através de `ResourceCatalog`. Nenhum módulo deve montar caminhos manualmente.

```python
catalog.icon("actions", "save")
catalog.illustration("microphones", "dinamico")
catalog.logo("logo_horizontal", theme="dark")
catalog.theme("dark")
catalog.template("projects", "small_church")
```

## 11.2 Classes de recursos

- **Icons:** ações, navegação, status e toolbar.
- **Illustrations:** instrumentos, cabos, equipamentos e microfones.
- **Logos:** variantes da marca Audio Copilot.
- **Themes:** fundos, cores, tipografia e estados visuais.
- **Templates:** pacotes de configuração.
- **Source:** prompts e ficheiros de produção que não entram no runtime.

## 11.3 Design system

O design system deve definir:

- tokens de cor;
- estados de conexão;
- níveis de alerta;
- tipografia;
- espaçamento;
- tamanho mínimo de targets;
- comportamento dark/light;
- visual de IA sugerida, autorizada e executada;
- contraste para uso em ambiente escuro;
- feedback de alteração externa.

## 11.4 Recursos e estado operacional

A cor de um canal, um ícone de alerta e um badge de IA são apresentação. Não devem ser persistidos como regra de domínio. O domínio guarda estado semântico; o tema decide como esse estado é representado.

---

# 12. Fluxo Oficial da Aplicação

## 12.1 Inicialização

```text
main
  → SettingsProvider
  → AppPaths
  → Logger
  → Database + migrations
  → ResourceCatalog
  → Repository implementations
  → MixerGateway (Ui24R ou Simulator)
  → AudioGateway
  → EventBus + StateStore
  → CommandBus + QueryBus
  → ApplicationContainer
  → MainWindow
```

O bootstrap deve falhar de forma clara quando uma dependência obrigatória não está disponível e deve permitir iniciar em modo simulator quando a mesa real estiver offline.

## 12.2 Planejamento de um evento

```text
ProjectsPage
  → CreateEventCommand
  → EventHandler
  → EventRepository
  → EventPlanned
  → EventsPage atualiza lista
  → operador associa participantes, liturgia e recursos
  → DesiredMixerState é construído
```

## 12.3 Preparação

```text
PreparationPage
  → StartPreparationCommand
  → conectar MixerGateway
  → carregar estado observado
  → comparar com configuração desejada
  → executar checklist
  → sugerir/aplicar cena autorizada
  → registrar alterações
  → marcar evento READY
```

## 12.4 Operação manual

```text
operador altera fader
  → SetChannelFaderCommand
  → validar limite e sessão
  → MixerGateway.send()
  → receber confirmação/estado
  → atualizar store
  → gravar ChangeRecord
  → publicar ChannelFaderChanged
```

## 12.5 Alteração externa

```text
Ui24R envia mudança
  → protocol parser
  → Ui24R mapper
  → ObservedStateUpdated
  → comparar Desired x Observed
  → atualizar console
  → criar alerta se houver conflito
  → aguardar decisão conforme policy
```

## 12.6 Recomendação de IA

```text
telemetria + evento + liturgia + histórico + preferências
  → AiContextBuilder
  → RuleEngine / RecommendationEngine
  → AiRecommendation criada
  → SafetyEngine classifica risco
  → Console mostra sugestão e explicação
  → operador aceita, rejeita ou ignora
  → se aceita, command autorizado é criado
  → execução e resultado entram no histórico
```

## 12.7 Finalização

```text
FinishOperationSessionCommand
  → fechar alterações pendentes
  → finalizar gravações
  → consolidar alertas
  → gerar snapshot final
  → publicar SessionFinished
  → disponibilizar relatório
```

## 12.8 Fluxo de dados resumido

```text
                    ┌──────────────┐
                    │  Interface   │
                    └──────┬───────┘
                           commands/queries
                    ┌──────▼───────┐
                    │ Application  │
                    └──┬────────┬──┘
                       │        │
                 domain events  │ ports
                       │        │
              ┌────────▼─┐  ┌───▼─────────┐
              │  Domain   │  │ Integrations│
              └────┬──────┘  └───┬─────────┘
                   │              │
              ┌────▼──────┐  ┌────▼─────┐
              │ Persistence│  │ Ui24R/Sim│
              └────────────┘  └──────────┘
```

---

# 13. Regras Arquiteturais

## 13.1 Dependências

1. Interface depende de application DTOs e ViewModels.
2. Application depende de domain e ports.
3. Domain não depende de nenhuma camada externa.
4. Infrastructure implementa ports; não define regras de produto.
5. Integrations traduzem protocolos externos para contratos internos.
6. AI pode consumir contexto e produzir recomendações, mas não pode executar hardware diretamente.

## 13.1.1 Matriz de dependências permitidas

| Origem | Pode depender de | Não pode depender de |
|---|---|---|
| `domain/models` | `domain/common`, value objects, policies | `interface`, `infrastructure`, `integrations` |
| `application/services` | domain, ports, DTOs, Unit of Work | widgets, Pages, adapters concretos |
| `application/ports` | contratos, DTOs, tipos de domínio | PySide6, sqlite3, protocolo Ui24R |
| `infrastructure/repositories` | ports, mappers, SQLite | interface e regras específicas de apresentação |
| `integrations/ui24r` | ports, protocol, mapper, transporte | Pages, Dialogs e regras de domínio |
| `ai` | ports de contexto, domain policies | hardware direto, storage direto, widgets |
| `interface` | DTOs, commands, queries, ViewModels | repositories concretos, SQL, sockets |
| `resources` | catálogo e filesystem de recursos | services de negócio |

## 13.1.2 Ciclo de vida de um novo módulo

Todo novo módulo do Audio Copilot deve seguir este processo:

```text
1. Model / contrato de domínio
          ↓
2. Repository port e schema
          ↓
3. Service / Command / Query
          ↓
4. Adapter de infraestrutura
          ↓
5. Dialog, Page e ViewModel
          ↓
6. Testes unitários e integração
          ↓
7. Documentação e decisão arquitetural
```

A ordem pode variar quando uma funcionalidade é somente leitura ou somente integração, mas nenhum módulo é considerado concluído sem os sete resultados:

## 13.1.3 Ciclo de vida de uma funcionalidade

Toda funcionalidade do Audio Copilot percorre um ciclo de vida completo:

```text
Ideia
  ↓
Definição de domínio e Model
  ↓
Repository port e schema
  ↓
Service / Command / Query
  ↓
Dialog / Component
  ↓
Page / ViewModel
  ↓
Testes
  ↓
Documentação e decisão arquitetural
  ↓
Release
  ↓
Observação, feedback e evolução
```

Cada etapa tem uma responsabilidade:

- **Ideia:** define o problema do operador e o resultado esperado.
- **Domínio e Model:** cria o vocabulário, as entidades, estados e invariantes.
- **Repository e schema:** define como o dado será guardado e recuperado.
- **Service:** transforma a intenção num caso de uso executável.
- **Dialog/Component:** recolhe dados ou decisões de forma segura.
- **Page/ViewModel:** integra a funcionalidade ao fluxo de navegação.
- **Testes:** comprovam regras, integração e comportamento visual essencial.
- **Documentação/ADR:** regista a decisão para que o módulo possa ser mantido.
- **Release:** disponibiliza a capacidade com versão e notas de mudança.
- **Observação:** recolhe erros, desempenho, feedback do operador e oportunidades de evolução.

Uma funcionalidade não é concluída quando o código compila. É concluída quando pode ser utilizada, testada, explicada, documentada, lançada e evoluída dentro das regras desta arquitetura.

A partir deste ponto, os sete resultados obrigatórios são:

1. vocabulário e entidades definidos;
2. persistência ou port definido;
3. caso de uso executável;
4. implementação técnica conectada ao container;
5. interface, quando aplicável;
6. testes reproduzíveis;
7. documentação atualizada.

## 13.2 Operação segura

7. Toda alteração de mixer é um command.
8. Todo command crítico passa por `AuthorizationPolicy`.
9. Toda ação executada cria uma entrada de auditoria.
10. Toda recomendação possui explicação, confiança, validade e evidências.
11. O modo de operação limita o que o sistema pode fazer.
12. O sistema deve poder parar a automação sem perder o controle manual.
13. O operador deve conseguir desfazer alterações suportadas.

## 13.3 Estado e sincronização

14. Desired state e observed state são armazenados separadamente.
15. Alterações externas nunca são sobrescritas silenciosamente.
16. Mensagens da mesa são normalizadas antes de entrar no domínio.
17. O estado de conexão possui ciclo de vida explícito: disconnected, connecting, connected, degraded, reconnecting, failed.
18. O simulator cumpre o mesmo port que a Ui24R.

## 13.4 Dados e evolução

19. SQLite é a fonte de verdade das entidades.
20. JSON é usado para configuração, templates e exportações portáteis.
21. Todos os schemas persistidos possuem versão.
22. Migrations são obrigatórias para alterações incompatíveis.
23. Dados do utilizador não entram em `resources/` nem no código.
24. Backups devem ser restauráveis e testados.

## 13.5 Interface

25. Pages não acedem diretamente aos repositories.
26. Dialogs devolvem DTOs/commands e não persistem.
27. ViewModels projetam estado para a UI.
28. A UI diferencia informação observada, desejada, recomendada e executada.
29. Alertas têm severidade, origem, estado e ação possível.
30. O console deve continuar utilizável quando a IA está desligada.

## 13.6 Qualidade

31. Cada módulo possui testes unitários e de contrato.
32. Hardware real não é requisito para testes de aplicação.
33. Logs técnicos e auditoria de negócio são distintos.
34. Novos módulos precisam de documentação e ADR quando alteram fronteiras.
35. `__pycache__`, logs locais, bases locais e segredos não são artefactos de fonte.

---

# 14. Checklist de Conformidade

Este checklist verifica se uma implementação segue a arquitetura oficial.

## Núcleo da aplicação

- [ ] O bootstrap monta a aplicação através de um container.
- [ ] Existe um namespace único de Python.
- [ ] Settings e paths são centralizados.
- [ ] Logging é inicializado antes dos handlers.
- [ ] A aplicação consegue iniciar em modo simulator.

## Domínio

- [ ] Entidades não dependem de Qt, SQLite, rede ou filesystem.
- [ ] Agregados têm limites de consistência definidos.
- [ ] Estados inválidos são rejeitados.
- [ ] Desired/Observed state são separados.
- [ ] Commands e eventos usam tipos estáveis.

## Application

- [ ] Cada ação relevante possui command e handler.
- [ ] Queries não alteram estado.
- [ ] Policies são invocadas antes de comandos de hardware.
- [ ] Unit of Work cobre alterações transacionais.
- [ ] DTOs isolam UI e domínio.

## Persistência

- [ ] SQLite possui migrations.
- [ ] Repositories são ports + adapters.
- [ ] Templates são validados e versionados.
- [ ] JSON usa schema e escrita atómica.
- [ ] Backups podem ser restaurados.

## Interface

- [ ] Existem Pages para dashboard, recursos, planejamento, preparação e console.
- [ ] Dialogs não persistem diretamente.
- [ ] ViewModels não conhecem detalhes de storage.
- [ ] Estados de conexão e conflito são visíveis.
- [ ] IA pode ser desativada sem quebrar a operação manual.

## Integração

- [ ] `MixerGateway` é implementado pelo simulator.
- [ ] `MixerGateway` é implementado pela Ui24R.
- [ ] Protocolo externo é isolado em parser/mapper/session.
- [ ] Há timeout, reconexão, heartbeat e confirmação.
- [ ] Mensagens desconhecidas não derrubam a sessão.

## IA e segurança

- [ ] Contexto é versionado.
- [ ] Recomendações são explicáveis.
- [ ] Confiança e risco são apresentados.
- [ ] Autorização é testada por modo.
- [ ] Todas as decisões são auditadas.

## Entrega

- [ ] Lint, type-check e testes executam num ambiente limpo.
- [ ] Recursos referenciados existem.
- [ ] Não há paths duplicados ou hardcoded.
- [ ] Documentação do módulo está atualizada.
- [ ] O fluxo principal pode ser demonstrado sem mesa real.

---

# 15. Ajustes Recomendados e Plano de Evolução

Esta seção não é uma lista de defeitos. É a ordem recomendada para transformar a base atual na arquitetura oficial.

## Fase A — Núcleo executável

Objetivo: estabelecer uma aplicação iniciável e testável.

Entregas:

- namespace e `pyproject.toml`;
- settings, paths, logging e bootstrap;
- container de dependências;
- event bus, command bus e query bus;
- `BaseEntity`, IDs, clock, errors e Result;
- configuração de teste e CI.

Critério: a aplicação inicia, executa um caso de uso simples e termina sem depender da mesa.

## Fase B — Domínio e persistência

Objetivo: tornar entidades e dados confiáveis.

Entregas:

- agregados de configuração, biblioteca e planejamento;
- schema SQLite e migrations;
- Unit of Work;
- repositories principais;
- mappers e DTOs;
- criação de projeto a partir de template;
- backup e restauração.

Critério: é possível criar pessoa, equipamento, preset, projeto e evento; fechar e reabrir a aplicação sem perder dados.

## Fase C — Primeiro vertical slice de UI

Objetivo: entregar valor funcional antes da operação ao vivo.

Entregas:

- `DashboardPage`;
- `ResourcesPage`;
- `ProjectsPage`;
- `EventsPage`;
- dialogs de cadastro;
- `PreparationPage`;
- design system e temas.

Critério: um operador consegue configurar uma programação e preparar um evento pela interface.

## Fase D — Simulator e contrato de mixer

Objetivo: desenvolver operação sem depender do equipamento.

Entregas:

- `MixerGateway`;
- snapshots, canais, fader, mute, gain, EQ, compressor, gate, AUX, FX e cenas no simulator;
- cenários de desconexão, atraso, conflito e alteração externa;
- `OperationStateStore`;
- histórico de alterações.

Critério: o console pode ser demonstrado e testado com comportamento determinístico.

## Fase E — Ui24R real

Objetivo: substituir o simulator pelo primeiro adapter de hardware.

Entregas:

- sessão HTTP/WebSocket;
- parser e mapper tipados;
- handshake e carregamento inicial;
- heartbeat;
- reconexão;
- confirmação e tratamento de mensagens desconhecidas;
- testes de contrato baseados em fixtures e gravações de protocolo.

Critério: a integração real pode ser ativada sem alterar Pages, domínio ou services.

## Fase F — Operação ao vivo e áudio

Objetivo: suportar ensaio e culto com rastreabilidade.

Entregas:

- modos de operação;
- console ao vivo;
- liturgia navegável;
- alertas;
- medidores;
- gravação, buffer, markers, replay e exportação;
- relatórios pós-evento.

Critério: uma sessão completa pode ser preparada, executada, gravada, finalizada e auditada.

## Fase G — IA assistida

Objetivo: introduzir inteligência sem comprometer a segurança.

Entregas:

- Context Builder;
- Rule Engine;
- Recommendation Engine;
- Confidence Engine;
- Explanation Engine;
- Safety Engine;
- feedback do operador;
- histórico de recomendações.

A primeira versão da IA deve ser read-only e trabalhar no modo Assistido.

Critério: a IA apresenta uma sugestão útil, explica porquê, mostra evidências e não altera a mesa sem uma ação explícita do operador.

## Fase H — Automação controlada e integrações

Objetivo: expandir a autonomia gradualmente.

Entregas:

- semiautomático por capability;
- políticas de limites;
- rollback;
- mobile/API local;
- OBS, ProPresenter, iluminação;
- múltiplas mesas;
- multi-igrejas;
- plataforma de desenvolvedores.

Critério: cada integração usa um adapter versionado e não cria acoplamento ao núcleo.

## 15.1 Matriz de prioridade

| Capacidade | Depende de | Pode avançar antes da IA? |
|---|---|---|
| Cadastro e biblioteca | domínio + storage | Sim |
| Planejamento de eventos | repositories + application | Sim |
| Console simulator | MixerGateway + state | Sim |
| Ui24R real | gateway + protocolo | Sim |
| Gravação | áudio + sessão | Sim |
| IA de recomendação | contexto + histórico + segurança | Depois do núcleo |
| Automação IA | policy + auditoria + rollback | Última etapa |
| Mobile | application/API estável | Depois do console |
| Integrações externas | ports e eventos estáveis | Depois do núcleo |

---

# 16. Arquitetura Oficial v1.0

## 16.1 Declaração

A Arquitetura Oficial do Audio Copilot é um **modular monolith desktop, orientado a casos de uso e eventos, com domínio independente de hardware, persistência SQLite versionada, interface composta por Pages/Dialogs/ViewModels, integração de mixer por Gateway, simulator compatível e inteligência artificial governada por políticas de segurança e autorização do operador**.

## 16.2 Contratos oficiais

### `MixerGateway`

```python
class MixerGateway(Protocol):
    def connect(self, endpoint: MixerEndpoint) -> ConnectionResult: ...
    def disconnect(self) -> None: ...
    def connection_state(self) -> ConnectionState: ...
    def snapshot(self) -> MixerSnapshot: ...
    def send(self, command: MixerCommand) -> CommandResult: ...
    def subscribe(self, listener: MixerEventListener) -> Subscription: ...
```

### `AudioGateway`

```python
class AudioGateway(Protocol):
    def start_capture(self, request: CaptureRequest) -> RecordingHandle: ...
    def stop_capture(self, handle: RecordingHandle) -> RecordingResult: ...
    def levels(self) -> list[AudioLevel]: ...
    def playback(self, recording_id: str, position: float) -> None: ...
```

### `AiRecommendationEngine`

```python
class AiRecommendationEngine(Protocol):
    def recommend(self, context: AiContext) -> list[AiRecommendation]: ...
```

### `AuthorizationPolicy`

```python
class AuthorizationPolicy(Protocol):
    def decide(
        self,
        actor: Actor,
        mode: OperationMode,
        command: OperationCommand,
        context: OperationContext,
    ) -> AuthorizationDecision: ...
```

## 16.3 Eventos oficiais

Eventos são factos que já ocorreram:

```text
ProjectCreated
EventPlanned
ParticipantAssigned
PreparationStarted
ChecklistItemCompleted
MixerConnected
MixerDisconnected
ObservedStateUpdated
DesiredStateChanged
ChannelParameterChanged
SceneApplied
AlertRaised
AlertAcknowledged
RecordingStarted
RecordingFinished
AiRecommendationCreated
AiRecommendationAccepted
AiRecommendationRejected
OperationSessionStarted
OperationSessionFinished
```

Eventos não são comandos. `ApplySceneCommand` é uma intenção; `SceneApplied` é o facto posterior à execução confirmada.

## 16.4 Auditoria oficial

`AuditRecord` deve possuir:

```text
id
occurred_at
actor_id
actor_type
source                 manual | ai | system | import | integration
correlation_id
session_id
event_id
command_type
entity_type
entity_id
before_state
after_state
reason
recommendation_id
result
error_code
```

A auditoria deve ser append-only. Correções são novos registos, não alterações silenciosas dos registos anteriores.

## 16.5 Arquitetura da IA

```text
Context Sources
  ├── evento e liturgia
  ├── canais e recursos
  ├── estado observado
  ├── histórico
  ├── telemetria
  └── preferências
        ↓
Context Builder
        ↓
Feature/Signal Normalizer
        ↓
Rule Engine + Recommendation Engine
        ↓
Confidence Engine
        ↓
Explanation Engine
        ↓
Safety Engine
        ↓
AiRecommendation
        ↓
Operator / Authorization Policy
```

A IA deve ser modular. Regras determinísticas de clipping, ausência de sinal e limites podem existir antes de modelos estatísticos. Cada recomendação informa a versão do engine e os dados que suportaram a conclusão.

## 16.6 Arquitetura do simulator

O simulator não é um mock superficial. Ele deve modelar:

- canais e parâmetros;
- cenas e snapshots;
- estado de conexão;
- mensagens assíncronas;
- medidores;
- alterações externas;
- latência;
- perdas e reconexão;
- capacidades do mixer;
- fixtures reproduzíveis.

O simulator é o ambiente oficial de desenvolvimento e testes do console, da IA e dos fluxos de preparação.

## 16.7 Critérios de aceitação da arquitetura

A arquitetura está operacionalmente pronta quando um ambiente limpo consegue:

1. instalar e iniciar o Audio Copilot;
2. criar ou restaurar o storage;
3. carregar templates;
4. criar projeto, evento e sessão;
5. usar simulator sem hardware;
6. configurar desired state;
7. visualizar observed state;
8. aplicar uma cena pelo fluxo oficial;
9. registar alteração e auditoria;
10. produzir alerta e recomendação explicável;
11. gravar e consultar uma sessão;
12. executar os testes automatizados;
13. conectar o adapter Ui24R sem alterar o domínio;
14. exportar e restaurar os dados essenciais.

## 16.8 Decisão final

O documento **Audio Copilot IPP — Arquitetura Oficial — I-070 — Consolidação da Modelagem — Versão 1.0** é a referência normativa da arquitetura do produto. A partir desta versão, o Audio Copilot deve ser desenvolvido pela arquitetura, não pela simples expansão da árvore de ficheiros. Cada novo módulo precisa de declarar:

- contexto a que pertence;
- entidade ou agregado que manipula;
- commands e queries;
- events emitidos;
- repository e schema;
- Page/Dialog/ViewModel, se houver interface;
- port de integração, se houver tecnologia externa;
- testes unitários, de integração e de contrato;
- impacto nos modos Manual, Assistido, Semiautomático e Automático.

Esta é a arquitetura oficial que permite ao Audio Copilot crescer da configuração inicial da IPP para uma plataforma de IA, simulador, operação ao vivo, mobile e integrações sem perder o controle operacional, a explicabilidade e a capacidade de evolução.

**Fim da Arquitetura Oficial do Audio Copilot IPP — I-070 — v1.0**
