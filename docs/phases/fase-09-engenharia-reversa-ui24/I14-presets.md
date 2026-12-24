# Sprint I14 — Presets (EQ, Gate e DYN)

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante o gerenciamento de **Presets** dos módulos **EQ**, **Gate** e **Dinâmicos (DYN)**.

O objetivo desta Sprint é identificar como ocorre a criação, leitura (carregamento), atualização da lista e exclusão de presets, bem como analisar a comunicação entre navegador e mesa durante essas operações.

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

O experimento consistiu na manipulação de presets do canal **PÚLPITO**, envolvendo os módulos:

- EQ;
- Gate;
- Dinâmicos (DYN).

Durante a captura foram observadas operações de:

- abertura da interface Web;
- acesso aos presets de EQ;
- criação do preset **TESTANDO**;
- carregamento (Read) do preset;
- exclusão do preset;
- repetição do mesmo procedimento para Gate;
- repetição do mesmo procedimento para DYN.

Todo o processo foi registrado simultaneamente pelo vídeo, Wireshark e HAR, permitindo correlacionar cada ação do operador com a comunicação observada na rede.

---

# Bases Temporais da Captura

As três fontes analisadas apresentam elevada coerência temporal.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 204,4 s |
| PCAPNG | 226,812 s |
| HAR | 266,374 s |

O vídeo e o PCAP apresentam sincronização consistente durante toda a captura.

O PCAPNG permaneceu registrando aproximadamente **22,4 segundos** após o encerramento da gravação em vídeo.

O HAR registra uma duração superior da sessão WebSocket. Entretanto, essa diferença representa apenas o tempo registrado pelo navegador para a conexão e não constitui evidência de tráfego adicional efetivamente capturado após o término do PCAP.

A elevada correspondência temporal entre vídeo, HAR e PCAP permite associar com alto grau de confiança os eventos observados na interface às mensagens efetivamente transmitidas durante o gerenciamento de presets.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um fluxo persistente entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Também foi observado que o servidor da interface identifica-se como `rkdmixer` durante a comunicação HTTP inicial.

O estabelecimento da sessão WebSocket ocorreu sobre o serviço HTTP local (porta 80), utilizando o mecanismo padrão de upgrade de protocolo (`HTTP 101 Switching Protocols`), sem utilização de HTTPS durante toda a captura.

Toda a comunicação ocorreu com o equipamento local utilizando a rede da própria Soundcraft Ui24.

- `READPRESET` retorna o conjunto completo de parâmetros armazenados para cada categoria de preset (EQ, Gate e DYN), indicando que a mesa transmite todas as informações necessárias para reconstrução da configuração selecionada.

A sequência observada durante a captura foi:

1. Associação do computador à rede da Ui24;
2. Obtenção de endereço IP;
3. Carregamento da interface Web (`/mixer.html`);
4. Download dos recursos da aplicação;
5. Estabelecimento da sessão WebSocket (`HTTP 101 Switching Protocols`);
6. Manipulação dos presets de EQ, Gate e DYN.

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

## ✔ Observado durante os testes

Durante toda a manipulação dos presets foram observados:

- comunicação TCP contínua;
- sessão WebSocket persistente;
- comunicação bidirecional;
- atualização incremental das listas de presets;
- leitura dos parâmetros armazenados;
- sincronização contínua entre navegador e mesa.

Também foi observado que todas as operações ocorreram utilizando a mesma conexão TCP, sem abertura de conexões adicionais.

---

# Comportamento da Interface

## ✔ Observado durante os testes

Durante toda a captura a interface permaneceu responsiva.

Não foram observados:

- congelamentos;
- recarregamentos da página;
- mensagens de erro;
- perda de sincronização.

Após cada operação de gravação, leitura ou exclusão, a interface foi atualizada imediatamente.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

A análise conjunta do HAR, PCAPNG e vídeo permitiu identificar que todas as operações relacionadas aos presets são realizadas através da sessão WebSocket estabelecida após o carregamento inicial da interface.

