# Sprint J06 — Sugestão Inteligente de Mudança de Cena

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver um mecanismo inteligente capaz de sugerir ao operador o momento mais adequado para realizar a troca de cena durante uma programação ao vivo.

O objetivo desta Sprint não é trocar automaticamente as cenas, mas atuar como um copiloto operacional, analisando continuamente o contexto da programação e indicando, quando apropriado, que uma mudança de cena pode ser necessária.

Diferentemente de um sistema baseado em uma sequência fixa de cenas, esta Sprint deverá operar de forma dinâmica, permitindo que a ordem da programação seja alterada livremente pelo operador sem comprometer o funcionamento do Audio Copilot.

---

# Visão Geral

Em uma programação ao vivo, a sequência das cenas raramente é totalmente previsível.

Diversos fatores podem alterar a ordem originalmente planejada, como:

- mudança da liturgia durante o culto;
- inclusão ou remoção de músicas;
- alteração na ordem da programação;
- mudança do pregador;
- participação especial;
- testemunhos;
- avisos inesperados;
- problemas técnicos;
- decisões tomadas durante o evento.

Por esse motivo, o Audio Copilot não deverá assumir uma sequência rígida de cenas.

Em vez disso, deverá compreender o contexto atual e sugerir possíveis mudanças quando identificar evidências consistentes de que uma nova configuração poderá ser necessária.

---

# Funcionamento Geral

Durante toda a programação, o sistema permanecerá monitorando continuamente diversos elementos da operação, incluindo:

- cena atualmente ativa;
- liturgia planejada;
- canais em utilização;
- microfones ativos;
- instrumentos presentes;
- alterações realizadas pelo operador;
- mudanças no palco;
- eventos registrados durante a operação.

A partir dessas informações, o sistema poderá identificar padrões compatíveis com outra cena previamente cadastrada.

Quando houver confiança suficiente, poderá apresentar uma sugestão ao operador.

---

# Filosofia de Funcionamento

O Audio Copilot deverá atuar como um sistema de apoio à decisão.

A decisão final sobre qualquer mudança de cena permanecerá sempre sob responsabilidade do operador.

O sistema poderá sugerir:

- manutenção da cena atual;
- mudança para outra cena existente;
- criação de uma nova cena;
- atualização de uma cena existente.

Nunca deverá assumir que uma sugestão será automaticamente executada.

---

# Critérios para Sugestão

A recomendação de mudança poderá considerar simultaneamente diversos fatores, como:

- momento da liturgia;
- perfil dos canais ativos;
- quantidade de microfones em uso;
- instrumentos atualmente utilizados;
- histórico de programações semelhantes;
- alterações recentes realizadas pelo operador;
- mudanças significativas na ocupação do palco.

Nenhum desses critérios deverá ser utilizado isoladamente.

A recomendação deverá considerar o contexto completo da operação.

---

# Exemplos de Situação

Durante um culto, o sistema poderá identificar cenários como:

### Exemplo 1

O louvor termina.

Os microfones dos músicos deixam de ser utilizados.

O microfone do púlpito torna-se ativo.

Nesse momento, o Audio Copilot poderá sugerir:

> "Foi identificado um padrão compatível com a cena 'Pregação'. Deseja carregá-la?"

---

### Exemplo 2

Durante uma conferência, um quarteto vocal sobe ao palco.

Novos microfones passam a transmitir áudio.

Os canais anteriormente utilizados permanecem ativos.

O sistema poderá identificar que existe uma cena semelhante utilizada em eventos anteriores e sugerir sua aplicação.

---

### Exemplo 3

Após diversos ajustes manuais realizados pelo operador, a configuração atual passa a diferir significativamente da cena originalmente carregada.

O Audio Copilot poderá sugerir:

> "As alterações realizadas diferem da cena original. Deseja atualizar a cena existente ou criar uma nova versão?"

---

# Adaptação ao Contexto

A mesma programação pode ocorrer de formas diferentes em dias distintos.

Por exemplo:

- o momento da pregação pode ocorrer antes ou depois de uma apresentação musical;
- uma música pode ser repetida;
- uma participação especial pode ser incluída;
- determinado instrumento pode não estar presente;
- um músico pode ser substituído.

O sistema deverá adaptar suas sugestões sem depender exclusivamente da sequência previamente cadastrada.

---

# Aprendizado Operacional

O Audio Copilot poderá registrar informações como:

- sugestões apresentadas;
- sugestões aceitas;
- sugestões rejeitadas;
- horário da recomendação;
- cena ativa;
- cena sugerida;
- alterações posteriores realizadas pelo operador.

Essas informações poderão ser utilizadas futuramente para melhorar a qualidade das recomendações.

---

# Interface do Operador

As sugestões deverão ser apresentadas de forma discreta, sem interromper a operação.

Exemplos:

- indicador visual na interface;
- painel de recomendações;
- notificação não intrusiva;
- comparação entre a configuração atual e a cena sugerida.

O operador deverá visualizar claramente:

- motivo da sugestão;
- grau de confiança;
- cena recomendada;
- principais diferenças entre as configurações.

---

# Níveis de Confiança

Cada recomendação poderá possuir um nível de confiança calculado pelo sistema.

Exemplo:

| Confiança | Interpretação |
|-----------|---------------|
| Muito Alta | Configuração praticamente idêntica a uma cena existente |
| Alta | Forte compatibilidade observada |
| Média | Alguns elementos compatíveis |
| Baixa | Poucas evidências disponíveis |

Esse indicador auxiliará o operador na tomada de decisão.

---

# Situações Especiais

O sistema deverá tratar corretamente situações como:

- mudanças inesperadas da liturgia;
- eventos especiais;
- cultos diferentes do padrão habitual;
- cenas parcialmente compatíveis;
- alterações manuais realizadas durante a operação;
- criação de novas cenas durante o evento.

Em todos esses casos, as sugestões deverão continuar sendo adaptativas, evitando assumir uma sequência fixa de programação.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

As informações produzidas por essas Sprints fornecerão o contexto necessário para que as recomendações sejam cada vez mais precisas.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de acompanhar continuamente a operação da Soundcraft Ui24R, compreender o contexto da programação e sugerir mudanças de cena de forma inteligente, flexível e adaptativa.

O sistema deverá reduzir a carga cognitiva do operador, minimizar esquecimentos e aumentar a consistência operacional, preservando sempre o controle final nas mãos do operador e permitindo que a programação siga qualquer ordem definida durante o evento.
