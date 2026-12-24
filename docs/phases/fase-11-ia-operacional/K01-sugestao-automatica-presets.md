# Sprint K01 — Sugestão Automática de Presets

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de analisar continuamente o contexto operacional da Soundcraft Ui24R e sugerir automaticamente os presets mais adequados para cada canal, instrumento ou microfone durante uma programação ao vivo.

O objetivo desta Sprint não é aplicar configurações automaticamente, mas atuar como um assistente técnico especializado, recomendando ao operador os presets mais apropriados para a situação atual.

Todas as decisões permanecerão sob responsabilidade do operador.

---

# Visão Geral

Durante uma programação, o operador frequentemente precisa decidir qual preset utilizar para determinado canal.

Essa decisão depende de diversos fatores, como:

- instrumento utilizado;
- tipo de microfone;
- músico;
- vocalista;
- ambiente;
- liturgia;
- estilo musical;
- histórico da igreja;
- configuração atual da mesa.

Em muitas situações, existem dezenas de presets possíveis, tornando a escolha demorada.

O Audio Copilot deverá analisar automaticamente esse contexto e sugerir os presets com maior probabilidade de produzir bons resultados.

---

# Filosofia da Funcionalidade

O sistema nunca deverá substituir o conhecimento técnico do operador.

Seu papel será reduzir o tempo necessário para encontrar um bom ponto de partida.

A sugestão deverá representar uma recomendação baseada em conhecimento técnico, histórico operacional e contexto da programação.

O operador poderá:

- aceitar a sugestão;
- ignorá-la;
- escolher outro preset;
- editar manualmente os parâmetros.

Nenhuma alteração será aplicada automaticamente.

---

# Informações Utilizadas pela IA

Para gerar recomendações, a IA poderá considerar simultaneamente diversos fatores.

## Canal

- número do canal;
- tipo de entrada;
- nome do canal;
- cor configurada;
- grupo ao qual pertence.

---

## Instrumento

- violão;
- guitarra;
- teclado;
- cajón;
- baixo;
- playback;
- voz masculina;
- voz feminina;
- pastor;
- pregador;
- coral;
- instrumentos de sopro.

---

## Equipamento

Também poderão ser considerados:

- modelo do microfone;
- tipo de captador;
- DI Box utilizada;
- instrumento conectado;
- phantom power.

---

## Contexto da Programação

A IA poderá utilizar informações como:

- momento da liturgia;
- cena atualmente carregada;
- programação prevista;
- tipo de evento;
- ensaio ou culto;
- conferência;
- casamento;
- escola dominical;
- reunião de oração.

---

## Estado Atual da Mesa

A recomendação também poderá considerar:

- ganho atual;
- equalização existente;
- compressor;
- gate;
- panorama;
- Aux Sends;
- FX ativos;
- níveis dos canais.

---

# Processo de Recomendação

Sempre que um canal for selecionado, o Audio Copilot poderá executar um processo semelhante ao seguinte:

```text
Canal selecionado
        │
        ▼
Leitura do contexto
        │
        ▼
Identificação do instrumento
        │
        ▼
Consulta à biblioteca de presets
        │
        ▼
Análise das características
        │
        ▼
Classificação dos candidatos
        │
        ▼
Apresentação das melhores sugestões
```

Todo esse processo deverá ocorrer em poucos instantes, sem interromper a operação.

---

# Classificação das Sugestões

As recomendações poderão ser apresentadas por ordem de confiança.

Exemplo:

| Preset | Confiança |
|---------|-----------|
| Violão Martin | 96% |
| Violão Yamaha | 89% |
| Violão Aço | 82% |
| Violão Genérico | 74% |

Essa classificação ajudará o operador na tomada de decisão.

---

# Explicação da Recomendação

Sempre que possível, a IA deverá explicar por que determinado preset foi sugerido.

Exemplo:

> Preset "Violão Martin" recomendado porque o canal está identificado como Violão, utiliza captador piezo e esta configuração apresentou bons resultados em programações semelhantes.

Outro exemplo:

> Preset "Microfone do Púlpito" recomendado devido ao tipo de microfone configurado e ao contexto atual de pregação.

Essas explicações aumentam a confiança do operador na recomendação.

---

# Sugestões Alternativas

Além da principal recomendação, poderão ser apresentados outros presets compatíveis.

Exemplo:

```text
Sugestão Principal

✓ Violão Martin

Outras opções

• Violão Yamaha
• Violão Fingerstyle
• Violão Genérico
```

O operador poderá comparar rapidamente diferentes alternativas.

---

# Aprendizado Contínuo

Ao longo do tempo, o sistema poderá observar:

- quais sugestões foram aceitas;
- quais foram ignoradas;
- quais sofreram ajustes posteriores;
- quais presets são mais utilizados em cada contexto.

Essas informações poderão ser utilizadas futuramente para melhorar a qualidade das recomendações.

Entretanto, nesta Sprint, o foco permanece na geração das sugestões. Os mecanismos de aprendizado serão aprofundados na Sprint **K06 — Aprendizado Baseado no Histórico**.

---

# Interface do Operador

A interface poderá apresentar:

- preset recomendado;
- nível de confiança;
- motivo da recomendação;
- presets alternativos;
- botão para aplicar;
- botão para ignorar;
- botão para visualizar detalhes.

A apresentação deverá ser simples e não interromper o fluxo da operação.

---

# Critérios para Exibição

As sugestões deverão aparecer apenas quando fizerem sentido.

Exemplos:

- canal recém-criado;
- canal sem preset;
- troca de instrumento;
- alteração da programação;
- nova cena;
- solicitação explícita do operador.

O sistema deverá evitar recomendações repetitivas ou desnecessárias.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J04 — Controle Inteligente dos Instrumentos;
- J07 — Alertas Operacionais;
- J09 — Histórico em Tempo Real;
- K02 — Sugestão de Cenas;
- K03 — Acompanhamento da Liturgia;
- K06 — Aprendizado Baseado no Histórico;
- K07 — Recomendações Durante o Evento;
- K08 — IA Explicável.

As informações produzidas por essas Sprints permitirão tornar as recomendações progressivamente mais precisas.

---

# Possibilidades Futuras

A funcionalidade poderá evoluir para incluir:

- comparação entre presets;
- recomendação baseada em similaridade sonora;
- sugestões específicas por músico;
- adaptação ao ambiente acústico;
- avaliação automática dos resultados obtidos;
- geração de novos presets personalizados;
- integração com modelos avançados de IA.

Esses recursos permitirão que o Audio Copilot evolua continuamente junto com a operação da igreja.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de analisar automaticamente o contexto operacional e sugerir os presets mais adequados para cada canal da Soundcraft Ui24R.

As recomendações deverão ser contextualizadas, justificadas e apresentadas de forma clara, auxiliando o operador a encontrar rapidamente uma configuração inicial de qualidade, sem substituir sua experiência nem sua autoridade sobre a operação.
