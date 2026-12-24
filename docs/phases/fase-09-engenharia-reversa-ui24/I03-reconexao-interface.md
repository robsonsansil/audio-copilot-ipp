# Sprint I03 — Reconexão da Interface

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da Soundcraft Ui24 durante o processo de reconexão da interface web, analisando a sequência completa desde o recarregamento da aplicação até o restabelecimento integral da comunicação em tempo real entre o navegador e a mesa.

Esta Sprint tem como objetivo compreender como a interface recupera o estado operacional após uma nova conexão, identificando todas as etapas envolvidas no carregamento HTTP, estabelecimento da sessão WebSocket, sincronização inicial e retomada da telemetria em tempo real. :chatgpt-content-reference{index="0"}

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark

## Evidências utilizadas

- captura.mp4
- captura.pcapng
- captura.har

Os três artefatos foram analisados de forma sincronizada para correlacionar os eventos observados na interface com o tráfego de rede e a comunicação WebSocket. :chatgpt-content-reference{index="1"}

---

# Cenário de Captura

Durante a captura, a interface da Soundcraft Ui já se encontrava aberta quando iniciou a gravação.

Foi observado o recarregamento completo da aplicação web, seguido do restabelecimento automático da comunicação com a mesa.

A captura contemplou:

- carregamento dos recursos HTTP;
- abertura de nova sessão WebSocket;
- sincronização inicial do estado da mesa;
- retomada dos medidores em tempo real;
- manutenção da sessão até o encerramento da captura. :chatgpt-content-reference{index="2"} :chatgpt-content-reference{index="3"}

---

# Arquitetura Observada

Durante esta Sprint foi observado o seguinte fluxo de comunicação:

```text
Browser
     │
HTTP GET
     │
     ▼
10.10.1.1 (Servidor rkdmixer)
     │
Carregamento da Interface
     │
HTTP 101 Switching Protocols
     │
     ▼
WebSocket Persistente
     │
SETS
SETD
RTA
VU2
ALIVE
USERTIME
SNAPSHOTLIST
CUELIST
MEDIA_GET_PLISTS
```

✔ Observado durante os testes:

- servidor HTTP local em 10.10.1.1;
- cabeçalho HTTP `Server: rkdmixer`;
- carregamento completo da aplicação web;
- abertura automática do WebSocket;
- sincronização inicial do estado do mixer;
- telemetria contínua após a reconexão. :chatgpt-content-reference{index="4"}

---

# Protocolo de Comunicação

| Item | Resultado | Evidência |
|------|-----------|-----------|
| HTTP | ✔ Observado | Recursos carregados via porta 80 |
| WebSocket | ✔ Observado | HTTP 101 Switching Protocols |
| TCP | ✔ Observado | Sessão persistente |
| HTTPS | ✘ Não observado | Não identificado nesta Sprint |
| UDP | ✘ Não observado como protocolo principal | Apenas protocolos auxiliares |

O servidor HTTP respondeu utilizando o identificador:

```text
Server: rkdmixer
```

O WebSocket foi estabelecido sobre TCP utilizando a porta 80. :chatgpt-content-reference{index="5"}

---

# Capturas Realizadas (Wireshark)

Resumo da captura:

| Item | Valor |
|------|-------|
| Duração do PCAP | 55,689 s |
| Total de pacotes | 16.272 |
| Cliente | 10.10.1.106 |
| Servidor | 10.10.1.1 |
| Porta | TCP/80 |

Tráfego principal:

```text
10.10.1.106
        ⇅
10.10.1.1:80
```

Volume observado:

Servidor → Cliente

- 10.038 pacotes
- 4.877.157 bytes

Cliente → Servidor

- 5.940 pacotes
- 512.468 bytes :chatgpt-content-reference{index="6"}

---

# Estrutura das Mensagens

## Handshake

✔ Observado durante os testes.

O navegador realizou upgrade da conexão HTTP para WebSocket recebendo:

```text
HTTP/1.1 101 Switching Protocols
```

Após o handshake iniciou-se imediatamente a sincronização do estado da mesa. :chatgpt-content-reference{index="7"}

---

## Mensagens identificadas

Durante esta Sprint foram observadas mensagens contendo:

