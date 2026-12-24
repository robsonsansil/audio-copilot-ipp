# Sprint J01 — Navegação pela Liturgia

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver o módulo responsável por acompanhar, em tempo real, o andamento da programação do evento, mantendo o Audio Copilot permanentemente sincronizado com o contexto operacional da equipe de áudio.

Esta Sprint inaugura a camada operacional do projeto. Até a Fase 9, o Audio Copilot compreendia apenas o funcionamento técnico da Soundcraft Ui24R. A partir desta fase, o sistema passa a compreender também **o que está acontecendo no evento**, permitindo que todas as decisões futuras sejam baseadas no momento atual da programação.

O objetivo desta Sprint não é automatizar a mesa de som, mas fornecer um modelo flexível de navegação pela programação, capaz de acompanhar alterações realizadas durante a execução do evento, sem depender de uma sequência fixa previamente definida.

Ao final desta Sprint, o Audio Copilot deverá possuir um mecanismo capaz de identificar a etapa atual, navegar entre etapas, registrar alterações na programação e fornecer contexto para todos os módulos inteligentes que serão desenvolvidos nas próximas Sprints.

---

# Motivação

Durante um culto, ensaio ou evento ao vivo, a programação raramente segue exatamente o planejamento inicial.

É comum ocorrerem situações como:

- inversão da ordem da programação;
- inclusão de um testemunho;
- cancelamento de um momento musical;
- alteração do pregador;
- mudança da equipe de louvor;
- prolongamento de uma oração;
- repetição de um cântico;
- inserção de uma apresentação não prevista.

Na operação tradicional, todas essas alterações dependem da memória e da atenção constante do operador.

O Audio Copilot deverá acompanhar essas mudanças em tempo real, mantendo sempre o contexto atualizado da programação.

---

# Princípios da Navegação

A navegação da liturgia deverá obedecer aos seguintes princípios:

- a programação nunca será considerada fixa;
- qualquer etapa poderá ser alterada durante o evento;
- novas etapas poderão ser inseridas a qualquer momento;
- etapas poderão ser removidas ou reordenadas;
- o operador sempre poderá assumir o controle manual da navegação;
- a programação representa o contexto do evento, e não a configuração da mesa.

---

# Conceito de Etapa

A unidade básica da navegação será denominada **Etapa**.

Cada etapa representa uma atividade que ocorre durante o evento.

Exemplos:

- Recepção
- Avisos
- Louvor
- Oração
- Leitura Bíblica
- Oferta
- Pregação
- Testemunho
- Santa Ceia
- Encerramento

A etapa descreve **o que está acontecendo**, e não **como a mesa deverá ser configurada**.

---

# Estrutura de uma Etapa

Cada etapa deverá armazenar informações como:

| Campo | Descrição |
|--------|-----------|
| Nome | Identificação da etapa |
| Tipo | Categoria da atividade |
| Ordem | Posição atual na programação |
| Status | Estado atual da etapa |
| Participantes | Pessoas envolvidas |
| Instrumentos | Instrumentos previstos |
| Microfones | Microfones necessários |
| Tempo Previsto | Duração estimada |
| Tempo Real | Duração efetiva |
| Observações | Informações adicionais |

Nenhum desses campos determina automaticamente uma configuração da Ui24R.

Eles representam apenas o contexto operacional do evento.

---

# Independência entre Liturgia e Cenas

Esta Sprint estabelece um princípio importante da arquitetura do Audio Copilot:

**A programação do evento não deverá depender das cenas da mesa de som.**

A etapa atual informa apenas o contexto da operação.

A escolha da melhor cena será responsabilidade da Sprint J02.

Assim, diferentes eventos poderão utilizar configurações distintas para uma mesma etapa.

Exemplo:

| Etapa | Cena utilizada |
|--------|----------------|
| Louvor | Louvor Completo |
| Louvor | Louvor Acústico |
| Louvor | Louvor Jovens |
| Louvor | Sem utilização de cena |

Todas representam a mesma etapa operacional.

---

# Modelo Conceitual

```text
Evento
    │
    ├── Etapa 1
    │
    ├── Etapa 2
    │
    ├── Etapa 3
    │
    └── Etapa N
```

Cada etapa descreve apenas o contexto operacional.

As configurações da mesa serão tratadas por módulos independentes.

---

# Estados da Etapa

Cada etapa poderá assumir um dos seguintes estados:

- Não iniciada;
- Em preparação;
- Em andamento;
- Concluída;
- Cancelada.

Apenas uma etapa permanecerá ativa em determinado momento.

---

# Navegação

O operador deverá poder:

- iniciar uma etapa;
- concluir uma etapa;
- avançar para a próxima;
- retornar para etapas anteriores;
- alterar a ordem da programação;
- inserir novas etapas;
- remover etapas;
- repetir etapas;
- cancelar etapas.

Toda alteração deverá atualizar imediatamente o contexto utilizado pelos demais módulos do sistema.

---

# Interface Esperada

A interface deverá apresentar continuamente:

- etapa atual;
- próxima etapa;
- tempo previsto;
- tempo decorrido;
- participantes envolvidos;
- instrumentos previstos;
- microfones previstos;
- observações operacionais.

Exemplo:

```text
Evento

Culto Domingo

Etapa Atual

► Louvor

Próxima Etapa

Oração

Participantes

Ministério de Louvor

Instrumentos

Violão
Teclado
Baixo
Cajón

Tempo

18 min
```

---

# Fluxo Operacional

```text
Carregar Evento
        │
        ▼
Carregar Programação
        │
        ▼
Selecionar Etapa Atual
        │
        ▼
Atualizar Contexto Operacional
        │
        ▼
Operador Avança ou Altera a Programação
        │
        ▼
Atualizar Contexto
        │
        ▼
Notificar Demais Módulos
```

---

# Integração com as Próximas Sprints

Esta Sprint fornecerá contexto para:

- J02 — Aplicação Automática de Cenas;
- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

Todos esses módulos utilizarão apenas a etapa atualmente ativa.

Nenhum deles dependerá de uma sequência fixa da programação.

---

# Impacto para a Arquitetura do Audio Copilot

Esta Sprint introduz o conceito de **Contexto Operacional**.

Até a Fase 9, o sistema conhecia apenas o estado técnico da Ui24R.

Após esta Sprint, o sistema passa a conhecer simultaneamente:

- o estado da mesa;
- o momento atual do evento;
- os participantes envolvidos;
- os instrumentos previstos;
- os microfones necessários;
- o histórico da programação.

Esse contexto será utilizado por toda a inteligência operacional do Audio Copilot.

---

# Critérios de Conclusão

Esta Sprint será considerada concluída quando:

- existir um modelo flexível de programação;
- o sistema permitir alterações durante a execução do evento;
- o contexto operacional puder ser atualizado em tempo real;
- a programação permanecer independente das cenas da Ui24R;
- os demais módulos puderem consumir o contexto da etapa ativa.

---

# Pendências para Próximas Sprints

Deverão ser implementados posteriormente:

- sugestão automática de cenas;
- aplicação automática de cenas;
- ativação inteligente de microfones;
- controle dos instrumentos;
- alertas operacionais;
- histórico em tempo real;
- integração com inteligência artificial;
- recomendações automáticas durante o evento.
