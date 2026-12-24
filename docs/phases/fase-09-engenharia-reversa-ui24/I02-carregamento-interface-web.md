# Sprint I02 — Carregamento da Interface Web

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da Soundcraft Ui24 durante o carregamento da interface web local, identificando a sequência de eventos desde a abertura do navegador até o estabelecimento da interface operacional da mesa.

Esta Sprint tem como objetivo compreender como a interface HTML5 é disponibilizada pelo equipamento, quais recursos são carregados, como é estabelecida a comunicação persistente com a mesa e quais informações passam a ser sincronizadas em tempo real.

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark
- Ferramenta de exportação HAR (Chrome DevTools)

## Rede

- Wi-Fi da Soundcraft Ui24 (SSID: **Soundcraft UI24_EXT**)

## Arquivos analisados

- captura.mp4
- captura.pcapng
- captura.har

---

# Cenário de Captura

Durante esta Sprint foi realizado o seguinte procedimento:

1. Conexão do computador à rede Wi-Fi da Soundcraft Ui24.
2. Abertura do navegador Google Chrome.
3. Acesso à interface web da mesa.
4. Carregamento completo da interface gráfica.
5. Permanência da interface aberta durante aproximadamente 70 segundos para captura da comunicação contínua.

Toda a captura foi realizada sem alteração intencional de parâmetros da mesa.

---

# Arquitetura Observada

A sequência observada durante os testes foi:

```text
Computador
      │
      ▼
Wi-Fi Soundcraft UI24_EXT
      │
      ▼
10.10.1.1
Servidor HTTP
      │
      ▼
Carregamento da Interface HTML5
      │
      ▼
Upgrade HTTP
(WebSocket)
      │
      ▼
Comunicação bidirecional em tempo real
```

### Resultado

| Item | Resultado | Evidência |
|------|-----------|-----------|
| Interface Web servida localmente | ✔ Observado durante os testes | HTTP 200 |
| Comunicação em tempo real | ✔ Observado durante os testes | WebSocket |
| Comunicação local | ✔ Observado durante os testes | 10.10.1.1 |
| Necessidade de Internet | ✘ Não observada | Interface carregada integralmente pela rede local |

---

# Protocolo de Comunicação

## HTTP

✔ Observado durante os testes.

O navegador realizou diversas requisições HTTP para:

```
10.10.1.1:80
```

Foram observadas respostas HTTP 200 OK contendo recursos da interface.

Entre os recursos identificados encontram-se:

- páginas HTML;
- imagens;
- ícones da interface;
- recursos gráficos utilizados pela aplicação.

---

## WebSocket

✔ Observado durante os testes.

Após o carregamento inicial da interface foi identificado o estabelecimento de uma conexão WebSocket persistente.

Foi registrada resposta:

```
HTTP/1.1 101 Switching Protocols
```

confirmando a migração da conexão HTTP para WebSocket.

---

## Endpoints observados

✔ Observado durante os testes.

Página inicial:

```
http://www.msftconnecttest.com/mixer.html
```

WebSocket:

```
ws://www.msftconnecttest.com/socket.io/1/websocket/...
```

Embora os nomes de domínio façam referência ao serviço de conectividade do Windows, o tráfego observado no PCAP demonstra que o conteúdo foi servido localmente pelo equipamento em:

```
10.10.1.1
```

---

# Capturas Realizadas (Wireshark)

## Estatísticas gerais

| Item | Valor |
|------|-------|
| Duração | 69,139 s |
| Pacotes | 10.939 |
| IPv4 | 10.649 |
| IPv6 | 57 |
| ARP | 233 |
| TCP | 10.160 |
| UDP | 405 |
| ICMP | 65 |
| IGMP | 19 |

---

## Endpoints principais

| Equipamento | Endereço |
|-------------|----------|
| Computador | 10.10.1.106 |
| Ui24 | 10.10.1.1 |

Também foi observado:

```
10.10.1.109
```

associado a tráfego SSDP/Multicast.

---

## Fluxo principal identificado

```
10.10.1.106:63849
        ⇅
10.10.1.1:80
```

Características:

| Item | Valor |
|------|-------|
| Início | ~27,445 s |
| Duração | ~41,694 s |
| Frames | 7.157 |
| Volume | ~1,17 MB |

---

# Estrutura das Mensagens

Após o Upgrade para WebSocket foram observadas mensagens de inicialização e sincronização.

## Mensagens identificadas

✔ Observado durante os testes.

Entre as mensagens capturadas encontram-se:

- USERTIME
- SERIAL
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS
- ALIVE

---

## Dados recebidos da mesa

✔ Observado durante os testes.

Foram recebidas informações referentes a:

