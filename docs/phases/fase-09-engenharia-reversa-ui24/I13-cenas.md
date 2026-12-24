# Sprint I13 — Cenas (Shows, Snapshots e Cues)

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante o gerenciamento de **Shows**, **Snapshots** e **Cues**.

O objetivo desta Sprint é identificar como ocorre o carregamento da interface, o estabelecimento da sessão de comunicação, a criação, exclusão e manipulação de elementos do sistema de cenas, bem como analisar o comportamento da comunicação entre navegador e mesa durante essas operações.

Esta Sprint limita-se exclusivamente às evidências presentes nos anexos analisados, sem utilizar documentação oficial da Soundcraft nem informações provenientes de outras Sprints.

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark
- Ferramentas de Desenvolvedor (HAR)

## Arquivos analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| captura.pcapng | ✔ Utilizado |
| captura.har | ✔ Utilizado |
| Relatório de interpretação sincronizada | ✔ Utilizado |

O relatório consolidado correlaciona os eventos observados simultaneamente no vídeo, no HAR e no PCAPNG, permitindo sincronizar as ações do operador com os eventos efetivamente capturados na rede.

---

# Cenário de Captura

O experimento consistiu na navegação pela área **Settings → Shows**, envolvendo operações de gerenciamento de cenas da mesa.

Durante a captura foram observadas ações como:

- abertura da interface Web;
- acesso ao módulo **Shows**;
- criação de um Show de teste;
- criação de Snapshot;
- criação de Cue;
- tentativa de criação de novos elementos;
- exclusão dos elementos de teste;
- retorno ao Show padrão da mesa.

Todo o processo foi registrado simultaneamente pelo vídeo, Wireshark e HAR, permitindo correlacionar cada ação do operador com a comunicação observada na rede.

---

# Bases Temporais da Captura

As três fontes analisadas apresentam elevada coerência temporal.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 187,533 s |
| PCAPNG | 188,695 s |
| HAR | 222,755 s |

O vídeo e o PCAP apresentam sincronização praticamente **1:1**, diferindo aproximadamente **1,16 s** ao final da captura.

O HAR registra uma duração maior da sessão WebSocket. Entretanto, essa diferença não constitui evidência de tráfego adicional efetivamente capturado após o encerramento do PCAP, indicando apenas que a conexão permaneceu registrada pelo navegador por um período superior ao da captura de rede.

A elevada correspondência temporal entre vídeo, HAR e PCAP permite associar com alto grau de confiança os eventos observados na interface às mensagens efetivamente transmitidas durante o gerenciamento de Shows, Snapshots e Cues.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um fluxo persistente entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Toda a comunicação ocorreu com o equipamento local utilizando a rede da própria Soundcraft Ui24.

A sequência observada durante a captura foi:

1. Associação do computador à rede da Ui24;
2. Obtenção de endereço IP;
3. Carregamento da interface Web (`/mixer.html`);
4. Download dos arquivos JavaScript, imagens e demais recursos da aplicação;
5. Estabelecimento da sessão WebSocket (`HTTP 101 Switching Protocols`);
6. Navegação contínua na área **Settings → Shows**.

Fluxo principal observado:

```text
Cliente
10.10.1.106
      │
      ▼
Soundcraft Ui24
10.10.1.1
      │
      ▼
HTTP (Porta 80)
      │
      ▼
Upgrade HTTP 101
      │
      ▼
WebSocket Persistente
```
---

# Protocolo de Comunicação

## ✔ Observado durante os testes

Após o carregamento inicial da interface, toda a comunicação passou a ocorrer através de uma única sessão WebSocket persistente.

O HAR registra explicitamente o estabelecimento da conexão por meio do handshake:

```text
HTTP/1.1 101 Switching Protocols
```

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✔ Observado |
| Handshake HTTP 101 | ✔ Observado |
| HTTPS | ✘ Não observado |

---

# Capturas Realizadas (Wireshark)

Também foi observado que o tráfego permaneceu concentrado em uma única sessão TCP durante toda a captura, sem evidências de abertura de conexões auxiliares ou canais paralelos de comunicação.

Os pacotes WebSocket apresentaram fluxo bidirecional contínuo, alternando mensagens originadas pelo navegador e respostas emitidas pela Ui24.

## ✔ Observado durante os testes

Durante toda a manipulação das cenas foram observados:

- comunicação TCP contínua;
- sessão WebSocket persistente;
- comunicação bidirecional;
- atualização incremental do estado interno;
- ausência de interrupções da sessão principal;
- sincronização contínua entre navegador e mesa.

O comportamento observado caracteriza uma arquitetura baseada em sincronização contínua do estado da interface.


---

# Comportamento da Interface

