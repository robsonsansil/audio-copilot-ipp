# Audio Copilot IPP — Roadmap de Desenvolvimento

---

# FASE 1 — Fundação  ✅ (Concluído)

## I-001 até I-059

Arquitetura base do sistema.

### Principais entregas

- Estrutura do projeto
- Banco de dados SQLite
- Models
- Repositories
- Componentes reutilizáveis
- BaseModel
- DataTable
- Toolbar
- SearchBar
- Dialogs
- Menu de contexto
- Templates
- Navegação
- Biblioteca inicial
- Infraestrutura de CRUD reutilizável (`CrudPage`)

**Status:** ✅ Concluída.

---

# FASE 2 — Modelagem do Sistema ✅ (Concluído)

## I-060 até I-079 ✅ (Concluído)

Nesta fase são implementadas as entidades principais do Audio Copilot IPP.

A infraestrutura criada na Fase 1 passa a ser reutilizada por todos os módulos.

---

# I-060 — Perfis ✅ (Concluído)

Implementação completa do gerenciamento de perfis.

### Funcionalidades

- Model
- Banco de dados
- Repository
- Dialog
- Página (`ProfilesPage`)
- CRUD (utilizando `CrudPage`)
- Pesquisa
- Duplicação
- Exclusão

---

# I-061 — Canais ✅ (Concluído)

Implementação dos canais de áudio.

### Funcionalidades

- Numeração
- Nome
- Cor
- Grupo
- Tipo de entrada
- Associação de Perfil
- Associação de Dispositivo

---

# I-062 — Projetos ✅ (Concluído)

Representam modelos permanentes de configuração.

### Exemplos

- Culto Domingo
- Casamento
- Conferência
- Ensaio
- Evento Externo

---

# I-063 — Eventos ✅ (Concluído)

Cada execução de um projeto.

Exemplo

Projeto

```text
Culto Domingo
```

Evento

```text
16/11/2026
```

Cada evento armazenará:

- canais
- perfis utilizados
- cenas
- snapshots
- operadores
- observações

---

# I-064 — Equipamentos ✅ (Concluído)

Cadastro de todos os equipamentos utilizados pelo sistema.

### Exemplos

- Microfones
- Instrumentos
- DI Box
- Interfaces de áudio
- Notebooks
- Tablets
- Playback
- Sistemas sem fio
- Caixas de som
- Monitores
- Fones In Ear
- Demais equipamentos utilizados em eventos

---

# I-065 — Biblioteca Avançada ✅ (Concluído)

Expansão da Biblioteca de Presets.

### Funcionalidades

- Pesquisa avançada
- Filtros
- Favoritos
- Tags
- Duplicação em lote
- Organização por categorias

---

# I-066 — Categorias ✅ (Concluído)

Centralização das categorias utilizadas pelo sistema.

### Exemplos

- Voz
- Violão
- Baixo
- Bateria
- Playback
- Pastor
- Instrumental

---

# I-067 — Biblioteca de Recursos Visuais ✅ (Concluído)

## Objetivo

Implementar uma biblioteca centralizada de recursos visuais utilizada por todo o Audio Copilot IPP.

Esta biblioteca será responsável por organizar e disponibilizar imagens, ícones e demais elementos gráficos utilizados pela interface, garantindo padronização, reutilização e facilidade de manutenção.

---

# Objetivos da Sprint

- Criar uma estrutura única para armazenamento dos recursos visuais.
- Padronizar todos os ícones utilizados na interface.
- Organizar imagens por categoria.
- Facilitar futuras alterações de identidade visual.
- Preparar a infraestrutura para suporte a temas (Dark/Light).

---

# Estrutura de Diretórios

```text
resources/
│
├── icons/
│   ├── actions/
│   ├── sidebar/
│   ├── toolbar/
│   └── status/
│
├── images/
│   ├── instruments/
│   ├── microphones/
│   ├── equipments/
│   ├── logos/
│   └── backgrounds/
│
└── themes/
    ├── dark/
    └── light/
```

---

# Conteúdo

## Instrumentos

Imagens representativas de instrumentos musicais utilizados pelo sistema.

### Conteúdo

- Violão
- Guitarra
- Baixo
- Teclado
- Piano
- Cajón
- Bateria
- Percussão
- Violino
- Saxofone
- Trompete
- Flauta
- Playback
- Coral