Durante a captura foram observadas principalmente as mensagens:

```text
PRESETLIST

READPRESET
```

Os seguintes tipos de preset foram identificados:

```text
eqch

gate

dynch
```

Foi observado que:

- `PRESETLIST` representa a atualização da biblioteca de presets disponível para cada categoria;
- `READPRESET` retorna o conjunto completo de parâmetros armazenados do preset selecionado;
- foram identificadas bibliotecas independentes para `eqch`, `gate` e `dynch`;
- todas as mensagens trafegam pela mesma sessão WebSocket;
- não foram identificadas requisições HTTP específicas para criação, leitura ou exclusão dos presets.

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que os presets seguem o mesmo modelo geral de sincronização utilizado pelos demais módulos da Ui24.

Nesse modelo:

- a interface Web atua como cliente da aplicação;
- a Ui24 mantém o estado centralizado das bibliotecas de presets;
- `PRESETLIST` representa o estado sincronizado de cada biblioteca (`eqch`, `gate` e `dynch`);
- `READPRESET` retorna o conjunto completo de parâmetros armazenados para o preset solicitado;
- as operações de criação e exclusão modificam o estado interno da mesa, refletindo imediatamente nas listas sincronizadas;
- todas as alterações são propagadas através da sessão WebSocket persistente.
- a estrutura observada permite que clientes externos reconstruam integralmente um preset a partir das mensagens `READPRESET`, sem necessidade de consultas adicionais ao equipamento.

Essa arquitetura elimina a necessidade de consultas HTTP periódicas e mantém navegador e mesa continuamente sincronizados.

---

# Fluxo de Comunicação

```text
Operador
        │
        ▼
Interface Web
        │
        ▼
Sessão WebSocket
        │
        ▼
Store / Read / Delete
        │
        ▼
Soundcraft Ui24
        │
        ▼
Atualização da Biblioteca
(PRESETLIST)
        │
        ▼
Atualização Automática da Interface
```

## ✔ Observado durante os testes

Foi observado que todas as operações envolvendo presets seguem um fluxo contínuo de comunicação.

Cada operação realizada pelo operador provoca atualização imediata do estado interno da mesa, seguida da sincronização automática da interface através das mensagens `PRESETLIST` e `READPRESET`.

---

---

# Interpretação Funcional

## ✔ Observado durante os testes

### EQ

Foi observado que o preset **TESTANDO** foi criado na biblioteca de presets de equalização (`eqch`).

Após a gravação, a mensagem `PRESETLIST` passou a incluir o novo preset. Em seguida, a seleção do preset provocou o envio de uma mensagem `READPRESET`, contendo os parâmetros completos de equalização armazenados. Posteriormente, uma nova atualização da biblioteca deixou de apresentar o preset **TESTANDO**, confirmando sua exclusão.

A sequência observada foi compatível com o fluxo:

**Store → Read → Delete**

---

### Gate

No módulo Gate (`gate`) foi observado comportamento equivalente.

Inicialmente a biblioteca não continha o preset **TESTANDO**. Após sua criação, a mensagem `PRESETLIST` passou a incluí-lo. A leitura do preset foi realizada através de `READPRESET`, contendo parâmetros de Gate armazenados pela mesa. Após a exclusão, uma nova atualização da biblioteca deixou de apresentar o preset.

A sequência observada também foi:

**Store → Read → Delete**

---

### Dinâmicos (DYN)

No módulo de Dinâmicos (`dynch`) repetiu-se exatamente o mesmo comportamento.

A criação do preset foi refletida imediatamente na biblioteca sincronizada, seguida da leitura dos parâmetros completos através de `READPRESET`. Após a exclusão, o preset deixou de constar na biblioteca sincronizada.

Também neste módulo foi observado o fluxo:

**Store → Read → Delete**

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que cada categoria de preset possui sua própria biblioteca sincronizada, mantendo independência entre os módulos EQ, Gate e Dinâmicos.

