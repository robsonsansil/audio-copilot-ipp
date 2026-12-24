# Sprint I09 — Compressor (DYN)

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a manipulação dos parâmetros do módulo **DYN / Compressor**.

O objetivo desta Sprint é identificar como os comandos gerados pela interface são transmitidos durante alterações sucessivas dos controles do compressor, correlacionando os eventos observados no vídeo, no PCAP e nas mensagens WebSocket registradas no HAR.

Esta Sprint documenta exclusivamente as evidências presentes nos anexos analisados, não realizando conversão dos valores internos para unidades físicas (dB, ms, etc.) nem interpretando o protocolo além do que pôde ser comprovado.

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

O HAR contém uma sessão WebSocket completa com **10.424 mensagens**, permitindo correlacionar diretamente os controles manipulados na interface com os comandos enviados à mesa.

---

# Cenário de Captura

O experimento consistiu na manipulação contínua dos controles do módulo **Compressor (DYN)** do canal visualmente identificado como **Alexandre**.

Durante toda a captura permaneceram ativos:

- interface web da Ui24;
- sessão WebSocket;
- captura do Wireshark;
- gravação da tela.

Características da captura:

| Item | Valor |
|------|-------:|
| Duração do vídeo | 130,4 s |
| Duração do PCAP | 125,681 s |
| Total de pacotes | 24.412 |
| Mensagens WebSocket (HAR) | 10.424 |

O vídeo possui aproximadamente **4,7 segundos** a mais que o intervalo registrado no PCAP.

---

# Arquitetura Observada

## ✔ Observado durante os testes

A comunicação ocorreu entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

A aplicação estabelece:

- carregamento HTTP da interface;
- abertura de uma sessão WebSocket persistente;
- troca contínua de mensagens de controle.

Foi identificado:

```
http://www.msftconnecttest.com/mixer.html
```

com abertura de:

```
ws://www.msftconnecttest.com/socket.io/1/websocket/...
```

O HAR registra resposta:

```
101 Switching Protocols
```

confirmando o estabelecimento do WebSocket.

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✔ Observado |
| Handshake HTTP 101 | ✔ Observado |
| HTTPS | ✘ Não observado |
| Porta HTTP | ✔ Observada |

O HAR identifica que a sessão WebSocket é iniciada pelo código JavaScript da aplicação, contendo funções como:

- `netStart`
- `netInit`
- `networkTick`
- `updater`

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante a manipulação do compressor foram observados:

- comunicação TCP contínua;
- sessão WebSocket persistente;
- troca constante de mensagens entre navegador e mesa;
- manutenção da conexão durante toda a operação.

O PCAP confirma o transporte TCP correspondente às mensagens registradas no HAR.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

O HAR contém comandos explícitos enviados pela interface durante a movimentação dos controles do compressor.

Foram identificados comandos para:

```text
SETD^i.0.dyn.threshold^...
SETD^i.0.dyn.ratio^...
SETD^i.0.dyn.attack^...
SETD^i.0.dyn.release^...
SETD^i.0.dyn.outgain^...
SETD^i.0.dyn.softknee^...
```

Também foram observadas mensagens de inicialização:

```text
SERIAL
MEDIA_GET_PLISTS
SNAPSHOTLIST^Default
CUELIST^Default
```

Após a inicialização, a mesa envia o estado completo contendo:

- canais;
- EQ;
- dinâmica;
- mute;
- ganho;
- PAN;
- parâmetros do compressor.

---

# Parâmetros Identificados

## ✔ Observado durante os testes

Estado inicial recebido para o compressor:

| Parâmetro | Valor observado |
|-----------|-----------------|
| threshold | 0.875 |
| ratio | 1 |
| attack | 0.34375 |
| release | 0.4887695312 |
| outgain | 0.3334960938 |

## ◐ Inferido a partir das evidências coletadas

Esses valores representam a codificação interna utilizada pela aplicação.

O relatório destaca que **não devem ser interpretados automaticamente como dB, segundos ou qualquer unidade física**, pois a documentação oficial do protocolo não foi utilizada nesta Sprint.

---

# Fluxo de Comunicação

```text
Usuário movimenta controle do Compressor
                │
                ▼
Interface Web
                │
                ▼
Mensagem WebSocket
                │
                ▼
SETD^i.0.dyn.<parâmetro>
                │
                ▼
Soundcraft Ui24
                │
                ▼
Atualização do estado interno
                │
                ▼
Resposta WebSocket
                │
                ▼
Atualização da Interface
```

## ✔ Observado durante os testes

Cada alteração realizada pelo usuário produz mensagens WebSocket contendo explicitamente o parâmetro alterado.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação das alterações.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a manipulação:

- a sessão WebSocket permaneceu ativa;
- os comandos foram enviados continuamente;
- a interface permaneceu sincronizada com a mesa.

Não foram observadas interrupções da sessão principal.

## ◐ Inferido a partir das evidências coletadas

A atualização contínua do estado indica funcionamento em tempo real compatível com uma interface de controle remoto.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A API deverá ser capaz de:

- estabelecer sessão WebSocket persistente;
- interpretar mensagens `SETD`;
- enviar alterações individuais para cada parâmetro do compressor;
- manter sincronização contínua com o estado da mesa.

## ◐ Inferido a partir das evidências coletadas

Os parâmetros do compressor são transmitidos individualmente utilizando uma nomenclatura estruturada (`dyn.threshold`, `dyn.ratio`, `dyn.attack`, etc.), facilitando o mapeamento futuro da API.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- o módulo Compressor utiliza comunicação WebSocket;
- o handshake HTTP 101 foi registrado;
- os parâmetros do compressor são enviados individualmente;
- foi possível identificar mensagens específicas para threshold, ratio, attack, release, outgain e softknee;
- a sessão permaneceu ativa durante toda a manipulação.

## ◐ Inferido a partir das evidências coletadas

- os valores observados representam uma codificação interna da aplicação;
- a atualização do compressor ocorre imediatamente após a alteração dos controles da interface.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- conversão dos valores internos para unidades físicas;
- limites mínimo e máximo de cada parâmetro;
- algoritmo interno de compressão;
- sincronização entre múltiplos clientes;
- comportamento em reconexões;
- autenticação adicional da sessão.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- escala física dos parâmetros do compressor;
- conversão entre valores internos e unidades reais;
- frequência de atualização das mensagens;
- confirmação da aplicação dos parâmetros no DSP interno;
- sincronização entre múltiplos clientes;
- comportamento durante perda e reconexão da sessão WebSocket;
- impacto das alterações do compressor sobre outras interfaces conectadas.