---

## Microfones

Biblioteca de imagens para diferentes tipos de microfones.

### Conteúdo

- Dinâmico
- Condensador
- Headset
- Lapela
- Gooseneck
- Sem fio
- Púlpito

---

## Equipamentos

Imagens dos principais equipamentos utilizados em sistemas de sonorização.

### Conteúdo

- Mesa Digital
- Stage Box
- Interface de Áudio
- Amplificador
- Caixa PA
- Monitor
- Subwoofer
- Direct Box (DI)
- Compressor
- Equalizador
- Processador
- Rack
- Notebook
- Tablet

---

## Cabos e Conectores *(Opcional)*

Biblioteca para conexões utilizadas em áudio.

### Conteúdo

- XLR
- P10
- P2
- SpeakON
- USB
- HDMI
- Rede
- Energia

---

## Logos

Logotipos utilizados pelo sistema.

### Conteúdo

- Audio Copilot IPP
- Biblioteca Inteligente
- Ui24R
- Projetos
- Eventos
- Equipamentos
- Presets

---

## Ícones

Ícones padronizados para utilização em toda a interface.

### Conteúdo

#### Ações

- Novo
- Editar
- Excluir
- Duplicar
- Salvar
- Cancelar
- Atualizar
- Pesquisar

#### Status

- Favorito
- Ativo
- Inativo
- Online
- Offline
- Sincronizado
- Erro
- Aviso

#### Sistema

- Configurações
- Biblioteca
- Mixer
- Canal
- Projeto
- Evento
- Equipamento
- Preset
- Inteligência Artificial
- Backup

---

# Benefícios

Ao final desta sprint, o Audio Copilot IPP possuirá uma infraestrutura visual padronizada, permitindo:

- reutilização de recursos gráficos;
- maior organização do projeto;
- facilidade de manutenção;
- consistência visual entre todas as telas;
- preparação para novos temas e futuras evoluções da interface.

---

# Critérios de Conclusão

- Estrutura de diretórios criada.
- Recursos organizados por categoria.
- Ícones padronizados.
- Logos centralizados.
- Imagens catalogadas.
- Biblioteca pronta para utilização pelos componentes da interface.   

# I-068 — Templates ✅ (Concluído)

Modelos reutilizáveis.

Exemplos

- Projeto padrão
- Evento padrão
- Biblioteca inicial
- Perfil padrão

---

# I-069 — Estrutura de Arquivos ✅ (Concluído)

Organização do armazenamento do projeto.

### Inclui

- Diretórios
- Recursos
- Configurações
- Cache
- Dados do usuário

---

# I-070 — Consolidação da Modelagem ✅ (Concluído)

Revisão completa da arquitetura da Fase 2.

### Objetivos

- Padronização dos Models
- Padronização dos Repositories
- Padronização dos Dialogs
- Padronização das Pages
- Revisão geral da arquitetura

---

I-071 até I-079

Fase contínua de estabilização.

Os itens desta etapa não possuem ordem fixa.
Serão executados sempre que um módulo atingir maturidade suficiente.

Objetivos:

- Refatorações
- Otimizações
- Padronização visual
- Padronização de mensagens
- Testes
- Correções
- Melhorias de usabilidade

---

# FASE 3 — Inteligência ✅ (Concluído)

## I-080 até I-099

Nesta fase nasce a inteligência do Audio Copilot IPP.

O objetivo desta fase não é desenvolver uma Inteligência Artificial conversacional, mas construir uma plataforma de conhecimento capaz de analisar, validar, diagnosticar e recomendar melhorias em sistemas de sonorização.

Toda a inteligência será independente do fabricante da mesa de som, permitindo reutilização com Soundcraft Ui24R, Behringer X32, Yamaha, Allen & Heath e futuros equipamentos suportados.

A IA conversacional será construída posteriormente utilizando esta base de conhecimento.

---

# I-081 — Base de Conhecimento ✅ (Concluído)

Implementação da Base Oficial de Conhecimento do Audio Copilot IPP.

A Base de Conhecimento será responsável por armazenar todo o conhecimento técnico utilizado pela Engine de Diagnóstico.

Todo o conhecimento será desacoplado do código da aplicação, permitindo atualização, expansão e reutilização sem necessidade de alterar a Engine.

