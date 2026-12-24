# Sprint L03 — Controle Adaptativo de Ganho

**Fase:** 12 — IA de Engenharia de Áudio

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um sistema de Inteligência Artificial capaz de adaptar continuamente o nível operacional dos canais da Soundcraft Ui24R de acordo com o contexto da programação, as características do locutor ou músico e o comportamento do sinal de áudio.

O objetivo desta Sprint não é substituir o operador na regulagem inicial do sistema, mas manter automaticamente uma operação estável diante das constantes mudanças que ocorrem durante um evento ao vivo, reduzindo a necessidade de intervenções manuais e prevenindo situações que possam comprometer a qualidade da sonorização.

---

# Visão Geral

Durante uma programação é comum que o mesmo microfone seja utilizado por pessoas completamente diferentes.

Alguns participantes falam muito baixo.

Outros falam extremamente alto.

Há quem mantenha distância constante do microfone e há quem aproxime excessivamente a cápsula da boca.

Essas mudanças normalmente obrigam o operador a realizar ajustes constantes de ganho ou volume durante toda a programação.

O Audio Copilot deverá identificar automaticamente essas mudanças de comportamento e adaptar o canal de forma inteligente, preservando a inteligibilidade da voz e reduzindo riscos de clipping, saturação e microfonia.

---

# Filosofia do Controle Adaptativo

O Controle Adaptativo de Ganho não deverá funcionar como um simples Auto Gain.

Sua função será compreender o contexto operacional antes de qualquer intervenção.

A IA deverá considerar simultaneamente:

- intensidade média da voz;
- picos de sinal;
- dinâmica da fala;
- distância estimada do microfone;
- comportamento histórico do canal;
- alterações recentes realizadas pelo operador;
- configuração atual da mesa;
- risco de clipping;
- risco de microfonia;
- mudanças de locutor.

A partir dessa análise, a IA decidirá se existe necessidade de adaptação.

---

# Adaptação ao Perfil Vocal

Cada pessoa possui um comportamento vocal diferente.

A IA deverá reconhecer essas diferenças automaticamente.

Exemplos:

- voz baixa e constante;
- voz forte e constante;
- voz extremamente dinâmica;
- locutor que se afasta do microfone;
- locutor que aproxima excessivamente o microfone;
- fala lenta;
- fala rápida;
- voz grave;
- voz aguda.

Essas características deverão compor um perfil operacional temporário durante a utilização do canal.

---

# Mudança de Locutor

Um dos principais objetivos desta Sprint é identificar mudanças bruscas de perfil vocal.

Exemplo:

Uma mulher utiliza o microfone com volume muito baixo.

O operador aumenta o nível do canal para compensar.

Logo em seguida, o mesmo microfone é entregue a um homem com voz significativamente mais intensa.

Sem qualquer adaptação, esse novo cenário pode provocar:

- clipping;
- saturação;
- aumento excessivo do volume;
- microfonia.

Ao identificar essa mudança de contexto, a IA poderá adaptar preventivamente o nível do canal antes que esses problemas ocorram.

---

# Processo de Decisão

A adaptação deverá ocorrer em etapas.

```text
Canal monitorado

↓

Mudança significativa detectada

↓

Novo perfil vocal identificado

↓

Avaliação de risco

↓

Necessária adaptação?

↓

SIM

↓

Aplicar pequena correção

↓

Monitorar resultado

↓

Nova avaliação

↓

Estabilizado?

↓

Encerrar adaptação
```

Todo o processo deverá ocorrer continuamente durante a operação.

---

# Estratégias de Adaptação

Sempre que possível, a IA deverá priorizar alterações menos invasivas.

A ordem preferencial poderá ser:

1. ajuste do fader do canal;
2. ajuste do envio para os retornos;
3. pequenas compensações na equalização;
4. alteração do ganho do pré-amplificador apenas quando estritamente necessário.

Essa estratégia minimiza impactos na mixagem geral e preserva a estabilidade da sonorização.

---

# Aprendizado Contínuo

Ao longo do tempo, o Audio Copilot poderá aprender características recorrentes dos participantes da igreja.

Exemplos:

- pessoas que sempre falam muito baixo;
- pessoas que utilizam o microfone muito próximo da boca;
- pregadores com grande dinâmica vocal;
- músicos que normalmente apresentam variações intensas de volume.

Essas informações permitirão antecipar ajustes antes mesmo das primeiras palavras.

O aprendizado deverá ser continuamente refinado com base no histórico de utilização.

---

# Limites de Segurança

Toda adaptação deverá respeitar parâmetros configuráveis pelo operador.

Exemplos:

- variação máxima permitida por intervenção;
- intervalo mínimo entre ajustes;
- tempo mínimo de estabilização;
- limite máximo de alterações consecutivas;
- limite mínimo de confiança para atuação.

Caso qualquer limite seja atingido, novas alterações deverão ser interrompidas.

---

# Explicabilidade

Toda adaptação realizada pela IA deverá possuir uma justificativa técnica.

Exemplos:

> Foi identificada mudança significativa no perfil vocal do canal CH03.

> O nível médio aumentou 16 dB em relação aos últimos 30 segundos.

> Foi aplicada redução preventiva de 2 dB para manter a estabilidade do sistema.

O operador deverá compreender claramente por que cada intervenção ocorreu.

---

# Registro das Adaptações

Cada ajuste executado deverá ser registrado automaticamente.

O histórico poderá conter:

- data e horário;
- canal afetado;
- perfil vocal identificado;
- nível anterior;
- nível ajustado;
- motivo da adaptação;
- duração da intervenção;
- resultado obtido;
- nível de confiança da IA.

Essas informações alimentarão o processo de aprendizado contínuo.

---

# Integração com Outras Sprints

Esta Sprint utiliza informações provenientes de:

- L01 — Detecção Inteligente de Microfonia;
- L02 — Correção Inteligente de Microfonia;
- L06 — Detecção Inteligente de Plosivas;
- L07 — Detecção Inteligente de Clipping;
- L11 — Monitor Inteligente de Saúde da Mesa;
- L12 — Recomendações Inteligentes de Correção.

Também se integra às funcionalidades desenvolvidas anteriormente:

- K05 — Identificação de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K08 — IA Explicável;
- K09 — Modos da IA;
- I15 — RTA e Medidores;
- I19 — Medidores em Tempo Real.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- reconhecimento automático de locutores por características vocais;
- associação do perfil vocal aos participantes cadastrados;
- adaptação automática conforme o tipo de evento;
- perfis específicos para pregadores, músicos e dirigentes;
- integração com reconhecimento de vídeo para identificação visual do locutor;
- modelos de aprendizado personalizados para cada igreja.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de compreender continuamente o comportamento dos canais de voz, identificar mudanças de contexto operacional, reconhecer diferentes perfis vocais e adaptar de forma inteligente os níveis de operação da Soundcraft Ui24R.

As adaptações deverão ocorrer de maneira gradual, segura, transparente e supervisionada, preservando a qualidade da sonorização, reduzindo a necessidade de intervenções manuais e prevenindo situações como clipping, saturação e microfonia.

Esta Sprint representa a evolução do tradicional controle automático de ganho para um sistema adaptativo baseado em contexto, aprendizado e comportamento, aproximando a atuação da IA da tomada de decisão de um engenheiro de áudio experiente.
