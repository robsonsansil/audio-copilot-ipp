# API-UI24-ESPECIFICACAO

**Especificação consolidada do protocolo observado na Soundcraft Ui24/Ui24R**  
**Base:** consolidação da engenharia reversa  
**Versão:** 1.0  
**Estado:** referência técnica para implementação, sujeita a validação adicional em diferentes versões de firmware  
**Data da consolidação:** 2026-11-21

> **Nota de nomenclatura.** Os artefactos usam tanto “Ui24” como “Ui24R”. Nesta especificação é usado **Ui24** como nome curto do equipamento observado. A confirmação de compatibilidade com todas as revisões de hardware e firmware permanece pendente.

# Escopo e convenções

Esta especificação descreve exclusivamente o protocolo observado durante a engenharia reversa da interface Web da Soundcraft Ui24/Ui24R. As conclusões baseiam-se na correlação entre capturas PCAPNG, registos HAR, vídeos sincronizados e observação direta da interface. Não foram utilizados SDKs oficiais, documentação do fabricante ou acesso ao firmware interno do equipamento.

## Convenções de evidência

- **Confirmado:** observado diretamente no PCAPNG, HAR, vídeo ou documentação técnica correspondente.
- **Inferido:** interpretação técnica consistente com várias capturas, mas não demonstrada de forma isolada ou completa.
- **Não confirmado:** previsto, mencionado como pendência ou não recuperado nas evidências disponíveis.

Quando uma mensagem ou um parâmetro não foi capturado de forma legível, a especificação não inventa o seu formato. Nesses casos, registra-se o comportamento funcional e a lacuna.

Para manter compatibilidade com os relatórios de engenharia, os mesmos níveis também podem ser apresentados como:

- **✔ Observado:** comprovado diretamente pelas capturas ou pela correlação temporal com a operação;
- **◐ Inferido:** conclusão obtida pela correlação de várias evidências;
- **⚠ Não validado:** hipótese ou comportamento ainda sem comprovação experimental suficiente.

### Regra editorial da especificação

O corpo técnico deste documento usa linguagem normativa: “o protocolo utiliza”, “a mesa envia” e “o cliente deve” descrevem o comportamento e a implementação de referência. As qualificações históricas de evidência não fazem parte do fluxo operacional. Incertezas, exceções e áreas ainda incompletas estão concentradas na secção de limitações, no estado de cobertura e no Apêndice A.

---

# Índice