---

## Objetivos

- Centralizar o conhecimento técnico do projeto.
- Fornecer dados para a Engine de Diagnóstico.
- Permitir geração de recomendações.
- Servir de base para a IA Conversacional.
- Facilitar a expansão para novos equipamentos e fabricantes.

---

## Conteúdo

A Base de Conhecimento poderá conter informações sobre:

- Microfones
- Instrumentos
- Equalização
- Compressão
- Gate
- Phantom Power
- Ganho
- Auxiliares
- Monitores
- PA
- Feedback (Microfonia)
- FX
- Vozes
- Ambientes
- Tipos de Evento
- Boas Práticas

---

## Organização

Os conhecimentos serão organizados por categorias, utilizando arquivos estruturados.

Exemplo:

```text
knowledge/
    microphones/
    instruments/
    equalization/
    compressor/
    gate/
    gain/
    phantom/
    aux/
    monitors/
    feedback/
    events/
    best_practices/
```

---

## Formato

Inicialmente toda a Base de Conhecimento será armazenada em arquivos JSON, permitindo fácil manutenção e expansão.

A Engine deverá carregar essas informações através do `KnowledgeRepository`, permanecendo totalmente desacoplada dos arquivos físicos.

---

## Resultado Esperado

Ao final desta etapa, o Audio Copilot possuirá uma Base de Conhecimento estruturada, independente do código da aplicação e preparada para alimentar toda a plataforma de inteligência nas próximas fases.

---

# I-082 — Validador ✅ (Concluído)

## Objetivo

Implementar o mecanismo responsável por validar configurações da mesa de som e gerar diagnósticos técnicos.

O validador deverá analisar o estado atual da Soundcraft Ui24R (ou um snapshot da configuração), identificar inconsistências, classificá-las por severidade e produzir recomendações baseadas na Base de Conhecimento.

---

# Exemplos de validação ✅ (Concluído)

## Entrada

- Phantom ligado em canal inadequado;
- Canal clipando;
- Ganho excessivo;
- Ganho insuficiente;
- Polaridade invertida;
- Hi-Z configurado incorretamente.

---

## Equalização

- HPF desligado para voz;
- LPF inadequado;
- Graves excessivos;
- Médios excessivos;
- Agudos exagerados.

---

## Gate

- Threshold muito alto;
- Attack inadequado;
- Release muito curto;
- Hold inadequado;
- Gate utilizado onde não deveria.

---

## Compressor

- Ratio excessivo;
- Attack inadequado;
- Release inadequado;
- Threshold incompatível;
- Makeup Gain exagerado.

---

## Roteamento

- Canal sem LR;
- Auxiliar sem envio;
- Monitor sem retorno;
- FX sem retorno;
- Canal sem saída.

---

## Mixagem

- Auxiliar clipando;
- Master clipando;
- FX desbalanceado;
- Panorama incoerente.

---

# Resultado da Validação

Cada problema identificado deverá gerar um objeto `DiagnosticResult`.

Exemplo:

```text
Problema:
    Phantom Power ligado em microfone dinâmico.

Categoria:
    Phantom Power

Severidade:
    WARNING

Explicação:
    Microfones dinâmicos normalmente não necessitam
    Phantom Power.

Sugestão:
    Desligar o Phantom Power deste canal,
    salvo quando houver Direct Box ativo
    ou equipamento que necessite alimentação.

Conhecimento relacionado:
    dynamic_microphone
    phantom_power
```

---

# Arquitetura

```text
                 Snapshot da Ui24R
                        │
                        ▼
              Diagnostic Engine
                        │
                        ▼
                 Validation Engine
                        │
          ┌─────────────┴─────────────┐
          ▼                           ▼
 Phantom Validator            Gain Validator
          ▼                           ▼
 Compressor Validator          EQ Validator
          ▼                           ▼
 Routing Validator            Gate Validator
          │
          ▼
             Knowledge Service
                    │
                    ▼
             DiagnosticResult
```

Cada validador será responsável por apenas um conjunto de regras.

Essa abordagem evita uma classe gigantesca contendo centenas de condicionais e facilita a manutenção e a evolução do projeto.

---

# Estrutura prevista

