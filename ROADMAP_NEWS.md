# Audio Copilot IPP — Roadmap de Desenvolvimento

---

# FASE 1 — Fundação ✅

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

# FASE 2 — Modelagem do Sistema

## I-060 até I-079

Nesta fase são implementadas as entidades principais do Audio Copilot IPP.

A infraestrutura criada na Fase 1 passa a ser reutilizada por todos os módulos.

---

# I-060 — Perfis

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

# I-061 — Canais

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

# I-062 — Projetos

Representam modelos permanentes de configuração.

### Exemplos

- Culto Domingo
- Casamento
- Conferência
- Ensaio
- Evento Externo

---

# I-063 — Eventos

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

# I-064 — Equipamentos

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

# I-065 — Biblioteca Avançada

Expansão da Biblioteca de Presets.

### Funcionalidades

- Pesquisa avançada
- Filtros
- Favoritos
- Tags
- Duplicação em lote
- Organização por categorias

---

# I-066 — Categorias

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

# I-067 — Biblioteca de Recursos Visuais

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

# I-068 — Templates

Modelos reutilizáveis.

Exemplos

- Projeto padrão
- Evento padrão
- Biblioteca inicial
- Perfil padrão

---

# I-069 — Estrutura de Arquivos

Organização do armazenamento do projeto.

### Inclui

- Diretórios
- Recursos
- Configurações
- Cache
- Dados do usuário

---

# I-070 — Consolidação da Modelagem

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

# FASE 3 — Inteligência

## I-080 até I-099

Nesta fase nasce a inteligência do Audio Copilot IPP.

O objetivo desta fase não é desenvolver uma Inteligência Artificial conversacional, mas construir uma plataforma de conhecimento capaz de analisar, validar, diagnosticar e recomendar melhorias em sistemas de sonorização.

Toda a inteligência será independente do fabricante da mesa de som, permitindo reutilização com Soundcraft Ui24R, Behringer X32, Yamaha, Allen & Heath e futuros equipamentos suportados.

A IA conversacional será construída posteriormente utilizando esta base de conhecimento.

---

# I-081 — Base de Conhecimento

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

# I-082 — Validador

Implementação do mecanismo responsável por validar configurações.

Exemplos de validação:

- Phantom ligado em canal inadequado
- Canal clipando
- Ganho excessivo
- Compressor inadequado
- Gate mal configurado
- Aux saturado
- FX desbalanceado
- Canal sem roteamento

O resultado deverá indicar:

- Problema
- Severidade
- Explicação
- Sugestão

---

# I-083 — Checklist Inteligente

Checklist automático executado antes do início do evento.

Exemplos:

- Todos os canais nomeados
- Ganhos revisados
- Phantom revisado
- Monitores configurados
- Auxiliares revisados
- FX revisados
- Presets carregados
- Cena correta selecionada

O Checklist deverá produzir uma lista de pendências antes da operação.

---

# I-084 — Motor de Recomendações

Sistema responsável por sugerir melhorias na configuração.

Exemplos:

- Reduzir HPF
- Ajustar Compressor
- Alterar Gate
- Rever ganho
- Ajustar Auxiliar
- Melhorar Equalização
- Revisar roteamento

Cada recomendação deverá conter:

- Motivo
- Explicação
- Impacto esperado

---

# I-085 — Assistente Técnico

Primeira interface de consulta ao conhecimento do Audio Copilot.

O Assistente responderá perguntas utilizando a Base de Conhecimento e a Engine de Diagnóstico.

Exemplos:

Pergunta

"Meu pastor está com excesso de graves."

Resposta

"Reduza aproximadamente 3 dB em 250 Hz utilizando Q=1.2."

---

# I-086 — Diagnóstico de Microfonia

Implementação das regras específicas para detecção de microfonia.

Exemplos:

- Frequências críticas
- Posicionamento
- Ganho excessivo
- Monitores
- PA
- Microfones

---

# I-087 — Diagnóstico de Compressão

Análise automática das configurações de compressor.

Exemplos:

- Threshold
- Ratio
- Attack
- Release
- Makeup Gain

---

# I-088 — Diagnóstico de Equalização

Análise automática da equalização dos canais.

Exemplos:

- HPF
- LPF
- Graves
- Médios
- Agudos
- Presença

---

# I-089 — Diagnóstico Geral

Consolidação de todos os diagnósticos produzidos pela Engine.

O resultado deverá apresentar:

- Resumo geral
- Problemas encontrados
- Classificação por severidade
- Recomendações
- Prioridades
- Situação geral da mixagem

---

# I-090 até I-099 — Plataforma de Inteligência

Expansão da plataforma de inteligência do Audio Copilot.

Esta etapa poderá incluir:

- Novas regras
- Novos diagnósticos
- Novas bases de conhecimento
- Otimizações
- Aprimoramento das recomendações
- Expansão do Assistente
- Integração com IA conversacional
- Aprendizado baseado em conhecimento
- Recursos avançados de diagnóstico

---

# FASE 4 — Simulador

## I-100 até I-114

---

## I-100 — Ui24R Simulator

---

## I-101 — Simulação de Canais

---

## I-102 — Simulação de EQ

---

## I-103 — Simulação de Compressor

---

## I-104 — Simulação de Gate

---

## I-105 — Simulação de AUX

---

## I-106 — Simulação de FX

---

## I-107 — Snapshots

---

## I-108 — Cenas

---

## I-109 — Eventos Simulados

---

## I-110 — Operação Completa

Será possível operar uma Ui24R virtual sem possuir o equipamento físico.

---

# FASE 5 — Audio Copilot

## I-115 até I-139

---

## I-115 — Sugestões Automáticas

---

## I-116 — Correções Automáticas

---

## I-117 — Análise da Configuração

---

## I-118 — Detecção de Problemas

---

## I-119 — Explicação das Recomendações

---

## I-120 — IA Conversacional

Exemplo

Pergunta

```text
Meu pastor está com excesso de grave.
```

Resposta

```text
Reduza aproximadamente 3 dB em 250 Hz utilizando Q=1.2.
```

---

## I-121 até I-139

Expansão da inteligência artificial.

---

# FASE 6 — Integração Real

## I-140 até I-159

Nesta fase inicia-se a comunicação com equipamentos reais.

---

## I-140 — Cliente Ui24R

---

## I-141 — Leitura

---

## I-142 — Escrita

---

## I-143 — Sincronização

---

## I-144 — Upload

---

## I-145 — Download

---

## I-146 — Snapshots Reais

---

## I-147 — Projetos Reais

---

## I-148 — Eventos Reais

---

## I-149 — Monitoramento

---

## I-150 até I-159

Polimento geral da integração.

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

# Visão Arquitetural

```text
                   Audio Copilot IPP
                          │
          ┌───────────────┼────────────────┐
          │               │                │
     Inteligência     Simulador      Equipamentos
          │               │                │
          │               │        ┌───────┴────────┐
          │               │        │                │
          ▼               ▼        ▼                ▼
   Diagnóstico      Ui24R Sim    Ui24R      Outros Adaptadores
                                           (X32, M32, Yamaha,
                                           Allen & Heath...)
```

## Benefícios

- IA independente da mesa de som.
- Simulador funcionando sem equipamento físico.
- Regras reutilizáveis.
- Diagnósticos independentes do hardware.
- Arquitetura preparada para múltiplos fabricantes.
- Desenvolvimento desacoplado da Ui24R durante praticamente todo o projeto.