1. [Introdução](#1-introdução)
   1.5 [Estado atual da especificação](#15-estado-atual-da-especificação)
2. [Arquitetura Geral](#2-arquitetura-geral)
3. [Inicialização](#3-inicialização)
4. [Sessão WebSocket](#4-sessão-websocket)
5. [Modelo de Comunicação](#5-modelo-de-comunicação)
6. [Estrutura das Mensagens](#6-estrutura-das-mensagens)
7. [Catálogo das Mensagens](#7-catálogo-das-mensagens)
8. [Estrutura dos Parâmetros](#8-estrutura-dos-parâmetros)
9. [Fluxos Funcionais](#9-fluxos-funcionais)
10. [Sincronização entre Clientes](#10-sincronização-entre-clientes)
11. [Medidores em Tempo Real](#11-medidores-em-tempo-real)
12. [Reconexão](#12-reconexão)
13. [Alterações Externas](#13-alterações-externas)
14. [Modelo de Estado da Ui24](#14-modelo-de-estado-da-ui24)
15. [Modelo recomendado para implementação da API](#15-modelo-recomendado-para-implementação-da-api)
16. [Boas práticas](#16-boas-práticas)
17. [Limitações conhecidas](#17-limitações-conhecidas)
18. [Glossário](#18-glossário)
19. [Recomendações de Implementação](#19-recomendações-de-implementação)
20. [Apêndice A — Rastreabilidade](#apêndice-a--rastreabilidade)

---

# 1. Introdução

## 1.1 Objetivo

Este documento consolida as evidências produzidas durante a engenharia reversa da comunicação entre a interface Web e a Soundcraft Ui24. O objetivo é fornecer uma referência única para desenvolver uma biblioteca de integração capaz de:

1. carregar e manter uma sessão com a mesa;
2. interpretar o estado inicial e as atualizações incrementais;
3. enviar alterações de parâmetros através do canal utilizado pela interface oficial;
4. sincronizar o estado entre múltiplos clientes;
5. receber medidores e telemetria em tempo real;
6. reconstruir o estado após reconexão;
7. servir de base para automação, monitorização e inteligência assistiva.

Esta é uma especificação do **protocolo observado**, não uma afirmação de suporte oficial ou de estabilidade contratual por parte da Soundcraft.

## 1.5 Estado atual da especificação

A cobertura funcional da API nesta versão é a seguinte:

| Área | Cobertura |
|---|---|
| Inicialização | ✔ Documentada |
| HTTP | ✔ Documentada |
| WebSocket | ✔ Documentada |
| Heartbeat | ✔ Documentado, com periodicidade a validar |
| Reconexão | ✔ Documentada |
| Estado global | ✔ Documentado |
| Faders | ✔ Fluxo documentado; path e escala pendentes |
| Gain | ✔ Documentado |
| Mute | ✔ Fluxo documentado; path do mute principal pendente |
| Pan | ✔ Fluxo documentado; escala pendente |
| EQ | ✔ Documentado; inventário integral de bandas pendente |
| Compressor/DYN | ✔ Documentado |
| Gate | ✔ Documentado |
| Auxiliares | ✔ Documentados |
| FX | ✔ Documentados; catálogo por efeito pendente |
| Presets | ✔ Documentados; Store/Delete pendentes |
| Shows, Snapshots e Cues | ✔ Catálogos documentados; comandos de operação pendentes |
| Configurações gerais | ✔ Documentadas |
| Medidores | ✔ Documentados |
| RTA | ✔ Fluxo documentado; bins e escala pendentes |
| Peak e clipping | ✔ Comportamento visual documentado; formato de dados pendente |
| Sincronização entre clientes | ✔ Documentada |
| Alterações externas | ✔ Documentadas |

## 1.2 Escopo

O escopo cobre a inicialização, carregamento HTTP, WebSocket, estado do mixer, canais, ganho, fader, mute, pan, EQ, compressor/DYN, gate, AUX, FX, Shows, Snapshots, Cues, presets, configurações, sincronização entre navegadores, medidores, reconexão e alterações originadas por clientes externos.

Não estão completamente especificados: o algoritmo interno do DSP, a conversão de todos os valores internos para unidades físicas, o formato binário de algumas capturas, os comandos exatos de Store/Delete de cenas e presets, e a compatibilidade entre firmwares.

## 1.3 Metodologia da engenharia reversa

Cada investigação isolou uma funcionalidade e correlacionou, quando disponível:

- gravação visual da operação;
- captura de rede PCAPNG/Wireshark;
- exportação HAR do navegador;
- linha temporal da ação e das mensagens;
- separação entre comportamento operacional, limitações e rastreabilidade.

A correlação entre vídeo, PCAPNG e HAR é particularmente forte nas capturas que preservaram a sessão WebSocket e a linha temporal completa. Em outras capturas, o HAR estava vazio ou os payloads estavam serializados/binários, pelo que a identificação do comando individual deve ser tratada com cautela.

## 1.4 Fontes das evidências

As fontes primárias da consolidação são o conjunto de documentos técnicos das 20 investigações, o documento de arquitetura geral, os relatórios PDF correspondentes, as capturas PCAPNG/HAR, os vídeos sincronizados e o README do conjunto de engenharia reversa. A associação entre cada assunto e o documento de origem está no Apêndice A.

O PCAPNG é a fonte primária para endereços, portas, TCP e cronologia de rede; o HAR é a fonte primária para a sessão WebSocket exportada pelo navegador; o vídeo é a fonte primária para a ação visível do operador. Um HAR com `entries: []` não pode ser usado para provar a mensagem de aplicação de um clique.

---

# 2. Arquitetura Geral

## 2.1 Topologia

A topologia observada é:

```text
Navegador / cliente de integração
        │  rede local, normalmente Wi-Fi ou Ethernet
        │  TCP/80
        ▼
Ui24 — 10.10.1.1
  ├── servidor HTTP local (rkdmixer)
  └── endpoint de upgrade para WebSocket
        │
        ▼
Estado central do mixer / DSP / engines de cenas e presets
```

Nas capturas de inicialização, o computador de teste apareceu como `10.10.1.106` e a mesa como `10.10.1.1`. Esses endereços são evidência do ambiente testado, não uma regra fixa de configuração.

Cada navegador mantém uma conexão TCP e uma sessão WebSocket própria. A mesa é a autoridade central do estado; os navegadores são representações e clientes de controlo.

### Diagrama de arquitetura de comunicação

```text
Chrome / Ui24Client A          Chrome / Ui24Client B
          │                              │
          └────────── HTTP/80 ───────────┘
                         │
                         ▼
                    Soundcraft Ui24
                 servidor HTTP rkdmixer
                         │
                  HTTP Upgrade 101
                         │
                         ▼
                 Sessões WebSocket
                         │
                         ▼
              Estado central / DSP / engines
                         │
             SETS, SETD, RTA, VU2, listas
                         │
                         ▼
                 sincronização/broadcast
                         │
                 todos os clientes ligados
```

## 2.2 Interface Web

A interface é servida pela própria mesa. O recurso principal observado é `/mixer.html`, acompanhado de HTML, JavaScript, CSS, imagens e outros recursos estáticos. A interface inicia o WebSocket a partir de JavaScript; nos relatórios aparecem funções como `netStart`, `netInit`, `networkTick` e `updater`.

A cadeia observada é:

```text
GET /mixer.html e recursos estáticos
        ↓
HTTP 200 OK
        ↓
WebSocket Upgrade
        ↓
HTTP 101 Switching Protocols
        ↓
estado inicial + telemetria + comandos
```

## 2.3 HTTP

O serviço principal observado é HTTP em TCP/80, com cabeçalho de servidor `rkdmixer`. A interface principal carregou com `HTTP/1.1 200 OK`. A conexão WebSocket é criada através de upgrade HTTP com `HTTP/1.1 101 Switching Protocols`.

O tráfego `GET /connecttest.txt` com `User-Agent: Microsoft NCSI`, frequentemente respondido com `301` e `Server: rkdmixer`, é um teste automático de conectividade do Windows e não uma operação do mixer. Deve ser filtrado pelo módulo de integração.

Foram observadas tentativas para HTTPS/TCP 443 e outros fluxos auxiliares, mas não houve confirmação de que HTTPS seja o transporte principal da aplicação. A comunicação principal documentada é HTTP/WebSocket sem criptografia de transporte.

## 2.4 WebSocket

O WebSocket é persistente, bidirecional e estabelecido sobre o serviço HTTP local. Nas exportações HAR aparecem URLs com padrão semelhante a:

```text
ws://10.10.1.1/socket.io/1/websocket/...
```

Também aparecem hosts `www.msftconnecttest.com` em alguns HARs, enquanto o PCAP identifica respostas locais de `10.10.1.1`/`rkdmixer`. Essa divergência deve ser tratada como artefacto de captura, associação de Host, redirecionamento ou ambiente de teste; não deve ser usada para concluir que o mixer depende de um servidor externo.

## 2.5 Modelo Cliente-Servidor

O navegador inicia a sessão e envia comandos. A Ui24 processa-os, atualiza o estado/DSP e publica o novo estado. Em alterações externas, um navegador que não iniciou a ação recebe a atualização através da sua própria sessão WebSocket, sem nova requisição HTTP.

## 2.6 Estado centralizado

O modelo mais consistente é **state-driven**:

```text
Cliente envia intenção/alteração
        ↓
Ui24 valida/processa e atualiza o estado oficial
        ↓
Ui24 publica alterações incrementais
        ↓
Cada cliente reconstrói a sua representação local
```

Não se deve tratar o estado local do navegador como autoridade. Em caso de conflito ou reconexão, o estado recebido da mesa prevalece.

---

# 3. Inicialização

## 3.1 Boot da mesa

Na energização foram observados ARP, DHCP, DNS e atividade TCP auxiliar. A mesa disponibilizou a interface HTTP antes de existir evidência de HTTPS funcional. Tentativas para portas fechadas geraram `RST/ACK`; esses resets não devem ser confundidos com falha do WebSocket principal.

## 3.2 Carregamento do mixer

O navegador solicita `/mixer.html` e os recursos dependentes. A aplicação fica operacional após o carregamento dos recursos e a abertura do WebSocket.

## 3.3 Download dos recursos

Foram observadas respostas HTTP 200 para recursos estáticos. A lista exata e a ordem podem variar com firmware e cache do navegador. A biblioteca não deve depender de uma contagem fixa de recursos; deve aguardar a disponibilidade do endpoint WebSocket e validar o estado recebido.

## 3.4 Handshake HTTP

Sequência mínima observada:

```http
GET /mixer.html HTTP/1.1
Host: 10.10.1.1

HTTP/1.1 200 OK
```

Depois, para o WebSocket:

```http
GET /socket.io/1/websocket/<identificador> HTTP/1.1
Upgrade: websocket

HTTP/1.1 101 Switching Protocols
```

Os cabeçalhos completos devem ser capturados novamente antes de implementar um cliente independente, pois os HARs não documentam sempre todos os campos de negociação.

## 3.5 Criação do WebSocket

Após o `101`, a sessão começa a transportar comandos de inicialização, identificação, listas e estado. A ordem mais comum observada é:

```text
USERTIME
SERIAL
SNAPSHOTLIST^Default
CUELIST^Default
MEDIA_GET_PLISTS
SETS / SETD de estado inicial
RTA / VU2
ALIVE e 2::
```

A ordem relativa pode variar. O cliente deve ser tolerante à reordenação e à chegada intercalada de medidores e mensagens de estado.

---

# 4. Sessão WebSocket

## 4.1 Handshake

O handshake é o upgrade HTTP 101 sobre TCP/80. A resposta confirma que a sessão passou do transporte HTTP para WebSocket. Foram observadas sessões persistentes com milhares de mensagens, incluindo capturas com 5.018, 5.814, 6.443, 12.132 e 14.626 mensagens.

## 4.2 Estrutura

Há pelo menos duas camadas:

1. **envelope/framing da biblioteca WebSocket/Socket.IO**, com marcadores observados como `2::` e `3:::`;
2. **mensagem de aplicação**, aparentemente textual, com campos separados por `^`.

Exemplos observados:

```text
3:::SETD^hw.8.gain^0.2661196891440367
3:::SETD^i.0.dyn.attack^0.34375
3:::SETD^i.0.gate.thresh^0.41508649951234255
READPRESET^eqch^f:Drums OH
SETS^i.0.eq.prname^Cajon
```

A implementação deve remover o envelope de transporte apenas quando a camada estiver claramente identificada e preservar a mensagem original para diagnóstico. Não é seguro assumir que cada segmento TCP corresponde a uma mensagem completa.

## 4.3 Persistência

Depois do handshake, as operações de mixer, cenas, presets, medidores e atualizações externas usam a mesma sessão WebSocket. Não foram observadas requisições HTTP independentes para cada alteração de parâmetro, leitura de preset ou operação de cenas.

## 4.4 Reconexão

Foram observados dois comportamentos relacionados:

- **reconexão da interface:** após uma perda de conectividade, o navegador volta a carregar `/mixer.html` com HTTP 200 e cria uma nova sessão;
- **continuidade normal:** durante alterações externas e operações regulares, a sessão existente permanece ativa, sem novo handshake.

A sequência de recuperação observada é:

```text
sessão perdida
    ↓
interface em Connecting / sem atualizações
    ↓
conectividade restaurada
    ↓
novo GET /mixer.html e recursos
    ↓
novo WebSocket / HTTP 101
    ↓
estado inicial completo + medidores + manutenção
```

A aplicação não deve assumir que consegue operar offline durante uma perda prolongada. Depois da reconexão, deve descartar ou reconciliar o estado local e considerar a Ui24 como fonte de verdade.

## 4.5 Heartbeat (caso observado)

Foram observadas mensagens `ALIVE` e o marcador `2::`, compatíveis com manutenção da sessão. A frequência exata e a semântica completa não foram determinadas. Não foi demonstrado um Ping/Pong WebSocket padrão independente. O cliente deve responder e/ou manter os mecanismos de heartbeat exigidos pela camada observada, sem fabricar periodicidade baseada apenas nesta documentação.

---

# 5. Modelo de Comunicação

O fluxo típico de um comando é:

```text
1. Operador ou automação altera um parâmetro
2. Cliente serializa uma mensagem de aplicação
3. Mensagem é enviada pelo WebSocket
4. Ui24 processa o parâmetro no estado/DSP
5. Ui24 envia a confirmação/estado resultante
6. Clientes atualizam a representação local
7. Medidores e mensagens ALIVE continuam intercalados
```

Para alterações comprovadas nos módulos DYN, Gate, AUX e FX, a unidade de alteração é normalmente um parâmetro individual (`SETD^path^valor`). Durante arraste de controles, podem ser enviados muitos SETD sucessivos.

O processamento deve ser assíncrono e orientado a eventos. Mensagens de telemetria não devem bloquear a aplicação de comandos, e comandos não devem ser confundidos com amostras de medidores.

---

# 6. Estrutura das Mensagens

A forma abstrata observada é:

```text
[envelope]TIPO^CAMPO_1^CAMPO_2^...^VALOR
```

Para mensagens de parâmetro:

```text
SETD^<path>^<valor>
SETS^<path-ou-chave>^<valor>
```

Para identificadores e listas:

```text
SERIAL^<serial>
SNAPSHOTLIST^<show-ou-contexto>^<conteúdo>
CUELIST^<show-ou-contexto>^<conteúdo>
PRESETLIST^<biblioteca>^<conteúdo>
READPRESET^<biblioteca>^<identificador>
```

Os separadores e os campos visíveis foram observados; a gramática completa de todas as mensagens não foi capturada. Valores podem ser inteiros, decimais, flags `0/1`, nomes, identificadores ou estruturas serializadas. Não converter automaticamente todos os números para dB, Hz ou percentagens sem um mapa de unidade confirmado.

Uma implementação recomendada deve guardar:

```text
rawFrame       mensagem original
transportType  WebSocket/Socket.IO
messageType    SETD, SETS, RTA, ...
path           caminho hierárquico, quando aplicável
valueRaw       valor textual original
value          valor convertido com tipo e unidade opcional
timestamp      hora de receção
direction      client_to_mixer ou mixer_to_client
source         sessão/cliente, quando conhecido
confidence     observed / inferred / unknown
```

---

# 7. Catálogo das Mensagens

## 7.0 Matriz geral de mensagens

| Mensagem | Direção | Função | Documentada |
|---|---|---|---|
| `SETD` | Cliente ↔ Mesa | Alteração ou publicação de um parâmetro individual | ✔ |
| `SETS` | Mesa → Cliente(s) | Publicação de estado/atributo sincronizável | ✔ |
| `GETD` | Não definida | Reservado; sem contrato operacional | ⚠ Parcial |
| `GETS` | Não definida | Reservado; sem contrato operacional | ⚠ Parcial |
| `PRESETLIST` | Mesa → Cliente(s) | Lista sincronizada de presets | ✔ |
| `READPRESET` | Mesa → cliente solicitante | Conteúdo completo de um preset lido | ✔ |
| `SNAPSHOTLIST` | Mesa → Cliente(s) | Lista de snapshots/cenas | ✔ |
| `CUELIST` | Mesa → Cliente(s) | Lista de cues | ✔ |
| `MEDIA_GET_PLISTS` | Cliente ↔ Mesa | Inicialização de listas de media/presets | ✔ Parcial |
| `SERIAL` | Mesa → Cliente | Identificação da unidade | ✔ |
| `USERTIME` | Cliente ↔ Mesa | Coordenação temporal da sessão | ✔ Parcial |
| `ALIVE` | Cliente ↔ Mesa | Manutenção da sessão | ✔ |
| `RTA` | Mesa → Cliente(s) | Telemetria do analisador RTA | ✔ Parcial |
| `VU2` | Mesa → Cliente(s) | Telemetria de níveis/medidores | ✔ Parcial |
| `2::` | Camada de transporte | Heartbeat/manutenção Socket.IO | ✔ |
| `3:::` | Camada de transporte | Envelope antes de mensagens de aplicação | ✔ |

“Direção provável” indica o papel funcional reconstruído a partir das capturas; não substitui uma captura explícita de cada direção.

## 7.1 `SETD`

**Estado:** documentado em múltiplas capturas.  
**Função:** alteração ou publicação incremental de um parâmetro do mixer.  
**Forma:** `SETD^<path>^<valor>`.

Exemplos:

```text
SETD^hw.8.gain^0.2661196891440367
SETD^i.0.dyn.threshold^<valor>
SETD^i.0.dyn.ratio^<valor>
SETD^i.0.dyn.attack^<valor>
SETD^i.0.dyn.release^<valor>
SETD^i.0.dyn.outgain^<valor>
SETD^i.0.dyn.softknee^<valor>
SETD^i.0.gate.threshold^<valor>
SETD^i.0.gate.depth^<valor>
SETD^i.0.gate.attack^<valor>
SETD^i.0.gate.hold^<valor>
SETD^i.0.gate.release^<valor>
SETD^i.0.gate.enabled^<0|1>
SETD^i.<canal>.aux.<auxiliar>^<valor>
SETD^i.8.fx.0.value^<valor>
SETD^i.9.fx.3.mute^<0|1>
```

Durante fader/gain/EQ, a interface pode emitir séries de SETD enquanto o controlo é arrastado. `SETD` é também usado na publicação do estado resultante para outros clientes.

## 7.2 `SETS`

**Estado:** confirmado como mensagem de estado; semântica completa ainda parcialmente inferida.  
**Função:** publicar um valor/estado de maior nível ou uma alteração identificável no estado global.

Exemplos:

```text
SETS^model^ui24
SETS^firmware^3.4.8318-ui24
SETS^i.0.eq.prname^Drums OH
SETS^i.0.eq.prname^Cajon
```

Na sincronização entre navegadores, `SETS` aparece junto com `SETD` depois de `READPRESET`, sendo usado para informar o nome/estado aplicado e permitir que os clientes reconstruam a interface.

## 7.3 `GETD`

**Estado:** não confirmado nas capturas analisadas.  
O nome foi considerado na documentação inicial, mas não há exemplo utilizável que prove a gramática, a direção ou a necessidade deste comando. Não implementar como requisito sem nova captura.

## 7.4 `GETS`

**Estado:** não confirmado nas capturas analisadas.  
Tratar como reservado/desconhecido. Não confundir com requisições HTTP GET.

## 7.5 `PRESETLIST`

**Estado:** confirmado.  
**Função:** transmitir a lista sincronizada de presets de uma biblioteca. Bibliotecas observadas: `eqch`, `gate` e `dynch`.

A lista é atualizada após criação e remoção. O formato completo do conteúdo não foi preservado de forma suficiente para definir uma gramática rígida; o parser deve aceitar conteúdo variável e manter a forma raw.

## 7.6 `READPRESET`

**Estado:** confirmado.  
**Função:** retornar/transportar o preset solicitado e os parâmetros completos armazenados.

Exemplos:

```text
READPRESET^eqch^f:Drums OH
READPRESET^eqch^u:Cajon
READPRESET^gate^u:TESTANDO
READPRESET^dynch^u:TESTANDO
```

Os prefixos observados distinguem preset de fábrica (`f:`) e de utilizador (`u:`). A leitura retornou informação suficiente para reconstruir o preset do módulo, mas o serializador completo e todos os identificadores internos não estão especificados.

## 7.7 `SNAPSHOTLIST`

**Estado:** confirmado como mensagem de catálogo/sincronização.  
**Função:** disponibilizar ou atualizar a lista de snapshots/cenas no contexto de um Show. `SNAPSHOTLIST^Default` aparece no carregamento inicial. O formato interno completo da lista não foi confirmado.

## 7.8 `CUELIST`

**Estado:** confirmado como mensagem de catálogo/sincronização.  
**Função:** disponibilizar ou atualizar a lista de cues. `CUELIST^Default` aparece no carregamento inicial. Operações completas sobre múltiplos cues não foram capturadas.

## 7.9 `MEDIA_GET_PLISTS`

**Estado:** confirmado no início de sessões.  
**Função:** mensagem de inicialização relacionada a listas de media/presets. A resposta e o modelo completo de dados não foram determinados; deve ser tratada como mensagem de sincronização, não como alteração de canal.

## 7.10 `SERIAL`

**Estado:** confirmado.  
**Função:** identificação do equipamento. Exemplo observado: `SERIAL^50380031995`.

## 7.11 `USERTIME`

**Estado:** confirmado como mensagem de inicialização/coordenação temporal.  
O formato e se o valor é enviado pelo cliente ou pela mesa dependem do frame observado. Guardar a mensagem raw e não assumir que representa o relógio do sistema operacional.

## 7.12 `ALIVE`

**Estado:** confirmado.  
**Função:** manutenção/atividade da sessão. Deve ser processada independentemente dos parâmetros do mixer. A periodicidade exata não foi especificada.

## 7.13 `RTA`

**Estado:** confirmado.  
**Função:** dados de analisador RTA/níveis. É uma mensagem temporária e contínua, não um parâmetro persistente. A estrutura dos bins, escala, janela e frequência exata não foram determinados.

## 7.14 `VU2`

**Estado:** confirmado em múltiplas capturas.  
**Função:** atualização de medidores/níveis da interface. Deve ser tratada como telemetria de alta frequência; o formato exato e o mapa de canais precisam de captura dedicada.

## 7.15 `2::` e `3:::`

**Estado:** envelope observado, associado à camada de transporte Socket.IO/WebSocket. `2::` aparece em mensagens de manutenção; `3:::` precede exemplos de mensagens de aplicação. O cliente deve manter uma camada de framing separada da camada de comandos.

## 7.16 ACK, erros e mensagens de Store/Delete

**Estado:** não confirmado como resposta explícita para Store/Delete de cenas ou gravação de presets. A palavra ACK aparece em contexto TCP e em pendências dos relatórios, mas isso não prova um ACK de aplicação. Não implementar confirmação transacional sem captura específica.

---

# 8. Estrutura dos Parâmetros

O caminho de parâmetro é hierárquico e geralmente segue:

```text
<namespace>.<índice>.<módulo>.<parâmetro>
```

Exemplos:

```text
hw.8.gain
i.0.dyn.threshold
i.0.gate.attack
i.0.aux.0.post
i.8.fx.0.value
```

`hw.8` e `i.0` não devem ser tratados como o mesmo tipo de índice sem validação. A captura do ganho mostra `hw.8.gain`, enquanto DYN/Gate usam `i.0.*`; o número visual do canal não é necessariamente o índice interno.

Valores booleanos foram observados como `0`/`1`. Valores de fader, ganho, EQ, DYN, Gate e FX são frequentemente normalizados/quantizados internamente. A API deve manter simultaneamente o valor raw e o valor interpretado, com unidade opcional.

## 8.1 Mapa de módulos observado

| Módulo | Padrão observado | Parâmetros/evidências |
|---|---|---|
| Entrada/hardware | `hw.<n>.*` | `gain`; ganho capturado de forma legível |
| Canal/mixer | `i.<n>.*` | namespace usado por DYN, Gate, AUX e FX |
| Fader | não capturado de forma legível | comportamento de arraste confirmado, path pendente |
| Mute | comando principal não capturado de forma legível; observado em AUX/FX | valores 0/1 aparecem em `aux.*.mute` e `fx.*.mute` |
| Pan | não capturado de forma legível | payload binário/serializado |
| EQ | `i.<n>.eq.*` | `prname`, `prmod`, `hpf.freq`, `b1.freq` confirmados no fluxo de presets |
| Compressor/DYN | `i.<n>.dyn.*` | threshold, ratio, attack, release, outgain, softknee |
| Gate | `i.<n>.gate.*` | threshold/thresh, depth, attack, hold, release, enabled |
| AUX | `i.<canal>.aux.<bus>.*` | level/valor, `post`, `mute` observados; nomenclatura completa pendente |
| FX | `i.<canal>.fx.<n>.*` | `value`, `post`, `mute`; seleção e retornos observados |
| Cenas | listas e mensagens de catálogo | `SNAPSHOTLIST`, `CUELIST`; comandos Store/Recall/Delete pendentes |
| Presets | bibliotecas `eqch`, `gate`, `dynch` | `PRESETLIST`, `READPRESET` |
| Medidores | `RTA`, `VU2` | estrutura dos dados pendente |

---

# 9. Fluxos Funcionais

## 9.1 Fader

A evidência de fader comprovou a alteração visual durante arraste e a permanência da comunicação, mas o HAR estava vazio e o comando não foi recuperado de forma legível. O fluxo esperado, por analogia com outros módulos, é WebSocket persistente com alterações incrementais; o path e a escala do fader devem ser validados antes da implementação.

## 9.2 Gain

O ganho foi capturado como séries de:

```text
SETD^hw.8.gain^<valor>
```

A interface enviou valores sucessivos durante o movimento. RTA, VU2 e ALIVE continuaram a chegar em paralelo.

## 9.3 Mute

A evidência de Mute comprovou a alternância visual e a sessão TCP ativa, mas não comprovou o comando WebSocket devido a HAR vazio. Flags de mute em AUX/FX foram comprovadas em outras capturas, mas isso não autoriza assumir que o mute principal use exatamente o mesmo path.

## 9.4 Pan

O PAN foi manipulado com comunicação persistente, porém os payloads estavam binários/serializados e sem comando textual legível. O mecanismo funcional está confirmado; path, escala e valores extremos estão pendentes.

## 9.5 EQ

O EQ usa paths sob `i.<n>.eq.*`. O carregamento de presets demonstrou parâmetros como:

```text
SETS^i.0.eq.prname^Drums OH
SETD^i.0.eq.prmod^0
SETD^i.0.eq.hpf.freq^0
SETD^i.0.eq.b1.freq^0
```

Os nomes das bandas e todos os parâmetros não foram inventariados integralmente. Uma das capturas de EQ não permitiu ler comandos individuais devido ao HAR vazio/payload serializado.

## 9.6 Compressor/DYN

Parâmetros confirmados:

```text
SETD^i.<n>.dyn.threshold^<valor>
SETD^i.<n>.dyn.ratio^<valor>
SETD^i.<n>.dyn.attack^<valor>
SETD^i.<n>.dyn.release^<valor>
SETD^i.<n>.dyn.outgain^<valor>
SETD^i.<n>.dyn.softknee^<valor>
```

As alterações são individuais e podem formar séries extensas durante o arraste.

## 9.7 Gate

Parâmetros confirmados:

```text
SETD^i.<n>.gate.threshold^<valor>
SETD^i.<n>.gate.depth^<valor>
SETD^i.<n>.gate.attack^<valor>
SETD^i.<n>.gate.hold^<valor>
SETD^i.<n>.gate.release^<valor>
SETD^i.<n>.gate.enabled^<0|1>
```

Uma captura PDF também apresenta `gate.thresh`; a implementação deve aceitar/registrar a variante observada e validar qual forma é emitida pelo firmware alvo.

## 9.8 AUX

AUX usa paths semelhantes a:

```text
SETD^i.<canal>.aux.<bus>^<valor>
SETD^i.0.aux.0.post^<0|1>
SETD^i.0.aux.0.mute^<0|1>
```

A captura confirmou alterações de nível/envio, `post` e mute em auxiliares. A correspondência entre índice de bus e nome visual deve ser mantida como tabela configurável.

## 9.9 FX

Foram observados seleção de efeito, parâmetros internos, níveis de envio, retorno e paths como:

```text
SETD^i.8.fx.0.value^<valor>
SETD^i.9.fx.3.post^<0|1>
SETD^i.9.fx.3.mute^<0|1>
SETD^i.8.fx.3.mute^<0|1>
```

O catálogo completo de parâmetros por tipo de efeito não foi extraído. Não assumir que `value` seja suficiente para todos os efeitos.

## 9.10 Presets

Bibliotecas independentes observadas: `eqch`, `gate` e `dynch`.

Fluxo comprovado:

```text
PRESETLIST inicial
    ↓
criação do preset
    ↓
PRESETLIST contendo o novo nome
    ↓
seleção/leitura
    ↓
READPRESET^<biblioteca>^<f:ou-u:><nome>
    ↓
parâmetros completos do preset
    ↓
remoção
    ↓
PRESETLIST sem o preset
```

Os comandos de gravação e exclusão não foram identificados de forma independente. A API deve separar `read/reconstruct` — comprovado — de `store/delete` — ainda dependente de nova captura.

## 9.11 Shows, Snapshots e Cues

`SNAPSHOTLIST` e `CUELIST` são recebidos no carregamento e durante a sessão. As operações da área Settings → Shows ocorreram no WebSocket, sem requisições HTTP específicas. O modelo de objetos é inferido como catálogo sincronizado por Show.

Não estão comprovados os frames exatos de Store, Recall, Delete, importação/exportação, confirmação de sucesso ou conflito entre operadores.

## 9.12 Configurações

A interface principal usa HTTP/WebSocket. A área administrativa observada apresentou HTTP Basic Authentication, com respostas `401 Authorization Required`, e posteriormente novas sessões WebSocket. A API deve modelar a autenticação administrativa separadamente da sessão normal do mixer e nunca enviar credenciais por logs.

## 9.13 Monitorização e emergência

Uma futura camada de IA pode observar `RTA`/`VU2`, alterações externas e estado de ganho/fader/mute. Para uma ação de emergência, o controlador deve:

1. confirmar que a sessão está autenticada e sincronizada;
2. obter/validar o estado atual;
3. aplicar a menor alteração reversível possível;
4. limitar taxa de comandos durante arrastes e correções;
5. aguardar a publicação do estado resultante;
6. verificar se o nível/medidor melhorou;
7. registrar raw frames, decisão, timestamp e reversão.

A documentação comprova transporte e estado, não uma estratégia acústica de prevenção de microfonia. A lógica de IA deve ser validada com sinais e limites seguros antes de controlar uma mesa em produção.

---

# 10. Sincronização entre Clientes

A experiência com dois navegadores demonstrou:

```text
Navegador operador
    └── READPRESET^eqch^f:Drums OH
        └── depois, estado aplicado

Ui24 / estado central
    ├── SETS^i.0.eq.prname^Drums OH
    └── vários SETD^i.0.eq.*

Navegador observador
    └── recebe SETS + SETD na sua própria sessão
```

Para `Drums OH`, a diferença observada entre `READPRESET` e `SETS` foi aproximadamente 28 ms; para `Cajon`, aproximadamente 34 ms. Esses valores são amostras de captura, não SLA.

A distinção operacional é:

| Tipo | Papel provável/observado |
|---|---|
| comando enviado pelo operador | intenção ou alteração numa sessão cliente |
| `READPRESET` | resposta funcional dirigida ao cliente que solicitou a leitura |
| `SETS` | publicação de estado/atributo sincronizável |
| `SETD` | publicação incremental de parâmetros |
| `RTA`/`VU2` | telemetria transitória para todos os clientes |
| `ALIVE`/`2::` | manutenção de sessão |

A implementação deve aplicar `SETS` e `SETD` idempotentemente, por path, e não depender da origem local para aceitar uma atualização. Alterações externas são eventos de primeira classe.

---

# 11. Medidores em Tempo Real

A Ui24 publica continuamente medidores enquanto a sessão WebSocket está ativa. Foram observados RTA e VU2, com atualização gráfica de níveis e clipping. As mensagens coexistem com comandos e estado persistente na mesma sessão.

Características confirmadas:

- não há polling HTTP por amostra;
- os dados são temporários e substituídos por novas amostras;
- a interface atualiza enquanto a sessão permanece aberta;
- os medidores podem continuar intercalados durante alterações de ganho/fader;
- RTA e VU2 não são, por si só, confirmação de aplicação de um comando.

Limitações:

- não foi determinado o algoritmo RTA;
- não foram determinados bins, escala, janela e unidades;
- não foi comprovado o mapa completo de canais/buses;
- PCAP demonstra dados de transporte e estado, não a medição acústica bruta.

Recomendação: usar um consumidor de telemetria separado do reconciliador de estado e aplicar timestamp de receção, deteção de gaps e qualidade da amostra.

---

# 12. Reconexão

O estado de conexão recomendado é:

```text
DISCONNECTED
  → LOADING_HTTP
  → HTTP_READY
  → WS_CONNECTING
  → SYNCING
  → READY
  → DEGRADED / RECONNECTING
```

Ao entrar em `SYNCING`, o cliente deve:

1. bloquear automações destrutivas ou marcá-las como pendentes;
2. aceitar identificação, listas e estado inicial;
3. reconstruir o store por `SETS`/`SETD`;
4. reativar medidores quando RTA/VU2 chegarem;
5. somente então marcar a sessão como `READY`.

Depois de perda prolongada, não reenviar cegamente a última fila de comandos: a mesa pode ter sido alterada por outro cliente. Revalidar cada intenção contra o estado atual.

---

# 13. Alterações Externas

A evidência de alterações externas demonstrou que a interface monitorada atualiza quando a alteração é originada por outro cliente conectado à mesma mesa. Não houve novo HTTP nem novo WebSocket; a atualização chegou pela sessão existente.

O comportamento implica:

- o estado oficial é mantido pela Ui24;
- qualquer cliente pode ser observador passivo;
- a API deve reconciliar eventos que não causou;
- a origem física da alteração nem sempre está codificada na mensagem;
- logs locais devem distinguir `origin=local_command` de `origin=external_observation` por correlação, não por suposição.

---

# 14. Modelo de Estado da Ui24

Um modelo lógico recomendado é:

```text
Ui24State
├── connection
│   ├── host, port, sessionId, status
│   ├── firmware, model, serial
│   └── lastAlive, lastFrame
├── mixer
│   ├── inputs[i]
│   │   ├── gain, fader, mute, pan
│   │   ├── eq
│   │   ├── dyn
│   │   ├── gate
│   │   ├── aux[bus]
│   │   └── fx[slot]
│   ├── buses / masters
│   └── patching / general settings
├── scenes
│   ├── activeShow
│   ├── snapshots[]
│   └── cues[]
├── presets
│   ├── eqch[]
│   ├── gate[]
│   └── dynch[]
├── meters
│   ├── rta
│   └── vu2
└── raw / audit
```

### Hierarquia funcional do mixer

```text
Ui24State / Mesa
        │
        ├── Inputs / Canais
        │       ├── Gain / Fader / Mute / Pan
        │       ├── EQ
        │       ├── Gate
        │       ├── Compressor / DYN
        │       ├── Aux Sends
        │       └── FX Sends / Returns
        │
        ├── Buses / Masters
        ├── Shows / Snapshots / Cues
        ├── Presets
        ├── Meters: RTA / VU2 / Peak / Clip
        └── Connection / Raw / Audit
```

O estado deve suportar três camadas:

1. **raw store:** frames originais para auditoria e futuras descobertas;
2. **normalized store:** paths e tipos convertidos;
3. **derived store:** dB, unidades, alarmes, detecção de clipping e estado da IA.

A autoridade deve ser por mensagem recebida da Ui24, não por ordem de chegada de cliques locais. Cada alteração deve guardar sequência temporal e origem de sessão quando disponível.

---

# 15. Modelo recomendado para implementação da API

Este capítulo é a arquitetura lógica que liga o protocolo observado ao código do Audio Copilot.

```text
Audio Copilot
  └── Ui24Client
        └── Connection Manager
              ├── HttpLoader (HTTP)
              └── WebSocketTransport (TCP/80)
                    └── FrameDecoder
                          └── MessageParser
                                └── Dispatcher
                                      ├── StateReducer / Models
                                      ├── TelemetryStream
                                      ├── CommandWriter
                                      └── Reconciler / AuditLog
                                            └── Application
```

## 15.1 Componentes

```text
HttpLoader
  └── carrega mixer.html/recursos e trata auth administrativa
WebSocketTransport
  └── TCP/80, upgrade, framing, reconnect
FrameDecoder
  └── reagrupa frames e separa envelope Socket.IO
MessageParser
  └── separa tipo, path, campos e raw
StateReducer
  └── aplica SETS/SETD/listas/identificação
TelemetryStream
  └── RTA/VU2 com backpressure e timestamps
CommandWriter
  └── serializa comandos validados e limita taxa
Reconciler
  └── correlaciona comandos locais e alterações externas
SafetyController
  └── autorizações, limites, dry-run e reversão
AuditLog
  └── frames, decisões, erros e estado de conexão
```

## 15.2 Interface interna sugerida

```text
connect(target) -> Session
subscribe(eventType, handler)
sendSetD(path, rawValue) -> CommandHandle
getState() -> Ui24State
getRawFrames(filter) -> Frame[]
readPreset(kind, id) -> PresetReadResult
requestResync() -> SyncResult
disconnect(reason)
```

`sendSetD` deve ser restrito a paths permitidos e exigir estado `READY`, salvo modo explicitamente controlado de diagnóstico. Para comandos ainda não confirmados, como Store/Delete, a API deve expô-los inicialmente como `unsupported` ou `experimental`, não como operação garantida.

## 15.3 Validação

Antes do envio:

- validar path, índice, tipo e faixa conhecida;
- preservar o valor raw quando a unidade não estiver confirmada;
- rejeitar NaN, infinito e valores fora da faixa segura;
- aplicar debounce/throttle em controlos contínuos;
- limitar alterações automáticas por segundo;
- exigir confirmação de estado após envio.

---

# 16. Boas práticas

1. Usar a porta 80/WebSocket observada e não assumir HTTPS até o firmware alvo o confirmar.
2. Separar tráfego NCSI, DNS, ARP, ICMP, HTTPS auxiliar e resets de portas fechadas do fluxo principal.
3. Não interpretar `RST/ACK` isolado como falha da mesa.
4. Reagrupar TCP/WebSocket antes de fazer parsing.
5. Guardar sempre a mensagem raw e o envelope original.
6. Tratar a ordem `READPRESET → SETS/SETD` como padrão observado, não como contrato rígido para todas as operações.
7. Aceitar mensagens desconhecidas e registrar métricas, em vez de encerrar a sessão.
8. Aplicar updates por path de forma idempotente.
9. Diferenciar estado persistente de telemetria transitória.
10. Revalidar o estado após reconexão e antes de automação corretiva.
11. Isolar a rede de gestão e restringir clientes autorizados.
12. Não registrar passwords Basic Authentication em logs ou capturas partilhadas.
13. Preferir modo somente leitura durante a fase inicial do monitoramento de IA.
14. Testar ações de emergência com limites, dry-run, watchdog e reversão.
15. Identificar firmware/modelo/serial na sessão e manter matrizes de compatibilidade.

---

# 17. Limitações conhecidas

- Não existe documentação oficial do protocolo nos artefactos analisados.
- A maioria das evidências é de uma configuração de rede e de uma ou poucas versões de firmware.
- O host observado em alguns HARs (`www.msftconnecttest.com`) diverge do endpoint local do PCAP; a causa não foi resolvida.
- Fader, mute principal, pan e EQ tiveram capturas sem payload de aplicação legível.
- `GETD` e `GETS` não foram confirmados.
- O path completo e as escalas de todos os faders, canais e buses não foram inventariados.
- O formato completo de `PRESETLIST`, `READPRESET`, `SNAPSHOTLIST` e `CUELIST` não foi normalizado.
- Não foram capturados de forma conclusiva os comandos de Store/Delete/Recall e os ACKs de aplicação.
- A frequência exata de `ALIVE`, RTA e VU2 não foi estabelecida.
- Não foi separado de forma completa o mapa de medidores por canal/bus.
- Não foi determinado o algoritmo interno do DSP/RTA nem a conversão para unidades físicas.
- Não foi testada de forma suficiente a concorrência de escrita de múltiplos clientes.
- Não foram validados comportamento e compatibilidade após atualização de firmware.
- HTTP sem TLS e Basic Authentication em área administrativa podem expor credenciais e estado na rede local.
- A documentação comprova alterações de estado, mas não garante que uma alteração automatizada seja acusticamente segura.

---

# 18. Glossário

| Termo | Significado |
|---|---|
| API | Interface de programação do módulo de integração |
| AUX | Barramento/saída auxiliar e envios por canal |
| ALIVE | Mensagem observada de manutenção/atividade da sessão |
| Broadcast | Publicação do estado para outros clientes conectados; comprovada por sincronização entre navegadores, ainda que o mecanismo interno não seja exposto |
| CUE | Elemento de sequência/controle dentro do sistema de Shows |
| DSP | Processamento digital interno da mesa |
| DYN | Módulo de dinâmicos/compressor |
| EQ | Equalizador |
| FX | Efeitos e seus envios/retornos |
| Frame | Unidade recebida na camada de transporte WebSocket |
| HAR | HTTP Archive exportado pelo navegador |
| Heartbeat | Mensagens de manutenção da sessão; `ALIVE` e `2::` foram observados |
| HTTP 101 | Resposta que confirma o upgrade para WebSocket |
| HTTP Basic | Autenticação observada em páginas administrativas |
| NCSI | Network Connectivity Status Indicator do Windows |
| PCAPNG | Arquivo de captura de pacotes de rede |
| PRESETLIST | Lista sincronizada de presets de uma biblioteca |
| READPRESET | Leitura/transporte do conteúdo de um preset |
| RTA | Real Time Analyzer / dados de análise espectral |
| SET | Nome genérico para uma atualização de estado; não foi isolado como tipo independente nas capturas |
| SETD | Mensagem incremental de parâmetro/estado detalhado |
| SETS | Mensagem de estado/atributo sincronizável |
| Peak | Indicador de pico/nível máximo apresentado pelos medidores |
| Clip | Indicação de clipping/saturação visual observada na interface |
| VU | Medição de nível; `VU2` é o identificador de mensagem observado |
| Socket.IO | Camada/envelope associado aos marcadores `2::` e `3:::` observados no WebSocket |
| Show | Contexto que agrupa snapshots/cues/configuração |
| Snapshot | Cena/configuração armazenada |
| TCP/80 | Transporte principal observado para HTTP e WebSocket |
| Telemetria | Dados transitórios de medição e manutenção |
| Ui24 | Nome curto usado nesta especificação para Soundcraft Ui24/Ui24R |
| VU2 | Mensagem/fluxo observado de medidores de nível |
| WebSocket | Canal persistente bidirecional após HTTP Upgrade |

---

# 19. Recomendações de Implementação

Este capítulo faz a transição entre a engenharia reversa e o desenvolvimento do cliente do Audio Copilot.

## 19.1 Arquitetura recomendada

```text
Audio Copilot
      ↓
Ui24Client
      ↓
Connection Manager
      ↓
WebSocket Transport
      ↓
Frame Decoder / Parser
      ↓
Dispatcher por tipo de mensagem
      ↓
State Reducer / Models
      ↓
Application, monitorização e automação
```

O parser deve ser independente do modelo de domínio. O dispatcher deve encaminhar `SETD`/`SETS`, listas, presets, telemetria e manutenção para componentes separados. Mensagens desconhecidas devem ser preservadas e registadas, nunca descartadas silenciosamente.

## 19.2 Regras operacionais

1. Manter uma única sessão WebSocket por cliente lógico e evitar conexões concorrentes acidentais.
2. Reconstruir completamente o estado após reconexão; não assumir que o estado local continuou válido.
3. Tratar a Ui24 como autoridade central e aceitar alterações externas.
4. Implementar heartbeat e deteção de timeout com base nas mensagens realmente observadas, sem fixar uma periodicidade não validada.
5. Detetar automaticamente transições `READY → RECONNECTING` e `RECONNECTING → SYNCING`.
6. Sincronizar clientes através do estado publicado pela mesa, não através de uma réplica local isolada.
7. Aplicar `SETD` de forma idempotente por caminho e conservar o valor raw.
8. Desacoplar medidores de estado persistente, usando backpressure para não bloquear comandos.
9. Limitar e agrupar alterações contínuas de controlos para evitar uma fila excessiva durante arrastes.
10. Rejeitar ações automatizadas quando a sessão não estiver sincronizada, autenticada ou identificada por modelo/firmware.
11. Usar modo somente leitura e `dry-run` durante a validação inicial do módulo de IA.
12. Para ações de emergência, usar limites, watchdog, auditoria, confirmação do estado resultante e reversão explícita.

## 19.3 Versionamento da especificação

Esta versão **1.0** constitui a primeira edição oficial da especificação consolidada. A versão deve ser incrementada quando uma nova captura:

- confirmar uma mensagem anteriormente não validada;
- alterar a direção ou semântica de uma mensagem;
- introduzir paths ou módulos incompatíveis;
- demonstrar diferenças relevantes de firmware;
- resolver uma pendência listada na secção 17 ou na matriz de rastreabilidade.

---

# Apêndice A — Rastreabilidade

## A.1 Mapa de assuntos para documentos de origem

| Assunto | Documento de origem |
|---|---|
| Arquitetura geral | I00 |
| Inicialização e rede | I01 |
| Carregamento da interface HTTP/WebSocket | I02 |
| Reconexão da interface | I03 |
| Fader | I04 |
| Mute/Unmute | I05 |
| Gain | I06 |
| Pan | I07 |
| EQ | I08 |
| Compressor/DYN | I09 |
| Gate | I10 |
| Auxiliares | I11 |
| FX | I12 |
| Shows, Snapshots e Cues | I13 |
| Presets | I14 |
| RTA e medidores | I15 |
| Configurações gerais | I16 |
| Sincronização entre navegadores | I17 |
| Reconexão | I18 |
| Medidores em tempo real | I19 |
| Alterações externas | I20 |

## A.2 Matriz de rastreabilidade das conclusões principais

| Conclusão consolidada | Sprints principais | Confiança |
|---|---|---|
| HTTP local em TCP/80 serve a interface | I01–I03, I06, I09–I20 | Muito alta |
| Upgrade HTTP 101 cria WebSocket persistente | I02, I03, I06, I09–I20 | Muito alta |
| Estado e comandos compartilham a sessão WebSocket | I06, I09–I14, I17, I20 | Alta |
| `SETD` é alteração incremental por path | I06, I09–I12, I17 | Muito alta nos paths observados |
| `SETS`/`SETD` sincronizam outros clientes | I17 | Muito alta no cenário de presets EQ |
| `PRESETLIST`/`READPRESET` são usados para presets | I14, I17 | Muito alta |
| `ALIVE`, `RTA`, `VU2` coexistem no canal | I02, I03, I06, I15, I19 | Alta |
| reconexão recarrega HTTP e recria a sessão | I03, I18 | Alta |
| alterações externas chegam pela sessão existente | I20 | Alta |
| `GETD`/`GETS` são comandos implementáveis | nenhuma captura conclusiva | Não confirmado |
| ACK de Store/Delete é resposta de aplicação | I13/I14 indicam pendência | Não confirmado |

Esta matriz deve ser atualizada sempre que uma nova captura resolver uma das pendências acima.

