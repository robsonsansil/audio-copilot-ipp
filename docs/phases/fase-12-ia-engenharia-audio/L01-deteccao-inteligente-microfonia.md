# Sprint L01 — Detecção Inteligente de Microfonia

**Fase:** 12 — IA de Engenharia de Áudio

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um sistema de Inteligência Artificial capaz de identificar precocemente situações com potencial de microfonia durante a operação da Soundcraft Ui24R, analisando continuamente o comportamento acústico do sistema, reconhecendo padrões de risco e alertando o operador antes que a realimentação acústica comprometa a qualidade da sonorização.

Esta Sprint é responsável exclusivamente pela detecção inteligente da microfonia. A aplicação automática de correções será tratada na Sprint **L02 — Correção Inteligente de Microfonia**.

---

# Visão Geral

A microfonia é uma das ocorrências mais críticas em sistemas de sonorização ao vivo.

Embora normalmente seja percebida apenas quando o feedback já está instalado, diversos sinais antecedem sua ocorrência.

O objetivo desta Sprint é permitir que o Audio Copilot identifique esses sinais precocemente, analisando continuamente o comportamento do áudio, compreendendo o contexto operacional e estimando o risco de ocorrência antes que a microfonia seja percebida pelo operador ou pela congregação.

A IA deverá atuar continuamente durante toda a programação, sem interferir na operação da mesa, funcionando como um engenheiro de áudio virtual responsável pelo monitoramento permanente da estabilidade acústica do ambiente.

---

# Filosofia da Detecção

A detecção não deverá ser baseada apenas na identificação de frequências de feedback.

O sistema deverá compreender o contexto completo da operação.

Entre os fatores analisados poderão estar:

- intensidade do sinal;
- comportamento espectral;
- frequência predominante;
- persistência da frequência;
- velocidade de crescimento da energia;
- dinâmica do canal;
- ganho aplicado;
- posição do fader;
- envios para os retornos (AUX);
- configuração do equalizador;
- atuação do compressor;
- atuação do gate;
- comportamento histórico do canal;
- mudanças recentes na operação.

A combinação dessas informações permitirá identificar tendências de microfonia com maior precisão e menor incidência de falsos positivos.

---

# Reconhecimento de Contexto

A IA deverá compreender que uma microfonia nem sempre é consequência de uma configuração incorreta da mesa.

Ela poderá ser causada por mudanças no contexto operacional.

Exemplos:

- troca de locutor;
- mudança de posição do microfone;
- aproximação do microfone ao retorno;
- alteração do posicionamento do operador;
- aumento recente do ganho;
- alteração do volume do retorno;
- abertura simultânea de diversos microfones.

Essas informações deverão fazer parte do processo de decisão da IA.

---

# Perfis Vocais

O sistema deverá reconhecer automaticamente diferenças entre perfis vocais.

Por exemplo:

- locutores que falam muito baixo;
- locutores que falam muito alto;
- vozes graves;
- vozes agudas;
- grande variação dinâmica;
- distância em relação ao microfone.

Mudanças bruscas de perfil vocal poderão aumentar significativamente o risco de microfonia.

Um exemplo típico ocorre quando um operador aumenta o nível de um microfone para um locutor com voz baixa e, logo em seguida, esse mesmo microfone é utilizado por outra pessoa com voz muito mais intensa.

Nessas situações, a IA deverá identificar a mudança de contexto e elevar o nível de atenção para esse canal.

---

# Fontes de Informação

Para identificar situações de risco, a IA poderá utilizar simultaneamente informações provenientes de:

- medidores em tempo real;
- RTA (Real Time Analyzer);
- medidores de pico;
- níveis RMS;
- histórico dos canais;
- histórico das cenas;
- comportamento dos retornos;
- configurações da mesa;
- alterações realizadas pelo operador.

Quanto maior a quantidade de informações disponíveis, maior será a confiabilidade da detecção.

---

# Classificação de Risco

Ao invés de apenas informar a existência de microfonia, a IA deverá estimar o nível de risco.

Exemplo:

| Nível | Situação |
|--------|----------|
| Baixo | Operação normal. |
| Moderado | Tendência inicial de instabilidade. |
| Alto | Grande probabilidade de ocorrência de microfonia. |
| Crítico | Feedback iminente ou em desenvolvimento. |

Essa classificação permitirá respostas mais adequadas nas Sprints seguintes.

---

# Explicabilidade

Sempre que possível, a IA deverá justificar sua análise.

Exemplos:

> Foi identificado aumento contínuo da energia em 2,7 kHz durante os últimos 3 segundos.

ou

> O canal CH04 sofreu aumento recente de ganho e apresentou mudança significativa no perfil vocal do locutor.

ou

> O risco de microfonia aumentou devido à aproximação do microfone em relação ao retorno de palco.

Essa abordagem segue os princípios definidos na Sprint **K08 — IA Explicável**.

---

# Registro das Ocorrências

Toda detecção deverá ser registrada automaticamente.

Cada ocorrência poderá armazenar:

- data e horário;
- canal envolvido;
- frequência predominante;
- gravidade;
- nível de confiança;
- contexto operacional;
- possíveis causas;
- recomendações emitidas.

Esses registros alimentarão o histórico utilizado pelo processo de aprendizado contínuo da IA.

---

# Integração com Outras Sprints

Esta Sprint fornece informações para diversas funcionalidades da Fase 12.

Entre elas:

- L02 — Correção Inteligente de Microfonia;
- L03 — Controle Adaptativo de Ganho;
- L04 — Equalização Adaptativa;
- L11 — Monitor Inteligente de Saúde da Mesa;
- L12 — Recomendações Inteligentes de Correção.

Também utiliza conhecimentos desenvolvidos nas fases anteriores, especialmente:

- K05 — Identificação de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K08 — IA Explicável;
- I15 — RTA e Medidores;
- I19 — Medidores em Tempo Real.

---

# Possibilidades Futuras

A evolução desta funcionalidade poderá incluir:

- reconhecimento automático de locutores;
- identificação do microfone responsável;
- estimativa do retorno responsável pelo ciclo de feedback;
- previsão antecipada de microfonia;
- aprendizado das características acústicas do templo;
- identificação automática das frequências mais críticas de cada ambiente;
- adaptação contínua aos padrões específicos de operação da igreja.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de monitorar continuamente a operação da Soundcraft Ui24R, compreender o contexto acústico do ambiente, identificar tendências de microfonia antes que elas se tornem críticas, explicar os fatores que contribuíram para essa análise e registrar todas as ocorrências para utilização pelas demais funcionalidades de Inteligência Artificial.

Esta Sprint constitui a base para os mecanismos inteligentes de prevenção e correção de microfonia desenvolvidos nas etapas seguintes da Fase 12.
