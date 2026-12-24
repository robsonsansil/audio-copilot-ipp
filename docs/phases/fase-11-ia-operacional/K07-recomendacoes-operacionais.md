# Sprint K07 — Recomendações Operacionais

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de analisar continuamente o estado da operação, interpretar o contexto da programação e fornecer recomendações operacionais em tempo real para auxiliar o operador durante toda a condução do evento.

O objetivo desta Sprint não é automatizar a operação da Soundcraft Ui24R, mas oferecer recomendações técnicas contextualizadas, ajudando o operador a tomar decisões mais rápidas, consistentes e seguras.

Toda ação continuará sendo executada exclusivamente pelo operador.

---

# Visão Geral

Durante uma programação ao vivo, diversas decisões precisam ser tomadas continuamente.

Entre elas:

- ajustar níveis de canais;
- trocar cenas;
- alterar presets;
- abrir ou fechar microfones;
- modificar retornos;
- controlar efeitos;
- responder a mudanças inesperadas da programação.

Muitas dessas decisões dependem da experiência do operador e da capacidade de interpretar rapidamente o contexto.

O Audio Copilot deverá atuar como um consultor técnico em tempo real, sugerindo ações sempre que identificar oportunidades de melhoria na operação.

---

# Filosofia da Funcionalidade

As recomendações deverão ser:

- contextuais;
- objetivas;
- justificadas;
- oportunas;
- não invasivas.

O sistema nunca deverá assumir o controle da mesa.

Seu papel será apresentar sugestões fundamentadas, permitindo que o operador decida livremente se deseja aplicá-las.

---

# Contexto Utilizado pela IA

As recomendações poderão considerar simultaneamente diversos fatores.

## Estado Atual da Mesa

- níveis dos canais;
- ganho;
- faders;
- mute;
- panorama;
- compressor;
- gate;
- equalização;
- efeitos ativos;
- retornos;
- cenas carregadas.

---

## Estado da Programação

Também poderão ser considerados:

- etapa atual da liturgia;
- tempo decorrido;
- alterações recentes;
- transições previstas;
- programação planejada;
- mudanças realizadas durante o evento.

---

## Histórico

A IA poderá utilizar:

- recomendações anteriores;
- histórico operacional;
- padrões da igreja;
- preferências dos operadores;
- comportamento observado em eventos semelhantes.

---

## Situação Operacional

Também poderão influenciar as recomendações:

- clipping recorrente;
- microfonia;
- ausência de sinal;
- canais ociosos;
- aumento gradual do ganho;
- mudanças inesperadas na programação.

---

# Processo de Recomendação

O mecanismo poderá funcionar continuamente.

```text
Estado atual da operação
          │
          ▼
Análise do contexto
          │
          ▼
Identificação de oportunidades
          │
          ▼
Avaliação das alternativas
          │
          ▼
Geração da recomendação
          │
          ▼
Apresentação ao operador
```

Todo o processo deverá ocorrer de forma transparente e sem interferir na operação.

---

# Tipos de Recomendações

## Ajustes de Áudio

Exemplos:

- reduzir ganho;
- aumentar fader;
- revisar compressor;
- alterar equalização;
- ajustar gate;
- revisar panorama.

---

## Mudanças de Cena

Exemplos:

- sugerir a cena de pregação;
- recomendar retorno ao louvor;
- indicar encerramento da programação.

---

## Presets

Exemplos:

- aplicar preset específico;
- revisar preset atual;
- substituir preset genérico;
- utilizar preset mais adequado ao contexto.

---

## Operação

Exemplos:

- fechar canal sem utilização;
- ativar retorno específico;
- revisar efeitos;
- conferir canal recém-ativado;
- verificar phantom power.

---

## Diagnóstico

Exemplos:

- clipping recorrente;
- ganho elevado;
- ausência de sinal;
- retorno excessivo;
- canal inativo durante utilização prevista.

---

# Priorização

As recomendações poderão ser classificadas por importância.

| Prioridade | Descrição |
|------------|-----------|
| Alta | Recomendações que evitam problemas imediatos. |
| Média | Melhorias importantes para a operação. |
| Baixa | Sugestões de otimização. |

Essa classificação ajudará o operador a decidir rapidamente quais recomendações analisar primeiro.

---

# Explicação da Recomendação

Toda recomendação deverá ser acompanhada de uma justificativa.

Exemplo:

> Recomenda-se reduzir o ganho do CH03 porque foram detectados múltiplos eventos de clipping durante os últimos segundos.

Outro exemplo:

> Recomenda-se aplicar a cena "Pregação" porque apenas o microfone do púlpito permanece ativo e a liturgia encontra-se na etapa da mensagem.

A explicação deverá deixar claro quais evidências levaram à recomendação.

---

# Momento das Recomendações

A IA deverá escolher cuidadosamente quando apresentar uma sugestão.

As recomendações poderão ocorrer:

- durante mudanças de etapa;
- após detecção de problemas;
- antes de transições importantes;
- quando houver alteração significativa da operação;
- mediante solicitação do operador.

O sistema deverá evitar interromper momentos críticos da programação.

---

# Interface do Operador

A interface poderá apresentar:

- recomendação;
- prioridade;
- justificativa;
- canais envolvidos;
- possíveis benefícios;
- botão para aplicar;
- botão para ignorar;
- botão para visualizar detalhes.

A apresentação deverá ser simples e não comprometer a atenção do operador.

---

# Aprendizado

A IA poderá registrar:

- recomendações aceitas;
- recomendações rejeitadas;
- tempo de resposta do operador;
- alterações realizadas após a recomendação.

Essas informações poderão ser utilizadas futuramente para aperfeiçoar a qualidade das sugestões.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- K01 — Sugestão Automática de Presets;
- K02 — Sugestão de Cenas;
- K03 — Acompanhamento da Liturgia;
- K04 — Lembretes Inteligentes;
- K05 — Detecção de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K08 — IA Explicável;
- K09 — Modos da IA.

Essa Sprint representa o ponto de integração de praticamente toda a inteligência desenvolvida nas Sprints anteriores.

---

# Possibilidades Futuras

A funcionalidade poderá evoluir para incluir:

- recomendações preditivas;
- avaliação automática da qualidade da mixagem;
- comparação entre diferentes estratégias operacionais;
- adaptação ao perfil de cada operador;
- recomendações colaborativas entre múltiplos operadores;
- integração com modelos avançados de IA especializados em áudio ao vivo.

Esses recursos permitirão que o Audio Copilot evolua continuamente como um assistente operacional inteligente.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de interpretar continuamente o contexto operacional da Soundcraft Ui24R e fornecer recomendações técnicas em tempo real, auxiliando o operador durante toda a programação.

As recomendações deverão ser contextualizadas, justificadas e apresentadas de forma clara, permitindo decisões mais rápidas e seguras, sempre preservando o controle total da operação nas mãos do operador.
