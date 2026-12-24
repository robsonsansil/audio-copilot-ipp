# Sprint J09 — Histórico em Tempo Real

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver um painel de histórico operacional em tempo real capaz de apresentar, de forma organizada e cronológica, todos os eventos relevantes ocorridos durante a operação da Soundcraft Ui24R.

Diferentemente da Sprint **J08 — Registro das Alterações**, cujo objetivo é armazenar permanentemente todas as modificações realizadas na mesa, esta Sprint tem como foco disponibilizar ao operador uma visualização dinâmica da operação em andamento, permitindo acompanhar imediatamente tudo o que está acontecendo.

O histórico em tempo real deverá funcionar como uma linha do tempo operacional da mesa de som, tornando a operação mais transparente e facilitando a identificação de alterações recentes.

---

# Visão Geral

Durante uma programação ao vivo, diversas alterações podem ocorrer simultaneamente.

Entre elas:

- movimentação de faders;
- aplicação de cenas;
- alteração de presets;
- ajustes de equalização;
- mudanças de ganho;
- abertura e fechamento de microfones;
- alterações realizadas por outros operadores;
- sugestões do Audio Copilot;
- alertas operacionais;
- mudanças na liturgia.

Nem sempre o operador consegue acompanhar todas essas modificações apenas observando a interface da mesa.

O Histórico em Tempo Real deverá apresentar essas informações em ordem cronológica, permitindo compreender rapidamente o que acabou de acontecer.

---

# Filosofia do Histórico

O histórico não deverá funcionar apenas como um log técnico.

Seu objetivo é contar a "história" da operação.

Cada evento deverá possuir contexto suficiente para que o operador compreenda:

- o que aconteceu;
- quando aconteceu;
- quem realizou a alteração;
- qual recurso foi afetado;
- qual foi o impacto operacional.

Essa abordagem permitirá que o histórico seja útil mesmo durante eventos longos e complexos.

---

# Eventos Apresentados

O painel poderá exibir eventos como:

## Operação da Mesa

- alteração de fader;
- mudança de ganho;
- mute;
- unmute;
- alteração de panorama;
- mudança de Aux Send;
- alteração de equalização;
- compressor;
- gate;
- efeitos.

---

## Cenas e Presets

- carregamento de cenas;
- aplicação de presets;
- alteração manual de cenas;
- recomendações de mudança de cena;
- criação de novas cenas.

---

## Liturgia

- mudança de etapa da programação;
- início do louvor;
- início da pregação;
- avisos;
- apresentações especiais;
- encerramento.

---

## Alertas

Também deverão aparecer no histórico:

- clipping;
- feedback detectado;
- ausência de sinal;
- perda de comunicação;
- alteração externa;
- reconexão da mesa;
- recuperação da interface.

---

## Ações do Audio Copilot

O sistema também deverá registrar suas próprias ações, como:

- sugestão apresentada;
- alerta emitido;
- recomendação ignorada;
- recomendação aceita;
- sugestão cancelada.

Isso permitirá compreender como o sistema auxiliou durante a operação.

---

# Organização Cronológica

Os eventos deverão ser apresentados em ordem temporal.

Exemplo:

```text
10:00:02
Culto iniciado

10:01:15
Cena "Louvor" carregada

10:03:40
CH05
Fader ajustado

10:05:18
Microfone do Pastor aberto

10:07:52
Alerta:
Clipping detectado no CH02

10:08:10
Sugestão:
Carregar Cena "Pregação"

10:08:22
Cena "Pregação" aplicada

10:12:30
Alteração externa detectada
CH03 Gain +2 dB
```

Essa organização facilitará o acompanhamento da programação em tempo real.

---

# Agrupamento Inteligente

Para evitar excesso de informações, eventos semelhantes poderão ser agrupados.

Por exemplo:

Durante o ajuste contínuo de um fader:

```text
CH04
Fader
-18 → -12 dB
(6 alterações agrupadas)
```

Da mesma forma:

```text
EQ CH05
4 parâmetros alterados
```

ou

```text
Cena "Louvor"

12 parâmetros modificados
```

O objetivo é reduzir a poluição visual sem perder informações relevantes.

---

# Filtros

O operador poderá filtrar os eventos exibidos.

Exemplos:

- Todos os eventos;
- Apenas alertas;
- Apenas alterações de canais;
- Apenas cenas;
- Apenas sugestões do Audio Copilot;
- Apenas alterações externas;
- Apenas eventos críticos.

Esses filtros facilitarão o acompanhamento da operação.

---

# Pesquisa

O painel também poderá permitir pesquisas rápidas.

Exemplos:

- CH05;
- Pastor;
- Violão;
- Cena Pregação;
- EQ;
- Aux 3;
- Clipping;
- Feedback.

Isso permitirá localizar rapidamente eventos específicos ocorridos durante a programação.

---

# Destaque para Eventos Importantes

Eventos críticos poderão permanecer destacados por determinado período.

Exemplo:

🔴 Clipping contínuo no Master

🟠 Alteração externa detectada

🟡 Microfone aberto sem utilização

Esses destaques auxiliarão o operador a identificar rapidamente situações relevantes.

---

# Relação com o Registro Permanente

Embora utilize os mesmos dados registrados pela Sprint J08, esta Sprint possui objetivo diferente.

| J08 | J09 |
|------|------|
| Registro permanente | Visualização em tempo real |
| Auditoria | Operação ao vivo |
| Histórico completo | Linha do tempo operacional |
| Base de dados | Interface de acompanhamento |

Assim, ambas as funcionalidades trabalham de forma complementar.

---

# Interface do Operador

O painel poderá apresentar:

- horário do evento;
- ícone da categoria;
- canal envolvido;
- operador responsável;
- origem da alteração;
- descrição resumida;
- nível de criticidade;
- ação sugerida (quando existir).

O operador deverá compreender imediatamente o significado de cada evento.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J10 — Assumir Controle Manual.

O histórico em tempo real atuará como ponto central de visualização das informações produzidas pelas demais funcionalidades do Audio Copilot.

---

# Possibilidades Futuras

O painel poderá evoluir para incluir funcionalidades como:

- reprodução da linha do tempo da operação;
- sincronização com gravações de áudio e vídeo;
- marcação de eventos importantes;
- exportação da linha do tempo;
- comparação entre diferentes programações;
- estatísticas de operação;
- indicadores de desempenho dos operadores;
- integração com relatórios automáticos.

Esses recursos ampliarão significativamente a capacidade de análise do sistema.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá disponibilizar um histórico operacional em tempo real, organizado cronologicamente e integrado às demais funcionalidades do sistema.

O operador poderá acompanhar continuamente tudo o que ocorre na Soundcraft Ui24R, compreender rapidamente alterações recentes, identificar eventos críticos e manter plena consciência situacional durante toda a programação, tornando a operação mais segura, transparente e eficiente.
