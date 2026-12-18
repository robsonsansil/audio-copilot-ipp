# Audio Copilot IPP

# M2 — Action Engine

Versão: 1.0

Status: APROVADO

Este documento define a arquitetura oficial do Action Engine.

Toda implementação deverá seguir rigorosamente este documento.

Nenhum arquivo poderá alterar a arquitetura aqui definida.

---

# Objetivo

O Action Engine é responsável por executar alterações na console de áudio de forma segura, auditável e reversível.

Seu objetivo é transformar recomendações inteligentes em ações reais, mantendo total rastreabilidade e segurança operacional.

Toda ação deverá consultar automaticamente a Biblioteca Oficial através da Knowledge API antes de ser executada.

---

# Objetivos

- executar alterações na console;
- validar segurança antes da execução;
- consultar automaticamente a Biblioteca Oficial;
- registrar auditoria completa;
- permitir rollback automático;
- manter histórico das ações;
- desacoplar a lógica de execução da lógica de conhecimento;
- fornecer uma API pública para toda a plataforma.

---

# Estrutura Geral

```text
action_engine/

├── actions/
├── executors/
├── queue/
├── rollback/
├── snapshot/
├── audit/
├── validators/
└── api/
```

---

# Fluxo Oficial

```text
Action API

↓

Validators

↓

Snapshot Manager

↓

Knowledge API

↓

Executors

↓

Console

↓

Auditoria

↓

Resultado
```

---

# Arquitetura

O Action Engine é dividido em dez módulos independentes.

```text
M2.1  Models

↓

M2.2  Executors

↓

M2.3  Queue

↓

M2.4  Rollback

↓

M2.5  Auditoria

↓

M2.6  Snapshot Manager

↓

M2.7  Validators

↓

M2.8  Action API

↓

M2.9  Integração com Knowledge API

↓

M2.10 Testes Finais
```

Cada módulo possui responsabilidade única.

---

# M2.1 — Models

Objetivo

Criar os modelos oficiais do Action Engine.

Modelos previstos

- Action
- ActionType
- ActionStatus
- ActionResult
- ActionContext

Responsabilidades

- representar ações;
- representar estados;
- armazenar contexto;
- transportar resultados.

Nenhuma regra de negócio será implementada nesta etapa.

---

# M2.2 — Executors

Criar executores especializados.

Executores

- GainExecutor
- EQExecutor
- CompressorExecutor
- GateExecutor
- HPFExecutor
- LPFExecutor
- AuxExecutor
- FXExecutor
- PanExecutor
- RoutingExecutor
- SnapshotExecutor
- MuteExecutor

Responsabilidades

- executar alterações na console;
- encapsular comandos específicos;
- não conhecer regras de negócio;
- não acessar diretamente a Biblioteca Oficial.

---

# M2.3 — Queue

Implementar a fila oficial de execução.

Responsabilidades

- ordenação;
- prioridade;
- concorrência;
- cancelamento;
- sincronização;
- controle de execução.

Toda ação deverá passar obrigatoriamente pela fila.

---

# M2.4 — Rollback

Criar o mecanismo oficial de recuperação.

Responsabilidades

- salvar estado anterior;
- restaurar configurações;
- detectar falhas;
- executar rollback automático.

Nenhuma ação crítica poderá ser executada sem possibilidade de reversão.

---

# M2.5 — Auditoria

Registrar todas as ações executadas.

Informações mínimas

- operador;
- data;
- horário;
- origem;
- motivo;
- parâmetros antigos;
- parâmetros novos;
- resultado;
- duração da execução.

Toda alteração deverá possuir auditoria.

---

# M2.6 — Snapshot Manager

Gerenciar snapshots da console.

Fluxo

```text
Criar Snapshot

↓

Executar

↓

Sucesso?

↓

Sim → Confirmar Snapshot

Não → Rollback
```

Responsabilidades

- criar snapshots;
- restaurar snapshots;
- descartar snapshots;
- confirmar snapshots.

---

# M2.7 — Validators

Executar todas as validações antes da execução.

Validar

- limites;
- permissões;
- canais protegidos;
- conflitos;
- modo operacional;
- consistência dos parâmetros.

Nenhum executor realizará validações.

Toda validação ocorrerá nesta camada.

---

# M2.8 — Action API

Criar a interface pública oficial do Action Engine.

Métodos públicos

```python
execute()

preview()

validate()

rollback()

queue()

cancel()

history()
```