```text
src/
└── ai/
    ├── validators/
    │   ├── base_validator.py
    │   ├── phantom_validator.py
    │   ├── gain_validator.py
    │   ├── gate_validator.py
    │   ├── compressor_validator.py
    │   ├── eq_validator.py
    │   ├── routing_validator.py
    │   └── mix_validator.py
    │
    ├── models/
    │   ├── validation_rule.py
    │   └── validation_result.py
    │
    └── engine/
        └── validation_engine.py
```

---

# Fluxo de funcionamento

```text
Snapshot da Mesa
        │
        ▼
Validation Engine
        │
        ├────────► Phantom Validator
        ├────────► Gain Validator
        ├────────► EQ Validator
        ├────────► Gate Validator
        ├────────► Compressor Validator
        ├────────► Routing Validator
        └────────► Mix Validator
                    │
                    ▼
          Lista de DiagnosticResult
                    │
                    ▼
          Knowledge Service
                    │
                    ▼
      Explicações e Recomendações
```

---

# Benefícios

- Arquitetura modular;
- Alta escalabilidade;
- Baixo acoplamento;
- Fácil manutenção;
- Fácil criação de novos validadores;
- Reaproveitamento da Base de Conhecimento (I-081);
- Compatível com futuras versões da IA do Audio Copilot IPP.

---

# Entregas do I-082

- Implementação do `ValidationEngine`;
- Implementação do `BaseValidator`;
- Implementação dos validadores especializados;
- Modelos `ValidationRule` e `ValidationResult`;
- Integração com `KnowledgeService`;
- Testes unitários completos;
- Testes de integração do mecanismo de validação.

---

# Critério de Conclusão

O I-082 será considerado concluído quando:

- todos os validadores estiverem implementados;
- o mecanismo produzir objetos `DiagnosticResult`;
- as recomendações utilizarem a Base de Conhecimento do I-081;
- todos os testes unitários estiverem aprovados;
- o mecanismo puder ser expandido sem alteração das classes existentes, apenas adicionando novos validadores.

# Roadmap — Audio Copilot IPP
## Fase 3 — Inteligência Operacional

---

# I-083 — Checklist Inteligente ✅ (Concluído)

Checklist automático executado antes do início de cada evento.

O objetivo é validar se a mesa está pronta para operação, reduzindo falhas antes do início do culto, ensaio ou evento.

O Checklist é totalmente baseado em regras independentes e produz uma lista organizada de pendências.

## Validações

### Canais

- Todos os canais nomeados
- Todos os canais classificados
- Ganho
- HPF
- LPF
- Equalização
- Compressor
- Gate
- Phantom Power
- Polaridade

### Configuração Geral

- Cena carregada
- Presets carregados
- FX configurados
- Entradas habilitadas
- Saídas configuradas

## Resultado

- Problemas encontrados
- Severidade
- Recomendações
- Resumo geral do Checklist

> Nesta Sprint o sistema AUX permanece temporariamente fora do Checklist. O roteamento será tratado em uma etapa específica da arquitetura.

---

# I-084 — Motor de Recomendações ✅ (Concluído)

Sistema responsável por definir como cada tipo de canal deve estar configurado.

Cada tipo de canal possui um **RecommendationProfile**.

Exemplos de recomendações:

- HPF
- Equalizador (habilitado/desabilitado)
- Compressor
- Gate
- Phantom Power
- Polaridade

> O LPF permanece disponível no modelo de domínio, porém sua validação será implementada na Sprint I-088, juntamente com a comparação detalhada das bandas do Equalizador.

Cada recomendação deverá apresentar:

- Configuração atual
- Configuração recomendada
- Motivo
- Impacto esperado

Todo o Checklist utiliza esses perfis como referência.



---

# I-085 — Assistente Técnico ✅ (Concluído)

Implementação da primeira interface conversacional do Audio Copilot.

Nesta Sprint será criado o Assistente Técnico responsável por
responder perguntas utilizando o conhecimento interno do sistema,
sem depender de modelos de IA externos.

O Assistente utilizará:

- Recommendation Registry
- Recommendation Profiles
- Recommendation Engine
- Base de Conhecimento

Nesta Sprint o Assistente responderá perguntas sobre:

- configuração recomendada;
- finalidade de cada processamento;
- motivos das recomendações;
- impactos das alterações;
- boas práticas de operação.

Exemplos

Pergunta