Embora utilizem estruturas distintas de parâmetros, todos seguem o mesmo modelo operacional baseado em atualização incremental das bibliotecas e leitura integral dos parâmetros armazenados através da sessão WebSocket.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Durante os testes apenas um navegador permaneceu conectado.

Não foi possível avaliar:

- sincronização entre múltiplos navegadores;
- broadcast das alterações;
- propagação automática dos presets;
- controle de concorrência entre clientes.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a captura:

- a sessão WebSocket permaneceu ativa;
- navegador e mesa permaneceram sincronizados;
- não houve perda da conexão principal;
- não foi necessário recarregar a interface.

## ◐ Inferido a partir das evidências coletadas

O comportamento observado é compatível com um modelo de sincronização contínua baseado em uma única sessão WebSocket responsável pelo gerenciamento das bibliotecas de presets.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

As evidências demonstram que o gerenciamento de presets utiliza a mesma infraestrutura WebSocket utilizada pelos demais módulos da Ui24.

A futura API deverá ser capaz de:

- manter conexão WebSocket persistente;
- interpretar mensagens `PRESETLIST`;
- interpretar mensagens `READPRESET`;
- identificar os tipos `eqch`, `gate` e `dynch`;
- sincronizar automaticamente as bibliotecas de presets;
- manter o estado local consistente com o estado da mesa.

## ◐ Inferido a partir das evidências coletadas

A organização observada permite representar cada preset como um objeto independente da API contendo:

- tipo;
- nome;
- parâmetros;
- estado de sincronização.

Esse modelo facilita futuras implementações de:

- biblioteca local de presets;
- comparação entre presets;
- exportação de configurações;
- sincronização entre múltiplos clientes.

---

# Modelo Arquitetural Observado

## ✔ Observado durante os testes

As evidências demonstram que os presets utilizam uma arquitetura baseada em sincronização contínua de estado.

O comportamento observado segue o modelo:

- Interface Web atua como cliente;
- Ui24 mantém o estado centralizado;
- listas de presets são sincronizadas continuamente;
- parâmetros completos são enviados quando solicitados pelo operador;
- todas as operações utilizam uma única sessão WebSocket persistente.

---

# Sequência Cronológica da Captura

## ✔ Observado durante os testes

A sequência observada foi:

1. abertura da interface Web;
2. estabelecimento da sessão WebSocket;
3. carregamento da biblioteca de presets EQ;
4. criação do preset **TESTANDO**;
5. leitura dos parâmetros do preset;
6. exclusão do preset;
7. carregamento da biblioteca de presets Gate;
8. repetição do procedimento para Gate;
9. carregamento da biblioteca de presets DYN;
10. repetição do procedimento para DYN;
11. encerramento da gravação.

---

# Estado da Sessão

## ✔ Observado durante os testes

Durante toda a captura foi observado que a sessão WebSocket permaneceu ativa.

Não ocorreram:

- renegociação da conexão;
- novo handshake HTTP;
- troca de sessão;
- reconexão automática.

Todas as operações foram transmitidas pela sessão originalmente estabelecida.

---

# Consistência das Evidências

## ✔ Observado durante os testes

As conclusões desta Sprint foram obtidas pela correlação simultânea entre:

- vídeo;
- HAR;
- PCAPNG.

A concordância entre essas três fontes permitiu confirmar:

- criação dos presets;
- leitura dos parâmetros armazenados;
- atualização das listas;
- exclusão dos presets;
- sincronização contínua da interface.

---

---

# HAR versus PCAPNG

## ✔ Observado durante os testes

O arquivo HAR registrou essencialmente o estabelecimento da sessão WebSocket por meio do handshake `HTTP 101 Switching Protocols`.

Entretanto, as operações funcionais relacionadas à criação, leitura e exclusão de presets não aparecem como requisições HTTP independentes no HAR.