Toda comunicação com o Action Engine deverá ocorrer exclusivamente através desta API.

Nenhum módulo deverá acessar executores diretamente.

---

# M2.9 — Integração com Knowledge API

Integrar oficialmente o Action Engine ao Knowledge Engine.

Toda ação deverá consultar automaticamente a Knowledge API antes da execução.

Nenhum executor poderá acessar diretamente:

- Repository
- Validators
- Cache Engine
- Index Engine
- Search Engine

Todo conhecimento técnico deverá ser obtido exclusivamente através da Knowledge API.

---

## Objetivos

- integrar o Action Engine ao Knowledge Engine;
- impedir acesso direto à Biblioteca Oficial;
- reutilizar recomendações técnicas existentes;
- garantir uma única fonte oficial de conhecimento;
- manter baixo acoplamento entre os motores.

---

## Fluxo Oficial

```text
Action API

↓

Knowledge API

↓

Repository

↓

Validators

↓

Index Engine

↓

Cache Engine

↓

Search Engine
```

---

## Casos de uso

Aplicação de HPF

```text
Action API

↓

Knowledge API

↓

Consultar microfone

↓

HPF recomendado

↓

Executor HPF

↓

Console
```

---

Aplicação de EQ

```text
Action API

↓

Knowledge API

↓

Consultar equipamento

↓

Perfil recomendado

↓

Executor EQ

↓

Console
```

---

Ativação de Phantom

```text
Action API

↓

Knowledge API

↓

Equipamento suporta phantom?

↓

Sim

↓

Executor Phantom

↓

Console
```

---

## Regras

O Action Engine

✔ consulta a Knowledge API

✔ reutiliza recomendações

✔ permanece desacoplado

✔ não conhece JSON

✔ não acessa Repository

✔ não acessa Cache Engine

✔ não acessa Search Engine

---

# M2.10 — Testes Finais

Criar a suíte completa de testes do Action Engine.

Esta etapa valida toda a arquitetura construída durante o M2.

---

## Objetivos

- validar execução das ações;
- validar integração com a Knowledge API;
- validar rollback;
- validar snapshots;
- validar auditoria;
- validar fila;
- validar validadores;
- validar API pública.

---

## Cobertura

Os testes deverão envolver conjuntamente

- Models
- Executors
- Queue
- Rollback
- Snapshot Manager
- Audit
- Validators
- Action API
- Knowledge API

---

## Fluxo Oficial

```text
Action API

↓

Validators

↓

Snapshot

↓

Knowledge API

↓

Executor

↓

Auditoria

↓

Resultado
```

---

## Testes obrigatórios

### Execução

Validar

- execute()
- preview()
- validate()

---

### Queue

Validar

- prioridade;
- concorrência;
- cancelamento;
- ordenação.

---

### Rollback

Validar

- criação;
- restauração;
- falhas;
- recuperação.

---

### Snapshot

Validar

- criação;
- confirmação;
- restauração;
- descarte.

---

### Auditoria

Validar

- operador;
- horário;
- origem;
- motivo;
- parâmetros;
- resultado.

---

### Validators

Validar

- limites;
- permissões;
- conflitos;
- canais protegidos;
- modo operacional.

---

### Knowledge API

Validar

- consultas automáticas;
- recomendações;
- integração completa;
- reutilização da Biblioteca Oficial.

---

# Princípios Arquiteturais

O Action Engine

✔ executa ações

✔ consulta a Knowledge API

✔ mantém auditoria

✔ permite rollback

✔ utiliza snapshots

✔ possui API pública

✔ é desacoplado da Biblioteca Oficial

O Action Engine

✘ não acessa Repository

✘ não acessa JSON

✘ não cria índices

✘ não implementa pesquisas

✘ não substitui a Knowledge API

---

# Dependências

A direção oficial das dependências será

```text
Action API

↓

Validators

↓

Snapshot Manager

↓

Knowledge API

↓

Executors

↓

Console
```

Nunca o contrário.

---

# Resultado esperado

Ao final do M2, o Action Engine estará oficialmente homologado como o serviço responsável pela execução segura de ações no Audio Copilot.

Toda execução será:

- segura;
- auditável;
- reversível;
- desacoplada da Biblioteca Oficial;
- integrada ao Knowledge Engine;
- reutilizável por qualquer módulo da plataforma.

---

# FIM DO M2_SPEC.md