> Meu pastor está com excesso de graves.

Resposta

> Reduza aproximadamente 3 dB em 250 Hz utilizando um filtro
> com Q=1,2.

Pergunta

> Por que o HPF do vocal deve ficar em 100 Hz?

Resposta

> O filtro remove frequências que normalmente não pertencem à voz,
> reduzindo ruídos de palco e efeito de proximidade sem alterar a
> inteligibilidade.

Pergunta

> Por que recebi uma recomendação para habilitar o compressor?

Resposta

> O perfil recomendado para este tipo de canal utiliza compressor
> para controlar a dinâmica, melhorar a inteligibilidade e manter
> um nível de volume mais consistente.

Resultado esperado

- responder perguntas técnicas;
- explicar recomendações geradas pelo sistema;
- reutilizar Recommendation Profiles e Recommendation Engine;
- servir como base para o Copilot Inteligente das próximas Sprints.

---

# I-086 — Diagnóstico de Microfonia ✅ (Concluído)

Primeira Engine especializada em detecção de microfonia.

Nesta Sprint a IA ainda atua como sistema de diagnóstico.

Itens analisados:

- ganho
- frequência crítica
- proximidade do limite de feedback
- HPF
- EQ
- posicionamento do microfone

Resultado:

- frequência provável
- risco
- severidade
- recomendações

---

# I-087 — Diagnóstico de Compressão ✅ (Concluído)

Análise automática dos compressores.

Itens avaliados:

- Threshold
- Ratio
- Attack
- Release
- Makeup Gain
- Bypass
- Configuração recomendada

---

# I-088 — Diagnóstico de Equalização ✅ (Concluído)

Análise automática da resposta em frequência do canal.

Nesta Sprint será implementada a comparação detalhada entre a
configuração atual da mesa e o perfil recomendado, abrangendo
todos os elementos relacionados à resposta em frequência.

Itens avaliados:

- HPF
- LPF
- Equalizador habilitado/desabilitado
- Banda Low
- Banda Low Mid
- Banda High Mid
- Banda High
- Frequência de cada banda
- Ganho de cada banda
- Fator Q de cada banda
- Curva recomendada por tipo de canal

Resultado esperado:

- Identificar diferenças entre a configuração atual e o perfil recomendado.
- Gerar recomendações detalhadas para cada banda do equalizador.
- Avaliar a resposta em frequência completa do canal.

---

# I-089 — Diagnóstico Geral ✅ (Concluído)

Consolidação dos componentes responsáveis pelo diagnóstico de equalização.

## Objetivo

Unificar os mecanismos de análise em um único ponto de entrada (`GeneralDiagnostic`).

## Etapas

- ✅ I-089A — Consolidação da Análise
- ✅ I-089B — Consolidação dos Problemas
- ✅ I-089C — Consolidação das Prioridades
- ✅ I-089D — Consolidação das Recomendações
- ⏸ I-089E — Consolidação do Score de Conformidade *(adiada)*
- ⏸ I-089F — Consolidação do Executive Summary *(adiada)*
- ⏸ I-089G — Geração do Diagnostic Report *(adiada)*

## Status

Parcialmente concluída.

Resultado atual:

- Análise consolidada
- Problemas encontrados
- Severidade
- Prioridades
- Recomendações

---

# I-090 — Padronização da API do Diagnóstico ✅ (Concluído)

Sprint técnica dedicada à padronização das interfaces públicas dos componentes do módulo de diagnóstico.

Esta Sprint não adiciona novas funcionalidades.

Seu objetivo é simplificar a integração entre os componentes existentes.

## Inclui

- Padronização do DiagnosticReport
- Padronização do ExecutiveSummary
- Padronização do ConformityScore
- Padronização do IssuePrioritizer
- Padronização do IntelligentRecommendationEngine

## Objetivos

- reduzir acoplamento
- simplificar integrações
- eliminar conversões desnecessárias
- uniformizar interfaces
- preparar o sistema para a conclusão do Diagnóstico Geral

---

# I-091 — Finalização do Diagnóstico Geral ✅ (Concluído)

Conclusão da Sprint I-089 após a padronização das APIs.

## Inclui

- Consolidação do Score de Conformidade
- Consolidação do Executive Summary
- Geração do Diagnostic Report
- Integração completa do GeneralDiagnostic

