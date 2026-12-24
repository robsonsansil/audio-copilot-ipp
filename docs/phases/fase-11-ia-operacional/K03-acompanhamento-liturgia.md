# Sprint K03 — Acompanhamento da Liturgia

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de acompanhar, em tempo real, o andamento da liturgia, compreendendo o contexto atual da programação e auxiliando o operador durante toda a condução do evento.

O objetivo desta Sprint não é controlar a liturgia nem impor uma sequência fixa de acontecimentos, mas manter o Audio Copilot permanentemente sincronizado com o momento atual da programação, permitindo que todas as demais funcionalidades inteligentes utilizem esse contexto para produzir recomendações mais precisas.

O operador continuará sendo o responsável por informar, confirmar ou alterar o andamento da programação sempre que necessário.

---

# Visão Geral

Em praticamente todas as igrejas, existe um planejamento para a programação.

Entretanto, durante o evento, alterações são frequentes.

Por exemplo:

- um cântico pode ser repetido;
- uma oração pode durar mais que o previsto;
- um testemunho pode ser incluído;
- o pastor pode alterar completamente a ordem da programação;
- um músico pode retornar ao palco;
- uma apresentação pode ser cancelada.

Por esse motivo, o Audio Copilot deverá compreender que a liturgia é dinâmica.

Seu papel será acompanhar a programação conforme ela acontece, e não assumir que o planejamento inicial será seguido integralmente.

---

# Filosofia da Funcionalidade

O Audio Copilot deverá tratar a liturgia como um contexto operacional em constante evolução.

A programação planejada será apenas uma referência.

A realidade observada durante o evento sempre terá prioridade.

Sempre que existir diferença entre o planejamento e a execução, o sistema deverá adaptar seu entendimento da programação sem considerar isso um erro.

---

# Modelo de Liturgia

A liturgia poderá ser representada como uma sequência flexível de etapas.

Exemplo:

```text
Abertura

↓

Louvor

↓

Avisos

↓

Oração

↓

Leitura Bíblica

↓

Pregação

↓

Santa Ceia

↓

Encerramento
```

Essa estrutura servirá apenas como referência.

A IA deverá aceitar:

- mudança de ordem;
- repetição de etapas;
- inclusão de novas etapas;
- remoção de etapas;
- pausas inesperadas.

---

# Estado Atual da Programação

Durante toda a operação, o Audio Copilot deverá manter um modelo interno contendo informações como:

- etapa atual;
- etapa anterior;
- próximas etapas previstas;
- horário de início;
- tempo de permanência;
- alterações realizadas;
- histórico da programação.

Esse estado será atualizado continuamente.

---

# Fontes de Informação

A IA poderá utilizar diversas fontes para compreender o momento atual.

## Operador

O operador poderá informar manualmente:

- início de uma etapa;
- conclusão de uma etapa;
- alteração da programação;
- inclusão de novos momentos.

---

## Estado da Mesa

Também poderão ser utilizados indicadores como:

- canais ativos;
- instrumentos utilizados;
- microfones abertos;
- playback em execução;
- cena carregada;
- alterações recentes na mesa.

---

## Histórico

O sistema poderá consultar:

- programações anteriores;
- duração média das etapas;
- sequência normalmente observada;
- padrões históricos da igreja.

---

# Processo de Acompanhamento

O acompanhamento poderá ocorrer continuamente.

```text
Programação prevista
          │
          ▼
Observação da operação
          │
          ▼
Atualização do contexto
          │
          ▼
Validação pelo operador
          │
          ▼
Novo estado da liturgia
          │
          ▼
Disponibilização para toda a IA
```

Todas as funcionalidades inteligentes utilizarão esse contexto atualizado.

---

# Atualização Contínua

Sempre que ocorrer uma alteração significativa, o contexto da liturgia deverá ser atualizado.

Exemplos:

- mudança de cena;
- ativação de novos canais;
- início da pregação;
- retorno do louvor;
- encerramento da mensagem;
- inclusão de apresentação especial.

O objetivo é manter a IA permanentemente sincronizada com a realidade da programação.

---

# Alterações Não Planejadas

A IA deverá tratar alterações inesperadas como parte natural da operação.

Exemplos:

- mudança na ordem dos cânticos;
- oração prolongada;
- testemunho improvisado;
- participação de visitante;
- atraso no início do culto;
- mudança de pregador.

Esses eventos não deverão comprometer o funcionamento do sistema.

---

# Interface do Operador

A interface poderá apresentar informações como:

- etapa atual;
- tempo decorrido;
- próximas etapas previstas;
- alterações realizadas;
- histórico da programação;
- observações registradas.

Essas informações deverão auxiliar o operador sem desviar sua atenção da mesa.

---

# Sincronização com Outras Funcionalidades

O estado da liturgia será utilizado por diversos módulos do Audio Copilot.

Exemplos:

- sugestão de presets;
- sugestão de cenas;
- lembretes inteligentes;
- recomendações operacionais;
- identificação de problemas;
- histórico do evento.

Dessa forma, todas as decisões da IA considerarão o momento real da programação.

---

# Registro das Alterações

Toda alteração realizada durante a liturgia deverá ser registrada.

Exemplo:

```text
19:02
Início do Louvor

19:28
Avisos

19:36
Mudança para Pregação

20:18
Santa Ceia

20:42
Encerramento
```

Esse histórico permitirá reconstruir posteriormente toda a programação.

---

# Adaptação ao Operador

O Audio Copilot deverá acompanhar o ritmo de trabalho do operador.

Caso o operador opte por navegar manualmente pela liturgia, o sistema deverá atualizar imediatamente seu contexto interno.

Da mesma forma, quando identificar alterações relevantes na operação, poderá sugerir a atualização da etapa atual, sempre solicitando confirmação quando necessário.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J06 — Sugestão de Mudança de Cena;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- K01 — Sugestão Automática de Presets;
- K02 — Sugestão de Cenas;
- K04 — Lembretes Inteligentes;
- K05 — Identificação de Problemas;
- K07 — Recomendações Durante o Evento;
- K08 — IA Explicável;
- K09 — Modos da IA.

Essa Sprint fornecerá o contexto operacional utilizado por praticamente todas as funcionalidades inteligentes do Audio Copilot.

---

# Possibilidades Futuras

O mecanismo poderá evoluir para incluir:

- importação automática da liturgia;
- integração com softwares de projeção;
- sincronização com sistemas de planejamento do culto;
- reconhecimento automático de transições;
- previsão da duração das etapas;
- identificação de atrasos na programação;
- adaptação dinâmica da operação.

Esses recursos permitirão que a IA compreenda cada vez melhor o andamento do evento.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de acompanhar continuamente o desenvolvimento da liturgia, mantendo um modelo atualizado do contexto operacional durante toda a programação.

Esse contexto servirá como base para todas as funcionalidades inteligentes do sistema, permitindo recomendações mais precisas, contextualizadas e coerentes com o momento real do evento, sempre preservando a flexibilidade da programação e a autoridade do operador.