```text
USERTIME
SERIAL
MEDIA_GET_PLISTS
SNAPSHOTLIST
CUELIST
SETS
SETD
RTA
VU2
ALIVE
2::
```

Essas mensagens compõem o protocolo de sincronização utilizado pela interface web. :chatgpt-content-reference{index="8"}

---

# Parâmetros Identificados

O estado inicial recebido pelo navegador contém informações completas do mixer.

Entre os parâmetros observados:

- model^ui24
- firmware^3.4.8318-ui24
- nomes dos canais
- mute
- solo
- ganho
- pan
- faders
- equalização
- gate
- dinâmica
- de-esser
- auxiliares
- buses
- medidores (VU2)
- analisador RTA

✔ Observado durante os testes. :chatgpt-content-reference{index="9"}

---

# Fluxo de Comunicação

Fluxo observado durante a reconexão:

```text
Browser

↓

HTTP GET

↓

Servidor rkdmixer

↓

Carregamento dos recursos

↓

101 Switching Protocols

↓

WebSocket

↓

Handshake

↓

USERTIME
SERIAL

↓

Solicitações

SNAPSHOTLIST
CUELIST
MEDIA_GET_PLISTS

↓

SETS
SETD

↓

Estado completo do Mixer

↓

ALIVE

↓

RTA

↓

VU2

↓

Sincronização contínua
```

✔ Observado durante os testes. :chatgpt-content-reference{index="10"}

---

# Sincronização entre Clientes

✔ Observado durante os testes.

Após a abertura do WebSocket, o navegador recebeu imediatamente o estado completo da mesa.

Em seguida passaram a ser recebidas mensagens periódicas contendo:

- RTA;
- VU2;
- ALIVE.

Esse comportamento demonstra que a interface recupera automaticamente seu estado operacional após a reconexão. :chatgpt-content-reference{index="11"}

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## Sessão WebSocket

| Item | Valor |
|------|-------|
| Mensagens totais | 5.018 |
| Recebidas | 3.699 |
| Enviadas | 1.319 |
| Duração aproximada | 80,4 s |

Durante o intervalo coberto pelo PCAP foram observadas:

- 262 respostas HTTP 200;
- 8 respostas HTTP 301;
- 1 resposta HTTP 101 (Upgrade).

O WebSocket permaneceu ativo mesmo após o encerramento da captura PCAP, continuando registrado no HAR. :chatgpt-content-reference{index="12"} :chatgpt-content-reference{index="13"}

---

# Impacto para a API do Audio Copilot

As evidências desta Sprint indicam que a futura API deverá ser capaz de:

- estabelecer automaticamente a conexão HTTP inicial;
- detectar o momento do Upgrade HTTP → WebSocket;
- realizar a sincronização inicial completa da mesa;
- interpretar mensagens SETS e SETD;
- manter a sessão através das mensagens ALIVE;
- processar continuamente mensagens RTA e VU2;
- suportar reconexão automática preservando o estado operacional.

◐ Inferido a partir das evidências coletadas. :chatgpt-content-reference{index="14"}

---

# Conclusões Técnicas

Esta Sprint confirmou que a reconexão da interface web ocorre de forma automática e transparente ao operador.

Foi observado que:

- ✔ a interface é novamente carregada por HTTP;
- ✔ o servidor responde como `rkdmixer`;
- ✔ ocorre Upgrade para WebSocket;
- ✔ o navegador recebe imediatamente o estado completo da mesa;
- ✔ a sincronização continua através de mensagens periódicas;
- ✔ os medidores retornam automaticamente após a reconexão.

Não foram observadas evidências de perda permanente da sessão ou falha do mecanismo de sincronização durante a captura analisada. :chatgpt-content-reference{index="15"}

---

# Pendências para Próximas Sprints

Permaneceram sem resposta nesta Sprint:

- comportamento detalhado das mensagens SETD;
- estrutura individual de cada parâmetro de canal;
- codificação dos comandos enviados pelo navegador;
- mecanismo interno de autenticação da sessão;
- funcionamento do heartbeat em nível de protocolo;
- causa da associação entre `www.msftconnecttest.com` e o servidor local `rkdmixer`;
- estratégia utilizada pelo servidor para reconciliação de estado entre múltiplos clientes.

Esses itens deverão ser investigados nas próximas Sprints da Fase 9. :chatgpt-content-reference{index="16"}
