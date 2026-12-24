# Sprint L10 — Detecção Inteligente de Ausência de Sinal

**Fase:** 12 — IA de Engenharia de Áudio

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um sistema de Inteligência Artificial capaz de identificar automaticamente situações em que um canal da Soundcraft Ui24R deveria estar produzindo sinal, mas permanece sem atividade, distinguindo essa condição de situações normais da programação.

O objetivo desta Sprint não é apenas detectar silêncio em um canal, mas compreender o contexto operacional e identificar ausências inesperadas de sinal que possam indicar falhas técnicas, erros operacionais ou problemas de configuração.

---

# Visão Geral

Durante uma programação ao vivo, diversos canais permanecem em silêncio por longos períodos.

Isso é absolutamente normal.

Por exemplo:

- um instrumento que ainda não começou a tocar;
- um microfone que não está sendo utilizado;
- um playback aguardando o momento correto;
- um retorno sem utilização temporária.

Entretanto, existem situações em que determinado canal deveria estar ativo e não apresenta qualquer sinal.

O Audio Copilot deverá identificar automaticamente essas situações e alertar o operador antes que comprometam a programação.

---

# Filosofia da Detecção

A IA não deverá monitorar apenas níveis de áudio.

Ela deverá responder continuamente à seguinte pergunta:

> **Este canal deveria estar produzindo sinal neste momento?**

Somente quando a resposta for positiva e o sinal estiver ausente deverá ser considerada uma possível anomalia.

---

# Análise Contextual

Antes de emitir qualquer alerta, a IA deverá analisar diversos fatores.

Entre eles:

- etapa atual da liturgia;
- cena atualmente carregada;
- instrumento esperado;
- microfone previsto para utilização;
- histórico recente do canal;
- alterações realizadas pelo operador;
- canais semelhantes em funcionamento;
- comportamento da banda.

Essa análise reduzirá significativamente a ocorrência de falsos positivos.

---

# Exemplos de Situações

A IA poderá identificar cenários como:

### Exemplo 1

O pastor inicia a pregação.

O canal do púlpito permanece sem sinal.

↓

Possível ausência de áudio.

---

### Exemplo 2

O playback foi iniciado.

O canal correspondente permanece silencioso.

↓

Possível falha de conexão.

---

### Exemplo 3

O guitarrista inicia a música.

O canal continua sem qualquer atividade.

↓

Possível problema no instrumento, pedal, cabo ou DI Box.

---

### Exemplo 4

Durante uma oração, o teclado permanece sem sinal.

↓

Situação considerada normal.

Nenhum alerta deverá ser emitido.

---

# Identificação da Provável Causa

Sempre que possível, a IA deverá estimar a origem mais provável da ausência de sinal.

Exemplos:

- canal mutado;
- fader totalmente reduzido;
- cabo desconectado;
- mau contato;
- cabo defeituoso;
- transmissor sem bateria;
- instrumento desligado;
- DI Box sem alimentação;
- Phantom Power ausente;
- cena incorreta;
- roteamento inadequado.

O objetivo é orientar rapidamente o operador.

---

# Correlação entre Eventos

A IA deverá correlacionar múltiplas informações.

Por exemplo:

Canal sem sinal

+

Transmissor conectado

+

Sem alteração de cena

+

Instrumento previsto na liturgia

↓

Alta probabilidade de problema físico.

Outro exemplo:

Canal sem sinal

+

Fader em funcionamento

+

Canal mutado

↓

Provável erro operacional.

---

# Classificação da Gravidade

Cada ocorrência poderá receber uma classificação.

| Nível | Situação |
|--------|----------|
| Baixo | Canal silencioso sem impacto imediato. |
| Moderado | Ausência inesperada de sinal. |
| Alto | Canal essencial permaneceu sem áudio. |
| Crítico | Perda de sinal comprometendo a programação. |

---

# Recomendações ao Operador

Quando apropriado, a IA poderá sugerir ações como:

- verificar o cabo;
- conferir o transmissor sem fio;
- verificar a bateria;
- confirmar o roteamento;
- conferir Phantom Power;
- verificar se o canal está mutado;
- conferir o patch da mesa;
- testar outro microfone;
- verificar a DI Box.

As recomendações deverão ser objetivas e compatíveis com o nível de confiança da análise.

---

# Aprendizado Contínuo

O Audio Copilot poderá aprender padrões recorrentes.

Exemplos:

- determinado microfone costuma permanecer desligado antes da programação;
- determinado playback frequentemente demora para iniciar;
- determinado músico conecta o instrumento apenas no momento da execução;
- determinado canal apresenta falhas recorrentes.

Essas informações permitirão reduzir alertas desnecessários.

---

# Explicabilidade

Toda ocorrência deverá possuir justificativa técnica.

Exemplos:

> O canal CH06 permaneceu sem atividade durante 25 segundos após o início previsto da execução.

> O canal deveria estar ativo de acordo com a cena atual.

> Não foram identificadas alterações de fader ou mute que justifiquem a ausência de sinal.

O operador deverá compreender claramente por que a IA emitiu o alerta.

---

# Registro das Ocorrências

Cada evento deverá ser registrado automaticamente.

O histórico poderá armazenar:

- data e horário;
- canal;
- duração da ausência;
- contexto operacional;
- provável causa;
- recomendações emitidas;
- ação realizada pelo operador;
- nível de confiança.

Esses registros alimentarão o processo de aprendizado contínuo.

---

# Integração com Outras Sprints

Esta Sprint utiliza informações provenientes de:

- L08 — Detecção Inteligente de Cabos Defeituosos;
- L09 — Detecção Inteligente de Mau Contato;
- L11 — Monitor Inteligente de Saúde da Mesa;
- L12 — Recomendações Inteligentes de Correção.

Também utiliza funcionalidades desenvolvidas anteriormente:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- K03 — Acompanhamento da Liturgia;
- K05 — Identificação de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K08 — IA Explicável;
- I19 — Medidores em Tempo Real;
- I20 — Alterações Externas.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- reconhecimento automático dos participantes por visão computacional;
- integração com transmissores sem fio para monitoramento de bateria e conexão;
- monitoramento inteligente de instrumentos digitais;
- integração com sistemas Dante e AES67;
- análise automática do fluxo completo do sinal (Signal Path);
- previsão de falhas antes da perda efetiva do áudio.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de identificar automaticamente situações em que um canal deveria estar produzindo áudio, mas permanece sem atividade, distinguindo essas ocorrências de silêncios naturais da programação.

As análises deverão considerar o contexto operacional, a liturgia, a cena ativa e o histórico do sistema, permitindo diagnósticos precisos, explicáveis e acompanhados de recomendações técnicas.

Esta Sprint representa a evolução da simples monitoração de níveis para uma análise inteligente do fluxo operacional da sonorização, aproximando o Audio Copilot da forma como um engenheiro de áudio experiente identifica rapidamente problemas durante um evento ao vivo.
