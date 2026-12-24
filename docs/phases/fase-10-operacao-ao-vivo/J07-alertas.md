# Sprint J07 — Alertas Operacionais Inteligentes

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver um sistema inteligente de monitoramento operacional capaz de acompanhar continuamente o estado da Soundcraft Ui24R durante toda a programação, identificando situações que possam comprometer a qualidade do áudio, a estabilidade da operação ou o andamento do evento.

O objetivo desta Sprint não é substituir o operador nem executar ações automáticas, mas atuar como um copiloto operacional, alertando antecipadamente sobre situações de risco, inconsistências de configuração ou comportamentos inesperados da mesa.

Os alertas deverão ser apresentados de forma clara, objetiva e contextual, auxiliando o operador a tomar decisões rápidas durante eventos ao vivo.

---

# Visão Geral

Durante uma programação ao vivo, diversos problemas podem surgir sem que o operador perceba imediatamente.

Entre eles:

- microfones esquecidos abertos;
- clipping em canais ou no master;
- canais mutados indevidamente;
- ausência de sinal em canais esperados;
- retorno de áudio (feedback);
- alterações inesperadas realizadas por outro operador;
- mudança involuntária de cena;
- perda de comunicação com a Ui24R;
- falha na rede Wi-Fi;
- utilização incorreta de ganhos;
- canais configurados de forma incompatível com a cena atual.

O Audio Copilot deverá monitorar continuamente esses eventos e informar apenas aquilo que realmente exigir atenção.

---

# Filosofia dos Alertas

Os alertas deverão ser inteligentes.

O sistema deverá evitar gerar excesso de notificações que possam distrair o operador.

Sempre que possível, os eventos deverão ser classificados conforme sua importância operacional.

O objetivo é fornecer informações úteis, reduzindo a carga cognitiva durante a operação.

---

# Categorias de Alertas

Os alertas poderão ser classificados em diferentes níveis.

| Nível | Significado |
|--------|-------------|
| 🔴 Crítico | Situação que pode comprometer imediatamente a operação |
| 🟠 Alto | Problema relevante que exige atenção rápida |
| 🟡 Médio | Situação que merece acompanhamento |
| 🔵 Informativo | Evento operacional sem impacto imediato |

Essa classificação permitirá ao operador priorizar rapidamente as ações necessárias.

---

# Tipos de Alertas

O sistema poderá identificar automaticamente situações como:

## Áudio

- clipping em canais;
- clipping no Master;
- ganho excessivo;
- ausência de sinal;
- canal saturado;
- nível muito baixo;
- ruído excessivo;
- possibilidade de feedback.

---

## Microfones

- microfone aberto sem utilização;
- microfone mutado quando deveria estar ativo;
- microfone ativo durante mudança de cena;
- múltiplos microfones ativos simultaneamente.

---

## Instrumentos

- instrumento sem sinal;
- instrumento ativo fora da programação;
- alteração inesperada de ganho;
- canal desconectado.

---

## Operação

- cena diferente da esperada;
- alteração externa identificada;
- operador modificando parâmetros importantes;
- retorno configurado incorretamente.

---

## Rede

- perda da conexão Wi-Fi;
- tentativa de reconexão;
- aumento de retransmissões;
- desconexão de cliente;
- instabilidade de comunicação.

---

## Sistema

- utilização elevada da CPU;
- atraso na atualização da interface;
- perda de sincronização entre clientes;
- falhas durante comunicação WebSocket.

---

# Monitoramento Contínuo

Durante toda a programação o sistema deverá acompanhar continuamente:

- níveis dos canais;
- medidores do Master;
- clipping;
- estado dos mutes;
- posição dos faders;
- cenas ativas;
- canais utilizados;
- comunicação com a Ui24R;
- conexões WebSocket;
- alterações realizadas por outros clientes.

Todo esse monitoramento deverá ocorrer em segundo plano, sem interferir na operação da mesa.

---

# Contextualização dos Alertas

Um mesmo evento pode representar situações completamente diferentes dependendo do contexto.

Por exemplo:

Um microfone aberto pode ser normal durante a pregação, mas representar um esquecimento após o encerramento.

Da mesma forma, um canal sem sinal pode ser esperado caso o instrumento ainda não esteja sendo utilizado.

Por isso, antes de emitir qualquer alerta, o sistema deverá considerar:

- momento da liturgia;
- cena ativa;
- instrumentos presentes;
- programação prevista;
- histórico recente de alterações;
- comportamento dos demais canais.

---

# Supressão de Alertas Desnecessários

O Audio Copilot deverá evitar notificações repetitivas.

Por exemplo:

Se um canal permanecer sem sinal durante vários minutos, o sistema deverá emitir apenas um alerta inicial e atualizar sua condição quando houver mudança de estado.

Também deverão existir mecanismos para:

- silenciar temporariamente um alerta;
- ignorar determinada condição durante o evento;
- reconhecer que o operador já tomou conhecimento do problema.

---

# Interface do Operador

Os alertas poderão ser apresentados de diversas formas:

- painel lateral;
- barra superior;
- indicadores coloridos;
- notificações discretas;
- histórico de eventos;
- agrupamento por prioridade.

Cada alerta poderá apresentar:

- horário;
- categoria;
- nível de severidade;
- canal envolvido;
- descrição do problema;
- recomendação sugerida.

---

# Recomendações Inteligentes

Sempre que possível, cada alerta deverá vir acompanhado de uma sugestão prática.

Exemplos:

> CH05 apresenta clipping frequente. Considere reduzir o ganho.

> O microfone do púlpito permanece aberto sem atividade há mais de 3 minutos.

> Foi identificada alteração externa na cena atual.

> O canal do teclado perdeu sinal durante a execução da música.

> Dois navegadores modificaram parâmetros simultaneamente.

O objetivo é transformar o alerta em uma ferramenta de apoio à decisão.

---

# Registro dos Eventos

Todos os alertas poderão ser armazenados para posterior consulta.

Cada registro poderá conter:

- data;
- horário;
- operador ativo;
- cena;
- canal;
- categoria;
- severidade;
- duração;
- ação realizada pelo operador.

Esses dados poderão alimentar o histórico operacional do sistema.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

As informações produzidas por essas Sprints fornecerão o contexto necessário para tornar os alertas cada vez mais precisos e relevantes.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de monitorar continuamente a operação da Soundcraft Ui24R, identificar situações potencialmente problemáticas e apresentar alertas inteligentes, contextualizados e priorizados.

O sistema deverá auxiliar o operador na prevenção de falhas, reduzir o tempo de resposta diante de problemas e aumentar a confiabilidade da operação durante eventos ao vivo, preservando sempre o controle final nas mãos do operador.