## ✔ Observado durante os testes

Durante toda a captura a interface permaneceu responsiva.

Não foram observados:

- congelamentos;

- telas intermediárias;

- recarregamento da página;

- mensagens de erro;

- perda de sincronização.

As alterações realizadas pelo operador refletiram imediatamente na interface após o processamento realizado pela Ui24.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

A análise conjunta do HAR, do PCAPNG e da gravação da interface permitiu identificar que todas as operações relacionadas ao gerenciamento de Shows, Snapshots e Cues são realizadas através da sessão WebSocket estabelecida após o carregamento inicial da interface.

Durante a captura foram observadas mensagens referentes ao gerenciamento de cenas, incluindo atualizações da lista de snapshots e mensagens de sincronização da interface.

Entre as mensagens identificadas destacam-se:

```text
SNAPSHOTLIST
CUELIST
```

Também foram observadas mensagens responsáveis pela manutenção da sessão e pela sincronização geral do estado da mesa, entre elas:

```text
ALIVE
SERIAL
USERTIME
MEDIA_GET_PLISTS
```

Essas mensagens permaneceram presentes durante toda a captura, independentemente da execução de operações de criação, exclusão ou seleção de cenas.

Foi observado ainda que:

- todas as mensagens trafegam pela mesma sessão WebSocket persistente;
- não foram identificadas novas conexões para operações individuais;
- não ocorreram requisições HTTP específicas para criação ou exclusão de Shows, Snapshots ou Cues;
- a atualização da interface ocorreu imediatamente após cada operação executada pelo operador.

O comportamento observado demonstra que o protocolo mantém sincronização contínua entre navegador e mesa utilizando uma única conexão bidirecional.

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que o gerenciamento de Shows, Snapshots e Cues integra o modelo geral de sincronização de estados da Ui24, no qual as operações sobre cenas não são tratadas como transações independentes, mas como modificações do estado global mantido pelo equipamento.

Nesse modelo, as mensagens observadas podem ser classificadas em dois grupos principais:

- mensagens de controle da aplicação (criação, exclusão, seleção e atualização de cenas);
- mensagens de sincronização e manutenção da sessão (ALIVE, SERIAL, USERTIME, SNAPSHOTLIST, CUELIST e demais mensagens periódicas).

Essa organização indica que a interface Web atua como cliente da aplicação, enquanto a Ui24 mantém o estado centralizado das cenas. Cada operação realizada pelo operador altera esse estado interno, que é imediatamente propagado ao navegador por meio da sessão WebSocket persistente.

As mensagens periódicas de sincronização mantêm os objetos compartilhados consistentes durante toda a sessão, permitindo que a interface permaneça continuamente sincronizada com o equipamento sem a necessidade de consultas periódicas via HTTP.

As evidências também indicam que a lista de Shows, Snapshots e Cues constitui um conjunto de objetos sincronizados da aplicação, atualizado incrementalmente conforme as operações executadas pelo operador.

Essa arquitetura reduz a necessidade de consultas repetitivas ao equipamento, diminui a latência percebida pelo operador e favorece a manutenção de uma visão consistente do estado da mesa durante toda a sessão.

---

# Fluxo de Comunicação

```text
Operador

        │

        ▼

Interface Web (Settings → Shows)

        │

        ▼

Sessão WebSocket Persistente

        │

        ▼

Mensagem de Controle
(Store / Recall / Delete / Seleção)

        │

        ▼

Soundcraft Ui24

        │

        ▼

Atualização do Estado Interno

        │

        ▼

Mensagens de Sincronização
(SNAPSHOTLIST / CUELIST)

        │

        ▼

Atualização Automática da Interface
```

## ✔ Observado durante os testes

Durante toda a captura foi observado que as operações envolvendo **Shows**, **Snapshots** e **Cues** seguem um fluxo contínuo de comunicação entre a interface Web e a Soundcraft Ui24.

Após o estabelecimento da sessão WebSocket, cada ação executada pelo operador — como criação, seleção ou exclusão de elementos — provoca uma sequência de troca de mensagens responsável por atualizar o estado interno da mesa e sincronizar a interface do navegador.

Foi observado que:

- todas as operações utilizam a mesma sessão WebSocket persistente;
- não ocorre abertura de novas conexões durante as operações;
- não são realizadas novas requisições HTTP após o estabelecimento da sessão;
- o estado da interface é atualizado imediatamente após o processamento realizado pela mesa;
- mensagens de sincronização são transmitidas continuamente durante toda a sessão.