Esses eventos foram identificados exclusivamente no conteúdo da sessão WebSocket capturada no PCAPNG, por meio das mensagens `PRESETLIST` e `READPRESET`.

Essa diferença demonstra que o HAR documenta apenas o estabelecimento da conexão e seus metadados, enquanto o PCAPNG contém efetivamente o tráfego de aplicação responsável pelo gerenciamento dos presets.

---

---

# Segurança

## ✔ Observado durante os testes

Durante toda a captura a interface foi utilizada através de HTTP local, sem utilização de criptografia de transporte (HTTPS).

As mensagens WebSocket trafegaram em texto claro, permitindo observar listas de presets e parâmetros armazenados pela mesa.

Por esse motivo, os arquivos de captura devem ser tratados como informações sensíveis.

Recomenda-se:

- não compartilhar os arquivos PCAPNG sem revisão prévia;
- proteger eventuais configurações administrativas presentes na captura;
- utilizar redes de gerenciamento isoladas quando possível;
- restringir o acesso à interface administrativa da mesa.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

O gerenciamento de presets compartilha integralmente a infraestrutura de comunicação utilizada pelos demais módulos da Ui24.

Foram identificadas:

- conexão TCP persistente;
- sessão WebSocket única;
- handshake HTTP 101;
- comunicação bidirecional;
- atualização incremental das bibliotecas de presets;
- leitura dos parâmetros armazenados;
- sincronização contínua entre navegador e equipamento.

Também foi observado que não existem requisições HTTP específicas para operações de Store, Read ou Delete.

Todas essas operações ocorreram exclusivamente através da sessão WebSocket persistente.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração do vídeo | 204,4 s |
| Duração do PCAP | 226,812 s |
| Duração do HAR | 266,374 s |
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
- autenticação;
- firmware diferente;
- exportação/importação de presets;
- falhas de rede;
- perda de energia.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- o gerenciamento de presets utiliza comunicação WebSocket;
- toda a comunicação ocorre sobre uma única conexão TCP persistente;
- `PRESETLIST` sincroniza continuamente as bibliotecas de presets;
- `READPRESET` retorna os parâmetros completos armazenados;
- a interface permanece sincronizada durante toda a sessão;
- não ocorre recarregamento da interface durante as operações.

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- os presets utilizam o mesmo mecanismo arquitetural empregado pelos demais módulos da Ui24;
- o protocolo foi projetado para comunicação contínua em tempo real;
- cada categoria de preset (`eqch`, `gate` e `dynch`) constitui uma biblioteca sincronizada independente;
- as operações de gravação, leitura e exclusão representam alterações do estado global mantido pela Ui24, propagadas imediatamente através da sessão WebSocket.

---

---

# Grau de Confiança

## Muito alto

- existência da sessão WebSocket;
- utilização das mensagens `PRESETLIST` e `READPRESET`;
- identificação das bibliotecas `eqch`, `gate` e `dynch`;
- criação, leitura e exclusão do preset **TESTANDO** nos três módulos;
- sincronização temporal entre vídeo e tráfego WebSocket.

## Alto

- interpretação funcional das operações de Store, Read e Delete;
- correlação entre as ações do operador e as mensagens capturadas.

## Moderado

- reconstrução exata da sequência interna utilizada pelo firmware durante o armazenamento dos presets.

## Não confirmado

- formato interno utilizado pela Ui24 para gravação permanente dos presets;
- existência de confirmações explícitas (ACK) para operações de gravação;
- sincronização entre múltiplos clientes conectados simultaneamente.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- estrutura completa das mensagens `PRESETLIST`;
- formato interno das mensagens `READPRESET`;
- comandos utilizados para gravação de presets;
- representação dos parâmetros armazenados;
- identificadores internos dos presets;
- sincronização entre múltiplos clientes;
- controle de concorrência;
- exportação/importação de bibliotecas de presets;
- impacto das alterações sobre clientes conectados em tempo real.
