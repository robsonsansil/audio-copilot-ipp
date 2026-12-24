# Sprint J03 — Controle Inteligente dos Microfones

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver o módulo responsável pelo gerenciamento inteligente dos microfones utilizados durante toda a programação do evento.

Esta Sprint tem como objetivo auxiliar o operador na administração dos microfones ativos, reduzindo erros operacionais, diminuindo riscos de microfonia e tornando a operação da mesa mais rápida, segura e organizada.

O Audio Copilot deverá compreender quais microfones são necessários em cada etapa da programação, sugerindo quais devem permanecer abertos, quais podem ser fechados e quais necessitam de atenção especial.

O sistema não substituirá o operador. Seu papel será fornecer recomendações em tempo real baseadas no contexto operacional do evento e no estado atual da Soundcraft Ui24R.

---

# Motivação

Durante um culto ou evento ao vivo, é comum ocorrerem situações como:

- microfones esquecidos abertos;
- pregador falando com o microfone mutado;
- músicos iniciando antes da abertura do canal;
- microfones ligados sem utilização;
- aumento do risco de microfonia;
- ruído excessivo no sistema;
- vazamento de conversas para a transmissão.

Grande parte desses problemas pode ser evitada se o sistema conhecer simultaneamente:

- a etapa atual da programação;
- os participantes presentes;
- quais microfones serão utilizados;
- o estado atual da mesa.

---

# Filosofia da Sprint

Esta Sprint não pretende automatizar completamente o acionamento dos microfones.

O objetivo é construir um sistema de assistência operacional.

Sempre que possível o Audio Copilot deverá:

- antecipar necessidades;
- alertar o operador;
- sugerir ações;
- registrar alterações.

A decisão final continuará sendo do operador.

---

# Conceito de Participante

Cada participante do evento poderá possuir um ou mais microfones associados.

Exemplo:

| Participante | Microfone |
|--------------|-----------|
| Pastor | Sem fio Azul |
| Dirigente | Sem fio Amarelo |
| Vocalista 1 | SM58 |
| Vocalista 2 | SM58 |
| Violão | DI |
| Cajón | Condensador |

Essa associação permite que o sistema compreenda automaticamente quais canais poderão ser necessários em cada etapa.

---

# Estados Operacionais dos Microfones

Cada microfone poderá assumir diferentes estados durante o evento.

Exemplo:

- Desligado
- Ligado
- Mutado
- Em uso
- Em espera
- Não previsto
- Desconectado
- Clipping detectado
- Sinal ausente

Esses estados serão continuamente atualizados a partir da comunicação com a Ui24R.

---

# Modelo Conceitual

```text
Etapa Atual
        │
        ▼
Participantes Ativos
        │
        ▼
Microfones Necessários
        │
        ▼
Estado Atual da Mesa
        │
        ▼
Análise Inteligente
        │
        ▼
Sugestões ao Operador
```

---

# Funcionalidades Previstas

O módulo deverá ser capaz de:

- identificar quais microfones pertencem à etapa atual;
- verificar quais estão ativos;
- detectar microfones esquecidos abertos;
- detectar microfones previstos porém fechados;
- sugerir abertura de canais;
- sugerir fechamento de canais;
- destacar canais prioritários;
- acompanhar alterações realizadas manualmente pelo operador.

---

# Sugestões Inteligentes

Exemplos de recomendações:

```text
Pastor iniciará a pregação.

Recomendação:

Abrir
✓ Sem fio Azul

Fechar
✓ Violão
✓ Cajón
✓ Vocal 2
```

Outro exemplo:

```text
Aviso

Microfone "Sem fio Verde"

Está aberto há 12 minutos
sem atividade detectada.

Deseja fechá-lo?
```

---

# Detecção de Situações Operacionais

O sistema deverá reconhecer situações como:

- microfone previsto ainda fechado;
- microfone aberto sem utilização;
- dois microfones muito próximos;
- canal apresentando clipping;
- ausência de sinal;
- ganho excessivo;
- ganho insuficiente;
- canal com mute inesperado.

Essas informações serão utilizadas pelas próximas Sprints para geração de alertas.

---

# Modos de Operação

## Manual

Nenhuma alteração automática.

O sistema apenas monitora.

---

## Assistido

O Audio Copilot apresenta sugestões.

Exemplo:

```text
Recomendação

Abrir:

Sem fio Azul

Ignorar
Aplicar
```

---

## Automático

Quando autorizado pelo operador, o sistema poderá:

- abrir canais previstos;
- mutar canais não utilizados;
- restaurar estados previstos para determinada etapa.

Toda alteração automática deverá ser registrada.

---

# Fluxo Operacional

```text
Mudança de Etapa
        │
        ▼
Identificar Participantes
        │
        ▼
Identificar Microfones
        │
        ▼
Consultar Estado da Mesa
        │
        ▼
Comparar Situação Atual
        │
        ▼
Gerar Recomendações
        │
        ▼
Operador Decide
```

---

# Interface Esperada

```text
Microfones

🟢 Pastor (Sem fio Azul)

Aberto

🟢 Dirigente (Sem fio Amarelo)

Aberto

🟡 Vocal 2

Previsto

🔴 Violão

Aberto sem utilização

⚠ Cajón

Clipping detectado
```

---

# Integração com a Ui24R

O módulo utilizará a API documentada na Fase 9 para acompanhar continuamente:

- estado dos canais;
- mute;
- ganho;
- medidores;
- clipping;
- alterações externas;
- sincronização entre clientes.

As recomendações serão atualizadas em tempo real.

---

# Integração com as Próximas Sprints

Esta Sprint fornecerá informações para:

- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

---

# Impacto para a Arquitetura do Audio Copilot

Esta Sprint introduz o conceito de **estado operacional dos participantes**.

Até então o sistema conhecia apenas:

- canais;
- parâmetros;
- medidores;
- cenas.

Agora ele passa a compreender também:

- quem está utilizando cada microfone;
- quando esse microfone será necessário;
- quando sua utilização terminou;
- quando existe comportamento anormal.

Essa camada permitirá que futuras funcionalidades sejam baseadas em pessoas e funções, e não apenas em canais da mesa.

---

# Critérios de Conclusão

Esta Sprint será considerada concluída quando:

- os microfones puderem ser associados aos participantes;
- o sistema compreender quais canais pertencem à etapa atual;
- recomendações puderem ser produzidas automaticamente;
- existir suporte aos modos Manual, Assistido e Automático;
- todas as alterações forem registradas.

---

# Pendências para Próximas Sprints

As próximas Sprints deverão ampliar esse módulo através de:

- integração com os instrumentos ativos;
- controle inteligente dos retornos;
- alertas automáticos de risco de microfonia;
- detecção de clipping persistente;
- monitoramento de níveis de fala;
- identificação automática de participantes;
- aprendizado dos hábitos dos operadores;
- recomendações produzidas por Inteligência Artificial.