- modelo da mesa;
- firmware;
- número de série;
- nomes dos canais;
- estados dos canais;
- mute;
- solo;
- ganho;
- pan;
- faders;
- equalizadores;
- gate;
- dinâmica;
- de-esser;
- auxiliares;
- buses;
- RTA;
- medidores.

---

# Parâmetros Identificados

## Modelo

✔ Observado durante os testes.

```
ui24
```

---

## Firmware

✔ Observado durante os testes.

```
3.4.8318-ui24
```

---

## Número de série

✔ Observado durante os testes.

```
50380031995
```

---

## Estados sincronizados

✔ Observado durante os testes.

Foram identificados parâmetros contendo informações de:

- mute;
- solo;
- ganho;
- pan;
- fader;
- equalização;
- gate;
- dinâmica;
- de-esser;
- auxiliares;
- buses;
- medidores.

A estrutura detalhada de cada parâmetro será documentada nas Sprints específicas correspondentes.

---

# Fluxo de Comunicação

O comportamento observado foi:

```text
Cliente
      │
      ▼
HTTP GET
      │
      ▼
Servidor Web Local
      │
      ▼
Carregamento da Interface HTML5
      │
      ▼
Upgrade HTTP
      │
      ▼
WebSocket
      │
      ▼
Sincronização contínua
      │
      ▼
Atualizações periódicas
```

---

# Sincronização entre Clientes

✔ Observado durante os testes.

Foi identificado que, após o estabelecimento do WebSocket, a interface permanece recebendo atualizações contínuas provenientes da mesa.

Foram observadas:

- mensagens periódicas;
- atualização contínua dos medidores (RTA);
- sincronização constante do estado interno da mesa.

### Broadcast

◐ Inferido a partir das evidências coletadas.

A existência de atualizações contínuas sugere mecanismo de sincronização entre clientes, porém esta Sprint não realizou testes simultâneos com múltiplos navegadores.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## Latência

✘ Não medida nesta Sprint.

---

## Frequência de atualização

✔ Observado durante os testes.

Foram registradas:

- 7.157 mensagens WebSocket durante aproximadamente 41,7 segundos de comunicação.

Isso demonstra atualização contínua da interface.

---

## Tempo de resposta

✔ Observado durante os testes.

O estabelecimento da comunicação ocorreu imediatamente após o carregamento inicial da interface, sem interrupções observadas.

---

## Heartbeat

✔ Observado durante os testes.

Foram identificadas mensagens:

```
ALIVE
```

compatíveis com manutenção da sessão WebSocket.

A periodicidade exata será investigada em Sprint específica.

---

## Reconexão

✘ Não observada nesta Sprint.

---

# Impacto para a API do Audio Copilot

As evidências obtidas nesta Sprint demonstram que a integração com a Ui24 deverá ser baseada em uma sessão WebSocket persistente estabelecida após o carregamento inicial da interface.

A API do Audio Copilot deverá contemplar:

- estabelecimento automático da sessão HTTP inicial;
- realização do Upgrade para WebSocket;
- processamento contínuo das mensagens recebidas;
- sincronização permanente do estado interno da mesa;
- tratamento das mensagens de manutenção da sessão (ALIVE);
- armazenamento do estado recebido para utilização pelos módulos de monitoramento, automação e inteligência artificial.

A análise também demonstra que grande parte do estado operacional da mesa é transmitida automaticamente após a abertura da sessão, reduzindo a necessidade de consultas individuais.

---

# Pendências para Próximas Sprints

Permaneceram sem resposta nesta Sprint:

- estrutura completa das mensagens WebSocket;
- formato individual de cada comando;
- codificação dos parâmetros;
- representação dos valores numéricos;
- identificação completa do handshake WebSocket;
- mecanismo de autenticação;
- comportamento em múltiplos clientes;
- mecanismo de broadcast;
- frequência exata das mensagens ALIVE;
- comportamento em caso de reconexão;
- comandos enviados pelo navegador para alteração de parâmetros;
- estrutura detalhada dos canais, EQ, Gate, Compressor, FX e Auxiliares.

Esses itens serão documentados nas próximas Sprints da Fase 9.

---

# Conclusões Técnicas

Esta Sprint comprovou que a Soundcraft Ui24 disponibiliza uma interface web local servida pelo próprio equipamento através de HTTP na porta 80.

Após o carregamento inicial da interface, é estabelecida uma conexão WebSocket persistente responsável pela sincronização em tempo real entre a mesa e o navegador.

Durante a captura foram observadas mensagens de inicialização, sincronização e manutenção da sessão, bem como o envio do estado completo da mesa, incluindo identificação do modelo, firmware, número de série, parâmetros dos canais e atualização contínua dos medidores.

As evidências obtidas nesta Sprint estabelecem a base para a engenharia reversa do protocolo de comunicação da Ui24, permitindo que as próximas Sprints se concentrem na documentação detalhada de cada funcionalidade operacional da mesa.
