# Sprint K05 — Detecção de Problemas

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de monitorar continuamente a operação da Soundcraft Ui24R, identificando automaticamente situações que possam comprometer a qualidade do áudio, a estabilidade da operação ou a condução da programação.

O objetivo desta Sprint não é substituir o operador nem corrigir problemas automaticamente, mas detectar comportamentos anormais, informar suas possíveis causas e sugerir ações corretivas antes que impactem significativamente o evento.

Toda decisão permanecerá sob responsabilidade do operador.

---

# Visão Geral

Durante uma programação ao vivo, diversos problemas podem surgir de forma inesperada.

Alguns são facilmente percebidos pelo operador, enquanto outros evoluem gradualmente e somente são identificados quando já afetam a qualidade da transmissão ou da sonorização.

O Audio Copilot deverá atuar como um sistema de monitoramento inteligente, analisando continuamente o estado da mesa e identificando situações potencialmente problemáticas.

A identificação precoce desses eventos permitirá ao operador agir antes que o público perceba a ocorrência.

---

# Filosofia da Funcionalidade

A IA deverá atuar como um observador permanente da operação.

Em vez de reagir apenas a eventos críticos, o sistema deverá identificar tendências e comportamentos que indiquem o surgimento de problemas.

Sempre que possível, a IA deverá responder às seguintes perguntas:

- O que está acontecendo?
- Qual a provável causa?
- Qual o impacto para a operação?
- O que o operador pode fazer?

A IA deverá informar, explicar e recomendar, nunca executar alterações automaticamente.

---

# Categorias de Problemas

A IA poderá identificar diferentes tipos de problemas.

## Problemas de Áudio

Relacionados à qualidade sonora.

Exemplos:

- clipping;
- saturação;
- distorção;
- ausência de sinal;
- baixo nível de entrada;
- ruído elevado;
- relação sinal/ruído inadequada;
- desequilíbrio entre canais.

---

## Problemas Operacionais

Relacionados à utilização da mesa.

Exemplos:

- canal incorreto em uso;
- microfone aberto sem necessidade;
- canal mutado durante utilização;
- playback ativo fora do momento previsto;
- cena incompatível com a etapa atual da programação.

---

## Problemas de Configuração

Relacionados aos parâmetros da mesa.

Exemplos:

- ganho excessivo;
- phantom power desligado quando necessário;
- compressor excessivamente agressivo;
- gate mal ajustado;
- equalização incompatível;
- retorno acima do nível recomendado.

---

## Problemas de Comunicação

Relacionados à infraestrutura da Ui24R.

Exemplos:

- perda de comunicação;
- reconexões frequentes;
- instabilidade da rede;
- atraso na atualização dos medidores;
- clientes desconectando repetidamente.

---

# Processo de Detecção

O monitoramento poderá ocorrer continuamente.

```text
Estado atual da Ui24R
          │
          ▼
Coleta de informações
          │
          ▼
Análise das condições
          │
          ▼
Comparação com padrões conhecidos
          │
          ▼
Detecção de anomalias
          │
          ▼
Classificação do problema
          │
          ▼
Apresentação ao operador
```

Esse processo deverá ocorrer durante toda a programação.

---

# Critérios de Identificação

A IA poderá considerar informações como:

- níveis dos canais;
- medidores em tempo real;
- clipping;
- estado dos faders;
- mute;
- ganho;
- dinâmica;
- utilização dos efeitos;
- atividade dos retornos;
- alterações recentes;
- contexto da liturgia.

A combinação dessas informações permitirá uma análise mais precisa do estado da operação.

---

# Classificação da Gravidade

Os problemas poderão ser classificados conforme seu impacto.

| Nível | Descrição |
|--------|-----------|
| Crítico | Pode comprometer imediatamente a operação. |
| Alto | Deve ser corrigido rapidamente. |
| Médio | Pode afetar a qualidade do áudio. |
| Baixo | Situação que merece acompanhamento. |

Essa classificação ajudará o operador a definir prioridades.

---

# Identificação de Causa Provável

Sempre que possível, a IA deverá apresentar uma hipótese para a origem do problema.

Exemplo:

> Clipping detectado no CH03. A causa provável é ganho de entrada excessivo.

Outro exemplo:

> Ausência de sinal no canal do teclado. Verifique cabos, alimentação do instrumento ou DI Box.

Essas hipóteses deverão ser apresentadas como recomendações, e não como diagnósticos definitivos.

---

# Recomendações

Após identificar um problema, a IA poderá sugerir ações como:

- reduzir o ganho;
- diminuir o fader;
- aplicar outro preset;
- verificar cabos;
- conferir alimentação phantom;
- revisar compressor;
- ajustar gate;
- revisar retorno;
- verificar conexão de rede.

As recomendações deverão ser apresentadas de forma objetiva.

---

# Detecção de Tendências

Além de eventos instantâneos, a IA poderá identificar comportamentos recorrentes.

Exemplos:

- clipping repetitivo durante todo o culto;
- aumento gradual do ganho;
- utilização excessiva do compressor;
- reconexões frequentes da rede;
- canal que permanece constantemente próximo da saturação.

Essas tendências poderão indicar problemas que ainda não são críticos, mas merecem atenção.

---

# Interface do Operador

A interface poderá apresentar:

- descrição do problema;
- canal afetado;
- horário da ocorrência;
- nível de gravidade;
- provável causa;
- recomendação;
- botão para visualizar detalhes;
- botão para marcar como resolvido.

As informações deverão ser apresentadas de forma clara e objetiva.

---

# Registro dos Problemas

Todos os problemas identificados poderão ser registrados automaticamente.

Exemplo:

```text
19:18

CH03
Clipping recorrente

Gravidade:
Alta

Possível causa:
Ganho elevado

Recomendação:
Reduzir o ganho em aproximadamente 3 dB.
```

Esse histórico poderá ser utilizado posteriormente para auditorias e aprendizado da IA.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- I15 — RTA e Medidores;
- I18 — Reconexão Automática;
- I19 — Medidores em Tempo Real;
- I20 — Alterações Externas;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- K03 — Acompanhamento da Liturgia;
- K04 — Lembretes Inteligentes;
- K06 — Aprendizado Baseado no Histórico;
- K07 — Recomendações Durante o Evento;
- K08 — IA Explicável.

As informações produzidas por essas Sprints permitirão que a IA realize diagnósticos cada vez mais precisos.

---

# Possibilidades Futuras

A funcionalidade poderá evoluir para incluir:

- detecção preditiva de falhas;
- identificação automática de microfonia;
- análise espectral inteligente;
- comparação com padrões históricos da igreja;
- monitoramento de estabilidade da rede;
- detecção de falhas em equipamentos externos;
- análise automática da qualidade geral da mixagem.

Esses recursos transformarão o Audio Copilot em um sistema de monitoramento operacional contínuo.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de monitorar continuamente o estado operacional da Soundcraft Ui24R, identificando automaticamente problemas técnicos, operacionais e de configuração.

As ocorrências deverão ser classificadas por gravidade, acompanhadas de uma explicação e de recomendações práticas, permitindo ao operador agir rapidamente para preservar a qualidade da sonorização e da transmissão, sempre mantendo o controle total sobre a operação.
