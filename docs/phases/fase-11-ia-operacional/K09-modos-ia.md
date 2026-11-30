# Sprint K09 — Modos da IA

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um sistema de modos operacionais para a Inteligência Artificial do Audio Copilot IPP, permitindo adaptar seu comportamento conforme o perfil do operador, o tipo de programação e o nível de assistência desejado.

O objetivo desta Sprint não é alterar as capacidades da IA, mas definir diferentes formas de interação entre o operador e o sistema, variando desde um comportamento totalmente observador até um modo altamente colaborativo.

Independentemente do modo selecionado, a decisão final sobre qualquer alteração na Soundcraft Ui24R continuará sendo exclusivamente do operador.

---

# Visão Geral

Cada igreja possui uma realidade diferente.

Existem operadores iniciantes, operadores experientes, equipes grandes, equipes reduzidas, cultos simples, congressos, conferências e eventos especiais.

Por esse motivo, o Audio Copilot não deverá possuir apenas um único comportamento.

O sistema deverá permitir que sua Inteligência Artificial adapte o nível de participação durante toda a programação.

Essa adaptação permitirá que o operador utilize apenas os recursos realmente úteis para sua forma de trabalho.

---

# Filosofia da Funcionalidade

A Inteligência Artificial deverá ser flexível.

Ela não deverá impor um modo de operação ao usuário.

Ao contrário, deverá adaptar sua participação às necessidades da equipe de áudio.

Os modos representam diferentes níveis de assistência, mantendo sempre os mesmos princípios:

- transparência;
- previsibilidade;
- controle humano;
- operação não invasiva;
- explicação das recomendações.

---

# Estrutura Geral

Os modos poderão ser organizados em níveis crescentes de participação.

```text
Observador
      │
      ▼
Assistente
      │
      ▼
Consultor
      │
      ▼
Especialista
      │
      ▼
Personalizado
```

Cada modo altera apenas o comportamento da IA, nunca suas capacidades internas.

---

# Modo Observador

Neste modo, o Audio Copilot atua apenas como um sistema de monitoramento.

Características:

- acompanha toda a operação;
- registra eventos;
- armazena histórico;
- monitora comunicação com a Ui24R;
- identifica problemas;
- não interrompe o operador;
- não apresenta sugestões espontaneamente.

Esse modo é indicado para operadores experientes que desejam apenas registrar e acompanhar a operação.

---

# Modo Assistente

Neste modo, a IA começa a participar discretamente da operação.

Características:

- apresenta lembretes;
- informa alterações importantes;
- alerta sobre problemas operacionais;
- responde perguntas do operador;
- explica informações solicitadas.

As notificações deverão ser discretas e pouco frequentes.

---

# Modo Consultor

Este deverá ser o modo padrão do Audio Copilot.

Além do monitoramento contínuo, a IA poderá:

- sugerir presets;
- recomendar cenas;
- acompanhar a liturgia;
- identificar problemas;
- sugerir ajustes;
- explicar recomendações;
- utilizar o histórico para melhorar suas sugestões.

Nesse modo, a IA passa a atuar como um consultor técnico durante toda a programação.

---

# Modo Especialista

Neste modo, a IA utilizará todo o conhecimento disponível para auxiliar continuamente o operador.

Características:

- monitoramento permanente;
- diagnósticos em tempo real;
- identificação de tendências;
- análise de riscos;
- recomendações preventivas;
- comparação com eventos anteriores;
- identificação de oportunidades de melhoria;
- priorização automática das recomendações.

Mesmo nesse modo, nenhuma alteração será aplicada automaticamente na mesa.

Toda ação dependerá da confirmação do operador.

---

# Modo Personalizado

Neste modo, o operador poderá configurar individualmente o comportamento da IA.

Exemplos de configurações:

- ativar recomendações de presets;
- desativar sugestões de cenas;
- ocultar lembretes;
- aumentar sensibilidade ao clipping;
- reduzir frequência das notificações;
- habilitar apenas alertas críticos;
- alterar prioridade das recomendações;
- personalizar horários de silêncio.