Resultado esperado:

- Diagnóstico totalmente consolidado
- Relatório único
- Ponto único de entrada para o sistema de diagnóstico

---

# FASE 4 — Infraestrutura de Consoles

Nesta fase o Audio Copilot deixa de conhecer apenas a Soundcraft Ui24R e passa a possuir uma arquitetura capaz de representar qualquer console digital de áudio.

O objetivo desta fase é criar um modelo interno totalmente independente do fabricante.

Toda a inteligência do sistema passará a trabalhar sobre esse modelo, e não sobre arquivos ou APIs específicas.

---

# I-092 — Modelo de Console ✅ (Concluído)

Implementação da abstração dos consoles digitais.

## Inclui

- Manufacturer
- Console Family
- Console Model
- Firmware
- Console Capabilities
- Hardware Profile
- Hardware Profiles reutilizáveis
- Console Detector
- Identificação automática do console
- Seleção manual como fallback
- Compatibilidade com múltiplos fabricantes

## Objetivos

- abstrair o equipamento físico
- eliminar dependência da Soundcraft Ui
- permitir suporte futuro a novos fabricantes
- detectar automaticamente marca e modelo
- manter compatibilidade com instalação manual
- fornecer uma representação única do hardware para todo o sistema

Nesta Sprint ainda não existe leitura de áudio.

O sistema apenas identifica qual console está sendo utilizado e disponibiliza um modelo interno independente do fabricante.

---

# I-093 — Infraestrutura de Barramentos de Áudio ✅ (Concluído)

Implementação da infraestrutura de barramentos do console.

Todos os caminhos de áudio passam a ser representados por um modelo interno único, independente do fabricante.

## Inclui

- modelo de barramentos
- tipos de barramento
- nomes
- grupos
- modos de envio
- Pre/Post
- mute
- níveis
- leitura dos barramentos
- identificação automática dos barramentos disponíveis
- normalização do estado do console
- abstração independente do fabricante

## Tipos suportados

- Main LR
- AUX
- Matrix
- Broadcast
- Recording
- Streaming
- Headphones
- Hardware Outputs

## Objetivos

- representar qualquer barramento de áudio
- desacoplar o sistema do fabricante
- preparar o motor para leitura do estado do console
- criar um modelo interno único para qualquer console

Nesta Sprint a IA ainda não interfere automaticamente.

---

# I-094 — Sistema de Destinos de Monitoramento ✅ (Concluído)

Modelagem dos destinos de monitoramento associados aos barramentos de áudio.

Cada destino possuirá seu próprio perfil.

## Exemplos

- Monitor Pastor
- Monitor Vocal
- Monitor Banda
- In-ear Individual
- In-ear Compartilhado
- Side Fill
- Cue Monitor

## Cada destino possuirá

- RecommendationProfile
- Nome
- Tipo
- Prioridade
- Destino físico
- Saída utilizada
- Barramento associado

## Objetivos

- compreender para onde cada destino envia áudio
- permitir recomendações específicas
- representar diferentes configurações entre fabricantes

---

# I-095 — Sistema de Processadores ✅ (Concluído)

Representação dos processamentos disponíveis em cada console.

## Inclui

- Equalizador
- Compressor
- Gate
- De-Esser
- FX
- Reverb
- Delay
- Chorus
- FX Sends
- FX Returns
- Bypass
- identificação automática dos recursos disponíveis
- normalização dos processadores entre fabricantes

## Objetivos

- compreender os recursos existentes
- abstrair diferenças entre fabricantes
- preparar o motor de diagnóstico
- criar um modelo interno único para todos os processadores

---

# I-096 — Sistema de Roteamento ✅ (Concluído)

Primeira representação completa do fluxo do áudio.

O sistema conhecerá

- Main LR
- AUX
- Matrix
- FX
- USB
- Broadcast
- Recording
- Headphones
- Hardware Outputs

## Nova capacidade

Leitura automática do roteamento existente.

O sistema deixa de depender de configuração manual.

O roteamento passa a ser representado internamente por um **Grafo Direcionado Acíclico (DAG)** sempre que possível, permitindo rastrear caminhos completos do áudio, identificar dependências e realizar diagnósticos automáticos.

A partir desta Sprint o Audio Copilot passa a enxergar caminhos completos do áudio.

