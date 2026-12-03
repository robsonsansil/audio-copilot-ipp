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

# I-088 — Diagnóstico de Equalização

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

# I-089 — Diagnóstico Geral

Consolidação de todos os diagnósticos.

Resultado:

- Resumo geral
- Problemas encontrados
- Severidade
- Prioridades
- Recomendações

---

# I-090 — Sistema de Monitoramento (AUX)

Implementação completa do modelo de monitoramento.

Esta Sprint trata exclusivamente dos barramentos AUX.

Inclui:

- modelo de barramentos
- tipos de barramento
- nomes
- grupos
- envios
- Pre/Post
- mute
- níveis

Tipos suportados:

- Monitor de chão
- In-ear
- Side Fill
- Broadcast
- Streaming
- Gravação
- Envio externo

Nesta Sprint a IA ainda não interfere automaticamente.

---

# I-091 — Sistema de Monitores

Especialização dos barramentos AUX.

Cada monitor possuirá seu próprio perfil.

Exemplos:

- Monitor Pastor
- Monitor Vocal
- Monitor Banda
- In-ear Individual
- In-ear Compartilhado

Cada barramento possuirá:

- RecommendationProfile
- Nome
- Tipo
- Prioridade

---

# I-092 — Sistema de FX

Validação dos processadores internos.

Inclui:

- Reverb
- Delay
- Chorus
- FX Sends
- FX Returns
- Bypass

---

# I-093 — Sistema de Roteamento

Primeira representação completa do fluxo do áudio.

O sistema conhecerá:

- Main LR
- AUX
- FX
- Matrix
- USB
- Broadcast
- Gravação

A partir desta Sprint o Audio Copilot deixa de enxergar apenas canais e passa a enxergar caminhos do áudio.

---

# I-094 — Signal Path Engine

Nova Engine responsável por modelar toda a topologia do sistema.

Ela conhecerá:

- canais
- barramentos
- processadores
- saídas
- caixas
- monitores
- subwoofers
- in-ear
- broadcast

Exemplo

```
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
```

Outro exemplo

```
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
```

A IA deixa de analisar apenas canais.

Agora ela analisa rotas.

---

# I-095 — Diagnóstico de Rotas

Cada rota passa a possuir diagnóstico próprio.

Exemplos

```
Mic Pastor
↓

Main LR
↓

PA
```

```
Mic Pastor
↓

Aux 8
↓

Monitor
```

```
Violão
↓

Main LR
↓

Sub
```

O diagnóstico passa a considerar:

- origem
- destino
- processamento
- ambiente

---

# I-096 — Motor de Monitoramento Contínuo

A partir desta Sprint o Audio Copilot passa a funcionar continuamente.

Não existe mais apenas o Checklist.

Existe um monitor permanente.

Fluxo

```
Leitura

↓

Análise

↓

Decisão

↓

Nova leitura
```

O sistema monitora continuamente:

- níveis
- medidores
- clipping
- feedback
- saturação
- compressão
- dinâmica
- barramentos
- saídas

Objetivo:

Antecipar problemas antes que eles sejam percebidos pelo operador.

---

# I-097 — Sistema de Ações Inteligentes

Grande diferencial do Audio Copilot.

A IA deixa de apenas recomendar.

Ela passa a agir.

Exemplos:

- reduzir envio do AUX correto
- reduzir Main LR
- reduzir envio para Sub
- aplicar notch automático
- reduzir ganho
- mutar temporariamente
- alterar compressor
- alterar EQ

Toda ação deverá:

- ser registrada
- poder ser desfeita
- gerar notificação ao operador

---

# I-098 — Recuperação Inteligente

Após agir automaticamente, a IA continua monitorando.

Quando o problema desaparecer:

- restaura os volumes
- remove notch
- restaura EQ
- restaura compressor
- restaura ganho

Tudo automaticamente.

---

# I-099 — IA Supervisora

Consolidação da inteligência operacional.

A IA passa a trabalhar continuamente.

Fluxo permanente

```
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
```

Ela deverá decidir:

- apenas alertar
- sugerir
- agir automaticamente

Sempre escolhendo a menor intervenção possível.

---

# FASE 4 — Simulador

## I-100 até I-114

- Ui24R Simulator
- Simulação de canais
- Simulação de EQ
- Simulação de Compressor
- Simulação de Gate
- Simulação de AUX
- Simulação de FX
- Snapshots
- Cenas
- Eventos simulados
- Operação completa

Será possível operar uma Ui24R virtual sem possuir o equipamento físico.

---

# FASE 5 — Audio Copilot Inteligente

## I-115 até I-139

A IA passa a aprender continuamente.

Inclui:

- Aprendizado operacional
- Perfil da igreja
- Perfil dos operadores
- Perfil dos músicos
- Perfil dos pastores
- Histórico de problemas
- Recomendações preventivas
- Ajustes preditivos
- IA Conversacional
- Otimização automática

Exemplo

O sistema aprende que:

- determinado pastor gera feedback em 630 Hz quando utiliza determinado microfone;
- um monitor específico costuma gerar microfonia em determinada posição;
- determinado músico sempre solicita mais retorno.

Antes mesmo do culto começar, a IA poderá sugerir ou preparar automaticamente a configuração ideal.

---

# FASE 6 — Integração Real

## I-140 até I-159

Integração com equipamentos reais.

Inclui:

- Cliente Ui24R
- Leitura
- Escrita
- Sincronização
- Upload
- Download
- Snapshots Reais
- Projetos
- Eventos
- Monitoramento em Tempo Real

---

# FASE 7 — Versão 1.0

## I-160 até I-180

- Instalador
- Atualizações
- Configurações
- Logs
- Desempenho
- Documentação
- Ajuda integrada
- Testes finais
- Empacotamento
- Release 1.0

---

# Filosofia da Plataforma

O Audio Copilot deixa de ser apenas um software de configuração de mesas digitais.

Ele passa a atuar como um **Copiloto Inteligente de Áudio em Tempo Real**.

Sua arquitetura é baseada em seis pilares:

1. **Checklist** — valida a configuração antes do evento.
2. **Recommendation Engine** — define a configuração ideal para cada canal.
3. **Signal Path Engine** — compreende todo o caminho percorrido pelo áudio.
4. **Real-Time Monitoring Engine** — monitora continuamente todos os sinais e barramentos.
5. **Intelligent Action Engine** — executa intervenções automáticas com a menor alteração possível.
6. **Operational Learning Engine** — aprende continuamente com a operação específica de cada igreja, operador e ambiente.

## Princípios Fundamentais

- A IA deve agir em milissegundos.
- A IA deve intervir apenas no componente responsável pelo problema.
- A IA deve preservar ao máximo a mixagem original.
- Toda intervenção deve ser registrada e reversível.
- A IA deve validar continuamente o resultado das ações executadas.
- A IA deve aprender com o histórico operacional para antecipar problemas futuros.