Esse modo permitirá adaptar o Audio Copilot às necessidades específicas de cada igreja.

---

# Níveis de Assistência

Cada modo poderá habilitar diferentes recursos.

| Funcionalidade | Observador | Assistente | Consultor | Especialista |
|----------------|------------|------------|------------|---------------|
| Monitoramento | ✔ | ✔ | ✔ | ✔ |
| Histórico | ✔ | ✔ | ✔ | ✔ |
| Alertas | ✔ | ✔ | ✔ | ✔ |
| Lembretes | ✘ | ✔ | ✔ | ✔ |
| Sugestão de Presets | ✘ | Opcional | ✔ | ✔ |
| Sugestão de Cenas | ✘ | Opcional | ✔ | ✔ |
| Diagnóstico de Problemas | Básico | ✔ | ✔ | Avançado |
| Recomendações Operacionais | ✘ | Limitadas | ✔ | ✔ |
| IA Explicável | Sob demanda | ✔ | ✔ | ✔ |

Essa divisão poderá evoluir conforme o desenvolvimento do projeto.

---

# Adaptação ao Contexto

No futuro, a IA poderá sugerir automaticamente o modo mais adequado para cada programação.

Exemplos:

- culto dominical;
- reunião de oração;
- escola dominical;
- casamento;
- conferência;
- congresso;
- ensaio;
- gravação.

A recomendação será baseada no histórico da igreja e nas características do evento.

---

# Mudança Dinâmica

O operador poderá alterar o modo da IA a qualquer momento.

Exemplo:

```text
Ensaio

↓

Modo Especialista

↓

Culto

↓

Modo Consultor

↓

Evento Especial

↓

Modo Personalizado
```

A mudança deverá ocorrer imediatamente, sem necessidade de reiniciar o sistema.

---

# Transparência

Independentemente do modo escolhido, todas as recomendações deverão continuar utilizando os princípios definidos na Sprint K08 — IA Explicável.

A IA deverá sempre informar:

- por que fez a recomendação;
- quais evidências utilizou;
- qual o grau de confiança;
- quais alternativas existem.

A diferença entre os modos será apenas a intensidade e a frequência da participação da IA.

---

# Interface do Operador

A interface poderá apresentar:

- modo atualmente ativo;
- descrição resumida do comportamento;
- recursos habilitados;
- recursos desabilitados;
- nível de assistência;
- botão para troca rápida de modo;
- acesso às configurações avançadas.

O modo ativo deverá permanecer visível durante toda a programação.

---

# Integração com Outras Sprints

Esta Sprint integra todas as funcionalidades desenvolvidas na Fase 11, especialmente:

- K01 — Sugestão Automática de Presets;
- K02 — Sugestão de Cenas;
- K03 — Acompanhamento da Liturgia;
- K04 — Lembretes Inteligentes;
- K05 — Detecção de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K07 — Recomendações Operacionais;
- K08 — IA Explicável.

Também utilizará informações produzidas na Fase 10 relacionadas ao histórico da operação, alertas e registros em tempo real.

---

# Possibilidades Futuras

A funcionalidade poderá evoluir para incluir:

- perfis específicos por operador;
- modos diferentes para cada igreja;
- adaptação automática ao perfil do usuário;
- mudança dinâmica conforme a etapa da liturgia;
- sincronização das configurações entre dispositivos;
- aprendizado automático do modo preferido pelo operador;
- integração com modelos de IA especializados para diferentes tipos de eventos.

Esses recursos permitirão que o Audio Copilot personalize sua atuação de forma cada vez mais inteligente.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá oferecer diferentes modos de funcionamento da Inteligência Artificial, permitindo adaptar seu nível de participação às características da programação, da equipe de áudio e do perfil do operador.

A IA continuará monitorando, aprendendo e produzindo recomendações fundamentadas, porém com diferentes níveis de proatividade, sempre preservando a transparência das decisões e mantendo o operador como autoridade máxima durante toda a operação.