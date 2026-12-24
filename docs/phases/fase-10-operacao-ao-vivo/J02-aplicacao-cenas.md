# Sprint J02 — Aplicação Automática de Cenas

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver o módulo responsável por sugerir e aplicar automaticamente as cenas da Soundcraft Ui24R de acordo com o contexto operacional do evento.

Esta Sprint utiliza como base o contexto fornecido pela Sprint J01 (Navegação pela Liturgia), permitindo que o Audio Copilot determine qual configuração da mesa é mais adequada para cada momento da programação.

Diferentemente dos sistemas tradicionais, a navegação da liturgia e a aplicação das cenas permanecem completamente desacopladas.

A programação do evento descreve apenas **o que está acontecendo**, enquanto esta Sprint define **como a mesa deverá responder**.

Ao final desta Sprint, o Audio Copilot deverá ser capaz de identificar automaticamente a cena mais apropriada para cada etapa da programação, permitindo ao operador decidir entre aplicá-la automaticamente ou manualmente.

---

# Motivação

Em praticamente todos os cultos existe um conjunto de cenas utilizadas repetidamente.

Entretanto, a mesma etapa da programação pode utilizar cenas diferentes dependendo do contexto.

Exemplos:

- culto normal;
- culto com banda reduzida;
- culto jovem;
- culto infantil;
- conferência;
- casamento;
- evento especial.

Mesmo durante um único culto, duas etapas de "Louvor" podem utilizar cenas completamente diferentes.

Por esse motivo, o Audio Copilot não deverá associar rigidamente uma etapa a uma única cena.

A escolha deverá considerar o contexto operacional do momento.

---

# Princípios da Aplicação de Cenas

Esta Sprint estabelece os seguintes princípios arquiteturais:

- uma etapa pode possuir nenhuma, uma ou várias cenas recomendadas;
- uma cena nunca será obrigatória;
- o operador sempre poderá ignorar uma sugestão;
- a decisão final permanece sob controle do operador;
- o sistema deverá permitir funcionamento totalmente manual;
- todas as aplicações deverão ser registradas no histórico.

---

# Conceito de Cena

Para o Audio Copilot, uma cena representa uma configuração operacional previamente preparada para determinado contexto.

Uma cena poderá incluir:

- níveis de faders;
- mute;
- panorama;
- equalização;
- compressor;
- gate;
- auxiliares;
- efeitos;
- retornos;
- demais parâmetros suportados pela Ui24R.

---

# Critérios para Sugestão de Cena

A recomendação de uma cena poderá considerar simultaneamente diversos fatores.

Entre eles:

- etapa atual da programação;
- tipo do evento;
- participantes ativos;
- instrumentos presentes;
- microfones previstos;
- horário;
- operador responsável;
- histórico de utilização;
- configurações anteriores.

O sistema poderá combinar múltiplos critérios antes de apresentar uma sugestão.

---

# Modelo Conceitual

```text
Etapa Atual
        │
        ▼
Análise do Contexto
        │
        ▼
Pesquisa de Cenas Compatíveis
        │
        ▼
Classificação das Opções
        │
        ▼
Sugestão ao Operador
        │
        ▼
Aplicar ou Ignorar
```

---

# Associação entre Etapas e Cenas

A relação entre etapas e cenas deverá ser flexível.

Exemplo:

| Etapa | Cena |
|--------|------|
| Louvor | Louvor Completo |
| Louvor | Louvor Acústico |
| Louvor | Louvor Jovens |
| Louvor | Banda Convidada |
| Louvor | Nenhuma |

A decisão dependerá do contexto operacional.

---

# Critérios de Compatibilidade

Cada cena poderá possuir metadados como:

| Campo | Exemplo |
|--------|----------|
| Categoria | Louvor |
| Instrumentos | Violão, Teclado, Baixo |
| Participantes | Banda Completa |
| Tipo de Evento | Culto |
| Prioridade | Alta |
| Última Utilização | Data/Hora |

Esses metadados serão utilizados para selecionar a melhor cena disponível.

---

# Modos de Operação

O sistema deverá suportar três modos distintos.

## Modo Manual

Nenhuma sugestão automática é apresentada.

O operador controla totalmente a mesa.

---

## Modo Assistido

O Audio Copilot sugere a melhor cena para o momento.

A aplicação ocorre apenas após confirmação do operador.

Exemplo:

```text
Próxima etapa:

Louvor

Cena recomendada:

Louvor Completo

[Aplicar]
[Ignorar]
```

---

## Modo Automático

Quando habilitado pelo operador, a cena poderá ser aplicada automaticamente ao iniciar uma nova etapa.

Toda aplicação deverá ser registrada no histórico operacional.

---

# Fluxo Operacional

```text
Mudança de Etapa
        │
        ▼
Atualizar Contexto
        │
        ▼
Pesquisar Cenas Compatíveis
        │
        ▼
Selecionar Melhor Opção
        │
        ▼
Exibir Sugestão
        │
        ▼
Operador Decide
        │
        ├──────────────┐
        ▼              ▼
Aplicar           Ignorar
        │
        ▼
Registrar Histórico
```

---

# Tratamento de Exceções

O sistema deverá lidar com situações como:

- nenhuma cena encontrada;
- múltiplas cenas igualmente compatíveis;
- cena inexistente;
- cena removida;
- incompatibilidade entre instrumentos previstos e disponíveis;
- alteração manual da programação;
- operador rejeitando repetidamente sugestões.

Nessas situações, a operação da mesa nunca deverá ser interrompida.

---

# Interface Esperada

A interface poderá apresentar informações como:

```text
Etapa Atual

Louvor

Cena Recomendada

Louvor Completo

Compatibilidade

97%

Motivo

Banda completa
Todos os instrumentos previstos encontrados

[Aplicar]

[Escolher Outra]

[Ignorar]
```

---

# Integração com a Ui24R

Após a confirmação da aplicação, o módulo deverá:

- localizar a cena correspondente;
- enviar o comando adequado para a Ui24R;
- acompanhar a sincronização da mesa;
- confirmar o carregamento da cena;
- atualizar o estado interno do Audio Copilot.

Toda a comunicação utilizará a especificação produzida na Fase 9.

---

# Integração com as Próximas Sprints

Esta Sprint fornecerá informações para:

- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

---

# Impacto para a Arquitetura do Audio Copilot

Esta Sprint introduz o conceito de **motor de recomendação de cenas**.

A decisão sobre qual cena utilizar deixa de depender exclusivamente do operador e passa a considerar automaticamente o contexto operacional do evento.

Entretanto, a autoridade final permanece sempre com o operador.

Essa arquitetura permite aumentar significativamente a velocidade da operação sem eliminar a flexibilidade necessária para eventos ao vivo.

---

# Critérios de Conclusão

Esta Sprint será considerada concluída quando:

- existir um mecanismo de associação entre contexto e cenas;
- o sistema conseguir sugerir cenas automaticamente;
- o operador puder aceitar ou rejeitar sugestões;
- houver suporte aos modos Manual, Assistido e Automático;
- toda aplicação de cena for registrada no histórico.

---

# Pendências para Próximas Sprints

As próximas Sprints deverão ampliar esse mecanismo através de:

- ativação inteligente de microfones;
- ativação automática de instrumentos;
- controle dos retornos;
- sugestões dinâmicas de alteração de cena;
- alertas operacionais;
- aprendizado baseado no histórico de utilização;
- recomendações produzidas por inteligência artificial.
