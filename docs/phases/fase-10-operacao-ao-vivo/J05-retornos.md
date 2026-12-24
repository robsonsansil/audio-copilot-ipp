# Sprint J05 — Controle Inteligente dos Retornos

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver um módulo capaz de auxiliar o operador no gerenciamento dos retornos (Aux Sends) durante toda a programação, monitorando continuamente a situação de cada músico e sugerindo ajustes sempre que identificar necessidades operacionais.

O objetivo desta Sprint não é substituir o operador nem realizar alterações automáticas nos retornos, mas atuar como um copiloto inteligente, fornecendo recomendações em tempo real baseadas na liturgia em andamento, nas mudanças de instrumentação, na ocupação do palco e no histórico das regulagens utilizadas em eventos anteriores.

O sistema deverá compreender que cada músico possui necessidades distintas de monitoração e que essas necessidades podem variar durante a programação, conforme a formação musical e o momento do culto.

---

# Visão Geral

Durante uma programação ao vivo, os retornos costumam sofrer diversas alterações solicitadas pelos músicos.

Entre as situações mais comuns estão:

- aumento da própria voz;
- redução de instrumentos específicos;
- inclusão de um instrumento que começou a tocar;
- retirada de um instrumento que deixou de participar;
- necessidade de ouvir melhor o playback;
- alterações durante ensaios e apresentações especiais.

Essas solicitações normalmente exigem que o operador identifique rapidamente qual Aux está sendo utilizado pelo músico e quais canais precisam ser ajustados.

O Audio Copilot deverá auxiliar nesse processo.

---

# Funcionamento Geral

Durante toda a programação, o sistema permanecerá acompanhando:

- cena atualmente ativa;
- músicos presentes no palco;
- canais utilizados;
- Aux Sends ativos;
- alterações realizadas pelo operador;
- mudanças na formação musical.

A partir dessas informações, poderá sugerir ajustes coerentes para cada retorno, sem assumir automaticamente o controle da mesa.

---

# Identificação dos Retornos

Cada saída auxiliar poderá possuir informações previamente cadastradas, como:

- nome do retorno;
- músico responsável;
- posição no palco;
- tipo de monitor utilizado;
- utilização eventual ou permanente.

Exemplo:

| Aux | Utilização |
|------|------------|
| Aux 1 | Pastor |
| Aux 2 | Vocal Principal |
| Aux 3 | Violão |
| Aux 4 | Baixo |
| Aux 5 | Teclado |
| Aux 6 | Playback |
| Aux 7 | Monitor Geral |

Essa identificação permitirá que as recomendações sejam apresentadas utilizando nomes compreensíveis ao operador.

---

# Sugestões Inteligentes

Durante o culto, o sistema poderá identificar situações como:

- novo músico entrando no palco;
- instrumento iniciando sua participação;
- vocalista assumindo uma música;
- playback iniciado;
- alteração de cena;
- mudança da formação musical.

Com base nesse contexto, poderão ser sugeridos ajustes como:

- aumentar discretamente determinado instrumento em um retorno;
- remover canais que deixaram de ser utilizados;
- reduzir excesso de canais em um monitor;
- restaurar configurações anteriormente utilizadas em eventos semelhantes.

As sugestões deverão sempre depender da confirmação do operador.

---

# Perfil Individual dos Músicos

O sistema deverá permitir que cada músico possua um perfil de monitoração.

Esse perfil poderá armazenar informações como:

- canais preferidos;
- níveis normalmente utilizados;
- instrumentos prioritários;
- voz própria;
- playback;
- clique (quando existir);
- canais normalmente dispensados.

Esses perfis poderão ser utilizados como referência durante futuras programações.

---

# Adaptação ao Contexto

As recomendações não deverão depender apenas do nome da cena.

O Audio Copilot deverá considerar o contexto operacional.

Por exemplo:

- um mesmo músico pode participar apenas de algumas músicas;
- determinados instrumentos podem ser utilizados apenas em ocasiões específicas;
- um retorno pode ser compartilhado por mais de um músico;
- eventos especiais podem utilizar configurações diferentes das normalmente empregadas.

Assim, as sugestões deverão ser adaptadas ao estado atual da programação.

---

# Histórico de Ajustes

Durante toda a operação, o sistema poderá registrar:

- alterações realizadas nos Aux Sends;
- horário da alteração;
- canal modificado;
- operador responsável;
- motivo informado (quando houver);
- cena ativa.

Essas informações permitirão identificar padrões recorrentes de operação.

---

# Interface do Operador

A interface poderá apresentar informações como:

- retornos ativos;
- músico associado a cada Aux;
- principais canais presentes em cada monitor;
- alterações recentes;
- sugestões disponíveis;
- diferenças entre a configuração atual e a configuração recomendada.

O objetivo é facilitar a tomada de decisão do operador durante eventos ao vivo.

---

# Situações Especiais

O sistema deverá tratar corretamente situações como:

- músico ausente;
- troca de instrumento;
- substituição de integrante;
- Aux temporariamente desativado;
- alteração manual realizada pelo operador;
- retorno compartilhado entre dois músicos;
- utilização excepcional de canais adicionais.

Nesses casos, o sistema deverá adaptar suas recomendações sem assumir que a configuração anterior continua válida.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real.

As informações produzidas por essas Sprints servirão como contexto para tornar as recomendações de monitoração mais precisas.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de acompanhar continuamente os retornos utilizados durante uma programação, compreender o contexto operacional do palco e auxiliar o operador com sugestões inteligentes de ajustes nos Aux Sends.

O sistema deverá reduzir o tempo gasto com alterações repetitivas, aumentar a consistência entre eventos e facilitar o atendimento às necessidades dos músicos, preservando sempre o controle final nas mãos do operador.
