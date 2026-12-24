# Sprint K04 — Lembretes Inteligentes

**Fase:** 11 — IA Operacional

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de identificar situações relevantes durante a operação ao vivo e apresentar lembretes oportunos ao operador, reduzindo esquecimentos e auxiliando na condução da programação.

O objetivo desta Sprint não é interromper o operador nem gerar excesso de notificações, mas oferecer lembretes contextuais, discretos e úteis, sempre considerando o momento da programação e o estado atual da Soundcraft Ui24R.

A decisão de agir sobre qualquer lembrete continuará sendo exclusivamente do operador.

---

# Visão Geral

Durante uma programação ao vivo, o operador precisa acompanhar simultaneamente diversos aspectos da operação.

Entre eles:

- andamento da liturgia;
- estado dos canais;
- mudanças de cena;
- utilização dos microfones;
- níveis de áudio;
- retornos;
- efeitos;
- participação de músicos;
- solicitações do pastor.

Em meio a essas atividades, é natural que determinados procedimentos sejam esquecidos.

O Audio Copilot deverá atuar como um assistente operacional, lembrando o operador apenas quando identificar situações que realmente mereçam atenção.

---

# Filosofia da Funcionalidade

Os lembretes deverão ser:

- contextuais;
- oportunos;
- discretos;
- objetivos;
- facilmente descartáveis.

O sistema deverá evitar gerar excesso de notificações.

O objetivo é reduzir a carga cognitiva do operador, e não aumentá-la.

Sempre que possível, um lembrete deverá explicar por que está sendo apresentado.

---

# Situações Monitoradas

A IA poderá acompanhar continuamente diversos eventos da operação.

Exemplos:

- mudança de etapa da liturgia;
- troca de cena;
- ativação de novos canais;
- desligamento inesperado de canais;
- alteração significativa dos níveis;
- utilização prolongada de um microfone;
- retorno elevado;
- canais sem utilização.

Cada situação poderá gerar lembretes específicos.

---

# Tipos de Lembretes

## Operacionais

Relacionados ao funcionamento da mesa.

Exemplos:

- canal permanece mutado;
- microfone continua aberto;
- efeito continua habilitado;
- retorno permanece elevado;
- canal com ganho excessivo.

---

## Litúrgicos

Relacionados ao andamento da programação.

Exemplos:

- aproximação da pregação;
- preparação para a Santa Ceia;
- retorno do louvor;
- apresentação infantil prevista;
- encerramento da programação.

---

## Técnicos

Relacionados à qualidade do áudio.

Exemplos:

- clipping frequente;
- canal próximo da saturação;
- compressor trabalhando excessivamente;
- ausência de sinal em canal ativo;
- ruído identificado.

---

## Configuração

Relacionados ao estado da mesa.

Exemplos:

- phantom power desligado;
- preset ainda não aplicado;
- cena diferente da esperada;
- canal sem nome;
- parâmetros alterados manualmente.

---

# Processo de Geração dos Lembretes

O Audio Copilot poderá executar continuamente o seguinte processo:

```text
Estado atual da mesa
          │
          ▼
Monitoramento contínuo
          │
          ▼
Identificação de eventos
          │
          ▼
Avaliação da relevância
          │
          ▼
Geração do lembrete
          │
          ▼
Exibição ao operador
```

Somente eventos considerados relevantes deverão gerar notificações.

---

# Priorização

Os lembretes poderão ser classificados por prioridade.

| Prioridade | Descrição |
|------------|-----------|
| Alta | Situações que exigem atenção imediata. |
| Média | Situações importantes, mas não críticas. |
| Baixa | Sugestões e observações operacionais. |

Essa classificação permitirá ao operador identificar rapidamente quais situações merecem maior atenção.

---

# Exemplos de Lembretes

Durante um culto, o operador poderá receber mensagens como:

> O microfone do púlpito permanece aberto há vários minutos sem atividade detectada.

> O canal do playback continua ativo após o término da música.

> O retorno do vocalista permanece acima do nível normalmente utilizado.

> Foi detectado clipping recorrente no canal CH03.

> O canal do teclado ainda utiliza um preset genérico.

Os lembretes deverão ser curtos e objetivos.

---

# Frequência das Notificações

O Audio Copilot deverá evitar repetir constantemente o mesmo aviso.

Para isso, poderá utilizar mecanismos como:

- intervalo mínimo entre notificações;
- agrupamento de eventos semelhantes;
- descarte automático de eventos resolvidos;
- redução de lembretes repetitivos.

O objetivo é evitar fadiga operacional.

---

# Explicação do Lembrete

Sempre que possível, a IA deverá informar por que o lembrete foi gerado.

Exemplo:

> O clipping foi detectado porque o nível do canal ultrapassou repetidamente o limite seguro durante os últimos segundos.

Ou:

> O microfone continua aberto porque permanece desmutado, embora não exista atividade de áudio detectada.

Essas explicações facilitarão a tomada de decisão.

---

# Interface do Operador

A interface poderá apresentar:

- título do lembrete;
- descrição resumida;
- prioridade;
- horário da ocorrência;
- canal envolvido;
- botão para ignorar;
- botão para visualizar detalhes;
- botão para marcar como resolvido.

Os lembretes deverão permanecer organizados em uma área específica da interface.

---

# Histórico

Todos os lembretes poderão ser registrados.

Exemplo:

```text
19:08
Microfone do púlpito aberto

19:27
Clipping detectado no CH03

19:43
Retorno AUX 4 elevado

20:11
Playback permanece ativo
```

Esse histórico poderá ser utilizado posteriormente para análises e aprendizado.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- K03 — Acompanhamento da Liturgia;
- K05 — Identificação de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K07 — Recomendações Durante o Evento;
- K08 — IA Explicável;
- K09 — Modos da IA.

Os lembretes inteligentes utilizarão as informações produzidas por essas Sprints para gerar notificações cada vez mais relevantes.

---

# Possibilidades Futuras

A funcionalidade poderá evoluir para incluir:

- lembretes personalizados por operador;
- adaptação ao perfil da igreja;
- lembretes baseados em padrões históricos;
- priorização dinâmica conforme o andamento da programação;
- integração com dispositivos móveis;
- notificações por voz;
- resumo automático das pendências da operação.

Esses recursos tornarão o Audio Copilot um assistente cada vez mais proativo.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de monitorar continuamente o estado da Soundcraft Ui24R e o contexto da programação, gerando lembretes inteligentes, contextualizados e não intrusivos.

As notificações deverão auxiliar o operador na condução da programação, reduzindo esquecimentos e aumentando a segurança operacional, sempre preservando a autoridade do operador e evitando excesso de intervenções.