---

# I-097 — Console Discovery Engine

## Objetivo

A **Console Discovery Engine** é a primeira etapa executada após a conexão com um console de áudio.

Sua responsabilidade é descobrir automaticamente toda a estrutura disponível no equipamento e construir um **Console Model**, que será utilizado por todas as demais camadas do Audio Copilot IPP.

A partir desse momento, toda a IA passa a trabalhar exclusivamente sobre o **Console Model**, tornando-se independente do fabricante do console.

---

# M1 — Infraestrutura da Discovery Engine ✅

## Objetivo

Criar toda a infraestrutura base da Discovery Engine.

## Entregas

- ConsoleInfo
- ConsoleCapabilities
- ConsoleModel
- DiscoveryReport
- DiscoveryException
- ManufacturerAdapter
- ManufacturerRegistry
- ConsoleDiscoveryEngine
- suíte completa de testes

## Critérios de conclusão

- infraestrutura criada
- testes unitários implementados
- cobertura superior a 90%

**Status:** ✅ Concluído

---

# M2 — Identificação do Console

## Objetivo

Identificar automaticamente o console conectado.

## Entregas

- localizar o ManufacturerAdapter adequado
- conectar ao console
- identificar fabricante
- identificar modelo
- identificar versão do firmware
- preencher o ConsoleInfo
- atualizar o ConsoleModel

## Resultado esperado

O sistema conhece exatamente qual console está conectado.

---

# M3 — Descoberta dos Barramentos

## Objetivo

Descobrir todos os barramentos disponíveis utilizando a infraestrutura já existente do módulo Routing.

## Entregas

Integração com:

- AudioBusDetector
- AudioBusMapper
- AudioBusRepository

Popular o ConsoleModel com:

- Main
- AUX
- Matrix
- FX
- Broadcast
- Recording
- Hardware Outputs
- Headphones

## Resultado esperado

O ConsoleModel passa a conhecer toda a estrutura de barramentos do console.

---

# M4 — Descoberta do Routing

## Objetivo

Construir o grafo completo de roteamento do console.

## Entregas

Integração com:

- RouteDetector
- RouteMapper
- RouteRepository
- RoutingGraph

## Resultado esperado

Toda conexão entre entradas, saídas e barramentos passa a estar representada no ConsoleModel.

---

# M5 — Descoberta dos Processadores

## Objetivo

Descobrir todos os processadores disponíveis no console.

## Entregas

Integração com:

- ProcessorDetector
- ProcessorMapper
- ProcessorRepository

Descobrir:

- Equalizadores
- Compressores
- Gates
- HPF
- LPF
- demais processadores suportados

## Resultado esperado

Todos os processadores disponíveis passam a integrar o ConsoleModel.

---

# M6 — Recursos Específicos do Fabricante

## Objetivo

Permitir que cada fabricante acrescente recursos próprios à Discovery.

## Exemplos

- Soundcraft
- Yamaha
- Behringer
- Allen & Heath

Cada ManufacturerAdapter poderá adicionar:

- recursos exclusivos
- capacidades específicas
- funcionalidades proprietárias

## Resultado esperado

A Discovery passa a ser extensível para qualquer fabricante suportado.

---

# M7 — Consolidação da Discovery

## Objetivo

Construir o ConsoleModel definitivo.

## Fluxo

```text
Conexão

↓

Identificação do Console

↓

Discovery dos Barramentos

↓

Discovery do Routing

↓

Discovery dos Processadores

↓

Recursos Específicos do Fabricante

↓

ConsoleModel
```

## Resultado esperado

Ao final da Discovery Engine, o sistema possuirá uma representação completa do console conectado, contendo:

- fabricante
- modelo
- firmware
- barramentos
- roteamento
- processadores
- recursos específicos do fabricante

Esse modelo será utilizado por todas as demais etapas do Audio Copilot IPP, eliminando dependências diretas do hardware e tornando a IA independente do fabricante.

---

# I-098 — Audio Signal Graph Engine

Nova Engine responsável por transformar o **Console Model** em um grafo completo do fluxo de áudio.

Ela conhecerá

- canais
- barramentos
- processadores
- roteamentos
- saídas
- caixas
- monitores
- subwoofers
- in-ear
- broadcast
- gravação
- USB
- hardware outputs