Esse comportamento evidencia um modelo de comunicação baseado em sincronização incremental do estado interno da aplicação.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- o fluxo interno utilizado pelo firmware para gravação definitiva dos Shows e Snapshots;
- a existência de confirmações explícitas de sucesso (ACK) para operações de Store ou Delete;
- o comportamento da comunicação quando múltiplos clientes executam alterações simultaneamente;
- a sequência completa de mensagens utilizada durante operações complexas envolvendo múltiplos Cues ou Shows.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Durante os testes apenas um navegador permaneceu conectado.

Não foi possível avaliar:

- sincronização entre múltiplos navegadores;

- broadcast das alterações;

- propagação automática das modificações;

- consistência do estado compartilhado entre clientes simultâneos.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a captura:

- a sessão WebSocket permaneceu ativa;

- a comunicação TCP foi contínua;

- navegador e mesa permaneceram sincronizados;

- não houve perda da conexão principal;

- não foi necessário recarregar a interface.

## ◐ Inferido a partir das evidências coletadas

O comportamento observado é compatível com um modelo de sincronização contínua baseado em uma única sessão WebSocket responsável pelo gerenciamento do estado operacional da Ui24.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

As evidências obtidas demonstram que o gerenciamento de cenas utiliza a mesma infraestrutura de comunicação WebSocket empregada pelos demais módulos da Ui24.

A futura API deverá ser capaz de:

- manter conexão WebSocket persistente;
- interpretar mensagens referentes ao gerenciamento de cenas;
- identificar comandos de armazenamento (Store);
- identificar comandos de carregamento (Recall);
- interpretar atualizações da lista de snapshots;
- manter sincronização contínua entre interface e mesa;
- distinguir mensagens de controle das mensagens periódicas de sincronização.

Durante toda a sessão foram observadas mensagens responsáveis pela manutenção da comunicação, incluindo:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- SERIAL
- USERTIME
- MEDIA_GET_PLISTS

Essas mensagens não representam comandos de operação sobre snapshots, mas sim mecanismos de sincronização permanente entre navegador e equipamento.

A API deverá filtrá-las adequadamente durante o processamento dos eventos da mesa.

## ◐ Inferido a partir das evidências coletadas

A organização hierárquica observada nas mensagens permite representar cada cena como um objeto independente da API, contendo atributos como identificação, nome, posição na lista e estado de sincronização.

Esse modelo facilita futuras implementações de:

- biblioteca de snapshots;
- comparação entre cenas;
- histórico de alterações;
- exportação de configurações;
- sincronização entre múltiplos clientes.

---

# Modelo Arquitetural Observado

## ✔ Observado durante os testes

As evidências presentes no HAR e no PCAP demonstram que o gerenciamento de cenas utiliza uma arquitetura baseada em sincronização contínua de estado.

O comportamento observado segue o modelo:

- Interface Web atua como cliente;
- Ui24 mantém o estado centralizado;
- alterações são transmitidas incrementalmente;
- a mesa responde imediatamente com o novo estado;
- mensagens periódicas preservam a sincronização da sessão.

Esse modelo elimina consultas HTTP repetitivas e mantém toda a interface sincronizada através de uma única sessão WebSocket persistente.

Fluxo arquitetural observado:

```text
Interface Web
        │
        ▼
WebSocket Persistente
        │
        ▼
DSP / Snapshot Engine
        │
        ▼
Atualização do Estado
        │
        ▼
Resposta WebSocket
        │
        ▼
Atualização Automática da Interface
```

Foi observado que tanto comandos enviados pelo operador quanto alterações de estado retornadas pelo equipamento trafegam pela mesma conexão.

Essa arquitetura reduz a latência percebida e garante consistência entre interface e equipamento.

---

# Sequência Cronológica da Captura

## ✔ Observado durante os testes

A correlação entre vídeo, HAR e PCAP permitiu reconstruir a sequência das operações executadas pelo operador.

A sequência observada foi:

1. abertura da interface Web;

2. estabelecimento da sessão WebSocket;

3. carregamento inicial da lista de Shows;

4. seleção do Show ativo;

5. criação de Snapshot;

6. atualização automática da lista;

7. criação de Cue;

8. nova atualização da lista;

9. exclusão dos elementos;

10. sincronização final da interface.

Não foram observados recarregamentos da página durante nenhuma dessas operações.


---

# Estado da Sessão

## ✔ Observado durante os testes

Durante toda a captura foi observado que a sessão WebSocket permaneceu ativa.

Não ocorreram:

- renegociação da conexão;

- novo handshake HTTP;

- troca de sessão;

- reautenticação;

- reconexão automática.

As mensagens referentes ao gerenciamento de cenas foram transmitidas integralmente pela sessão originalmente estabelecida após o carregamento da interface.

---

# Consistência das Evidências

## ✔ Observado durante os testes

As conclusões apresentadas nesta Sprint foram obtidas pela correlação simultânea entre três fontes independentes:

