# Sprint K02 — Sugestão de Cenas

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de analisar continuamente o contexto da programação e sugerir ao operador a cena mais adequada para o momento atual da operação.

O objetivo desta Sprint não é trocar cenas automaticamente, mas auxiliar o operador na tomada de decisão, reduzindo esquecimentos, agilizando a operação e aumentando a consistência entre diferentes programações.

A decisão final de aplicar ou não uma cena continuará sendo exclusivamente do operador.

---

# Visão Geral

Durante um culto ou evento, é comum existirem diversas cenas previamente configuradas para diferentes momentos da programação.

Exemplos:

- Início do culto;
- Louvor;
- Avisos;
- Leitura Bíblica;
- Pregação;
- Santa Ceia;
- Batismo;
- Apresentação infantil;
- Encerramento.

Entretanto, a sequência dessas etapas nem sempre é fixa.

O pastor pode alterar a programação durante o culto, um músico pode solicitar mudanças inesperadas ou uma apresentação especial pode ser incluída poucos minutos antes.

Por esse motivo, o Audio Copilot deverá compreender o contexto atual da operação e sugerir a cena mais apropriada, sem assumir que exista uma ordem rígida entre elas.

---

# Filosofia da Funcionalidade

O Audio Copilot deverá compreender que uma programação é dinâmica.

A IA nunca deverá pressupor que uma determinada cena obrigatoriamente sucede outra.

Seu papel será interpretar o contexto atual e apresentar sugestões coerentes, sempre permitindo que o operador escolha o melhor momento para aplicá-las.

A navegação pela liturgia continuará sendo definida pelo operador.

---

# Informações Utilizadas pela IA

Para sugerir uma cena, a IA poderá considerar simultaneamente diversos fatores.

## Liturgia

- etapa atual da programação;
- itens já executados;
- itens ainda previstos;
- alterações realizadas durante o culto;
- ordem efetivamente seguida.

---

## Estado da Mesa

Também poderão ser considerados:

- canais ativos;
- microfones abertos;
- instrumentos em utilização;
- playback ativo;
- retornos utilizados;
- efeitos habilitados;
- níveis dos canais.

---

## Histórico Operacional

A IA poderá analisar:

- cenas normalmente utilizadas;
- sequência frequentemente observada;
- alterações realizadas pelo operador;
- tempo médio entre mudanças;
- padrões recorrentes da igreja.

---

## Contexto do Evento

Também poderão influenciar a recomendação:

- culto dominical;
- escola dominical;
- reunião de oração;
- casamento;
- conferência;
- ensaio;
- evento especial.

---

# Processo de Recomendação

Sempre que identificar uma mudança relevante no contexto, o Audio Copilot poderá executar um processo semelhante ao seguinte:

```text
Estado atual da operação
          │
          ▼
Leitura da liturgia
          │
          ▼
Análise do contexto
          │
          ▼
Consulta às cenas disponíveis
          │
          ▼
Classificação das opções
          │
          ▼
Apresentação da melhor sugestão
```

Esse processo deverá ocorrer continuamente, sem interferir na operação da mesa.

---

# Critérios de Recomendação

A IA poderá considerar fatores como:

- canais atualmente utilizados;
- quantidade de microfones ativos;
- instrumentos presentes;
- mudanças recentes na operação;
- transições típicas observadas anteriormente;
- contexto da liturgia.

A recomendação deverá refletir o estado atual da programação e não apenas uma sequência previamente cadastrada.

---

# Classificação das Sugestões

As recomendações poderão ser ordenadas por nível de confiança.

Exemplo:

| Cena | Confiança |
|------|-----------|
| Pregação | 95% |
| Avisos | 82% |
| Encerramento | 41% |

Essa classificação permitirá ao operador compreender rapidamente qual sugestão melhor representa o contexto identificado.

---

# Explicação da Recomendação

Sempre que possível, o Audio Copilot deverá justificar sua recomendação.

Exemplo:

> A cena "Pregação" foi sugerida porque todos os instrumentos foram silenciados, apenas o microfone do púlpito permanece ativo e a liturgia indica o início da mensagem.

Outro exemplo:

> A cena "Louvor" foi sugerida porque os canais dos músicos foram ativados e o playback foi preparado.

A explicação deverá aumentar a confiança do operador na decisão sugerida.

---

# Sugestões Alternativas

Além da principal recomendação, poderão ser apresentadas outras cenas compatíveis.

Exemplo:

```text
Sugestão Principal

✓ Pregação

Outras possibilidades

• Avisos
• Santa Ceia
• Encerramento
```

O operador poderá escolher livremente qualquer uma delas.

---

# Flexibilidade Operacional

A IA deverá compreender que a programação pode sofrer alterações inesperadas.

Por exemplo:

- o pastor pode antecipar a mensagem;
- um testemunho pode ser incluído;
- um músico pode retornar ao palco;
- uma oração especial pode ocorrer;
- uma apresentação infantil pode ser adicionada.

Nesses casos, a IA deverá adaptar suas sugestões ao novo contexto, sem considerar que houve um "erro" na sequência da liturgia.

---

# Interface do Operador

A interface poderá apresentar:

- cena sugerida;
- nível de confiança;
- justificativa da recomendação;
- cenas alternativas;
- botão para aplicar;
- botão para ignorar;
- botão para visualizar detalhes.

As recomendações deverão ser discretas e não interromper o fluxo da operação.

---

# Critérios para Exibição

As sugestões deverão aparecer apenas quando houver evidências suficientes para justificar uma recomendação.

Exemplos:

- mudança significativa na liturgia;
- alteração do conjunto de canais ativos;
- transição entre etapas da programação;
- solicitação explícita do operador.

O sistema deverá evitar sugestões constantes ou repetitivas.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J07 — Alertas Operacionais;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual;
- K01 — Sugestão Automática de Presets;
- K03 — Acompanhamento da Liturgia;
- K06 — Aprendizado Baseado no Histórico;
- K07 — Recomendações Durante o Evento;
- K08 — IA Explicável.

As informações produzidas por essas Sprints permitirão que as recomendações sejam cada vez mais contextualizadas.

---

# Possibilidades Futuras

A funcionalidade poderá evoluir para incluir:

- previsão da próxima cena;
- comparação entre cenas semelhantes;
- recomendação baseada em padrões históricos;
- adaptação automática a diferentes tipos de evento;
- integração com agenda e planejamento da liturgia;
- aprendizado contínuo do estilo operacional da equipe.

Esses recursos permitirão que o Audio Copilot compreenda progressivamente a dinâmica própria de cada programação.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de interpretar o contexto operacional da programação e sugerir, de forma inteligente e justificada, a cena mais adequada para cada momento.

As recomendações deverão considerar o estado atual da mesa, a liturgia em andamento e o histórico operacional, preservando sempre a flexibilidade necessária para acompanhar mudanças inesperadas e mantendo o operador como responsável pela decisão final.