## Objetivos

- reconstruir automaticamente toda a topologia do console
- criar um grafo completo do sistema
- representar dependências entre todos os elementos
- funcionar com qualquer fabricante suportado

A IA deixa de analisar apenas canais.

Agora ela compreende toda a arquitetura do sistema de áudio.

---

# I-099 — Diagnóstico de Rotas

Cada rota passa a possuir diagnóstico próprio.

## Exemplos

### Exemplo 1

Microfone

↓

Pré

↓

HPF

↓

EQ

↓

Compressor

↓

Main LR

↓

PA

### Exemplo 2

Microfone

↓

Pré

↓

HPF

↓

EQ

↓

Compressor

↓

Aux 8

↓

Monitor

## O diagnóstico considera

- origem
- destino
- processamento
- ambiente
- estado atual do console
- consistência do roteamento
- dependências entre rotas

## Auditoria automática

- canais sem destino
- barramentos sem origem
- barramentos sem destino
- barramentos sem utilização
- FX órfãos
- envios inconsistentes
- canais sem nome
- presets incompatíveis
- saídas sem utilização

---

# I-100 — Motor de Monitoramento Contínuo

O Audio Copilot passa a monitorar continuamente o console.

## Fluxo

Leitura

↓

Atualização do Console Model

↓

Atualização do Grafo

↓

Análise

↓

Decisão

↓

Nova leitura

## Fontes de leitura

- Estado do Console
- Snapshot
- WebSocket
- API
- Protocolos suportados

## O sistema monitora

- níveis
- clipping
- feedback
- saturação
- dinâmica
- barramentos
- processadores
- saídas
- alterações de roteamento

## Novas capacidades

- detecção automática de alterações
- atualização contínua da topologia
- sincronização permanente do Console Model

## Objetivo

Antecipar problemas antes que sejam percebidos pelo operador.

---

# I-101 — Sistema de Ações Inteligentes

A IA deixa de apenas recomendar.

Ela passa a atuar diretamente sobre o console.

## Exemplos

- reduzir AUX
- reduzir Main LR
- reduzir Sub
- aplicar notch
- alterar ganho
- alterar compressor
- alterar EQ
- mutar canal
- restaurar configuração

## Toda ação deverá

- ser registrada
- gerar auditoria
- permitir desfazer
- salvar estado anterior

---

# I-102 — Recuperação Inteligente

Após cada intervenção o sistema continua monitorando.

Quando o problema desaparecer

- restaura volumes
- remove notch
- restaura EQ
- restaura compressor
- restaura ganho
- restaura estado anterior quando necessário

Tudo automaticamente.

---

# I-103 — IA Supervisora

Consolidação da inteligência operacional.

## Fluxo permanente

Descobrir

↓

Modelar

↓

Monitorar

↓

Prever

↓

Diagnosticar

↓

Decidir

↓

Executar

↓

Validar

↓

Aprender

## A IA deverá decidir

- apenas alertar
- sugerir
- agir automaticamente

Sempre escolhendo a menor intervenção possível.

## Além disso deverá

- compreender estados completos do console
- comparar estados
- detectar alterações em tempo real
- aprender padrões da igreja
- adaptar-se automaticamente ao fabricante e ao modelo utilizados
- construir conhecimento operacional contínuo sobre o ambiente

---

# Arquitetura Geral

```text
                Console de Áudio
                       │
                       ▼
        Console Discovery Engine
                       │
                       ▼
               Console Model
                       │
                       ▼
           Audio Signal Graph Engine
                       │
                       ▼
              Routing Graph (DAG)
                       │
                       ▼
           Diagnóstico de Rotas
                       │
                       ▼
      Motor de Monitoramento Contínuo
                       │
                       ▼
        Sistema de Ações Inteligentes
                       │
                       ▼
         Recuperação Inteligente
                       │
                       ▼
               IA Supervisora
```

## Fluxo de inicialização

```text
Conectar ao console

↓

Descobrir fabricante

↓

Descobrir modelo

↓

Descobrir firmware

↓

Ler canais

↓

Ler barramentos

↓

Ler processadores

↓

Ler roteamentos

↓

Construir Console Model

↓

Construir Audio Signal Graph

↓

Validar topologia

↓

Iniciar monitoramento contínuo

↓

IA Supervisora
```