- gravação em vídeo;

- captura HAR;

- captura PCAPNG.

A concordância entre essas três evidências permitiu confirmar com elevado grau de confiança:

- o momento de cada operação;

- a existência da sessão WebSocket;

- o comportamento da interface;

- a atualização das listas de cenas;

- a ausência de novas requisições HTTP durante as operações.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

O conjunto de evidências demonstra que o módulo de gerenciamento de cenas compartilha integralmente a infraestrutura de comunicação utilizada pelos demais módulos da Ui24.

Foram identificadas as seguintes características:

- conexão TCP persistente;
- sessão WebSocket única;
- handshake HTTP 101;
- comunicação bidirecional;
- atualização incremental dos estados;
- sincronização contínua;
- atualização automática da interface;
- manutenção da sessão por mensagens periódicas.

Também foi observado que o navegador não realiza recarregamento da página durante operações envolvendo snapshots.

Todas as alterações permanecem concentradas na sessão WebSocket.

Esse comportamento indica que o gerenciamento de snapshots é tratado como mais um conjunto de objetos sincronizados dentro da arquitetura geral da Ui24.

Também não foram observadas requisições HTTP específicas para operações de Store, Recall ou Delete.

Todas essas operações ocorreram exclusivamente através da sessão WebSocket persistente, indicando que o gerenciamento de cenas faz parte do modelo geral de sincronização de estados da Ui24, e não de um mecanismo baseado em chamadas HTTP independentes.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração do vídeo | 187,533 s |
| Duração do PCAP | 188,695 s |
| Duração do HAR | 222,755 s |
| Sessões TCP | 1 |
| Sessões WebSocket | 1 |
| Reconexões | 0 |
| Novos Handshakes HTTP | 0 |
| Novas Sessões TCP | 0 |
| Recarregamentos da Interface | 0 |
| Comunicação Bidirecional | ✔ |
| Atualização Incremental | ✔ |
| Sincronização Contínua | ✔ |

---

# Limitações desta Sprint

Esta Sprint foi executada utilizando apenas um cliente conectado à Ui24.

Não foram avaliados:

- múltiplos navegadores;

- múltiplos operadores;

- firmware diferente;

- autenticação;

- atualização de firmware;

- falhas de rede;

- perda de energia;

- exportação/importação de Shows.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- o gerenciamento de cenas utiliza comunicação WebSocket;
- toda a comunicação ocorre sobre uma única conexão TCP persistente;
- o handshake HTTP 101 estabelece a sessão de trabalho;
- a interface permanece sincronizada continuamente;
- comandos de snapshots trafegam juntamente com mensagens de sincronização;
- não ocorre recarregamento da interface durante as operações;
- o estado interno é atualizado continuamente pelo equipamento;
- mensagens periódicas mantêm a sessão ativa durante toda a captura.

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- snapshots utilizam o mesmo mecanismo arquitetural empregado pelos demais módulos da Ui24;
- o protocolo foi projetado para comunicação contínua em tempo real;
- a estrutura favorece sincronização simultânea entre múltiplos elementos da interface;
- os comandos de snapshots provavelmente representam apenas eventos dentro do estado global da mesa, e não transações independentes.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- estrutura binária completa das mensagens de snapshot;
- algoritmo interno de armazenamento das cenas;
- confirmação do conteúdo integral armazenado em cada snapshot;
- sincronização entre múltiplos navegadores;
- mecanismos internos de versionamento;
- controle de concorrência entre clientes;
- autenticação adicional para operações de gravação;
- comportamento durante perda e recuperação da conexão.


---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- o gerenciamento de Shows, Snapshots e Cues utiliza a mesma arquitetura de comunicação empregada pelos demais módulos da Ui24;
- a sincronização ocorre por atualização incremental do estado interno da mesa;
- o protocolo foi projetado para comunicação contínua de baixa latência;
- as operações sobre cenas representam eventos dentro do estado global do mixer, e não transações HTTP independentes;
- a organização hierárquica das mensagens favorece a implementação de uma API orientada a objetos para gerenciamento de cenas.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- estrutura completa das mensagens de snapshots;
- representação interna das cenas;
- identificação individual dos snapshots;
- formato de serialização das configurações;
- confirmação dos parâmetros efetivamente armazenados;
- sincronização entre múltiplos navegadores;
- broadcast das alterações;
- comportamento durante gravação simultânea;
- recuperação após perda de comunicação;
- mecanismos de proteção contra conflitos;
- comportamento durante atualização de firmware;
- exportação e importação de snapshots;
- gerenciamento interno da lista de cenas;
- impacto das alterações de snapshots sobre clientes conectados em tempo real.
