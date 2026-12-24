# Sprint I06 — Gain

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a alteração do ganho (Gain) de um canal.

O objetivo desta Sprint é identificar como a movimentação do controle de ganho é refletida na comunicação entre navegador e equipamento, verificando a estrutura dos comandos transmitidos, o comportamento da sessão WebSocket e a continuidade da sincronização entre cliente e mesa.

Esta Sprint documenta exclusivamente as evidências presentes nos arquivos analisados, sem utilizar conhecimento externo ou inferências não suportadas pelo relatório. :chatgpt-content-reference{index="0"}

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark
- Chrome DevTools

## Arquivos analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| captura.pcapng | ✔ Utilizado |
| captura.har | ✔ Utilizado |

Características da captura:

| Item | Valor |
|------|-------|
| Duração do vídeo | 79,10 s |
| Duração do PCAP | 74,75 s |
| Mensagens WebSocket | 5.814 |

O PCAP inicia aproximadamente 7,9 s após o vídeo. O WebSocket registrado no HAR inicia aproximadamente 23,9 s após o início da gravação. :chatgpt-content-reference{index="1"}

---

# Cenário de Captura

O experimento consistiu na movimentação repetida do controle de **Gain** do canal identificado visualmente como **Canal 7 / VOZ 1**.

Durante a captura foram monitorados:

- carregamento da interface;
- estabelecimento do WebSocket;
- comandos enviados pelo navegador;
- resposta da mesa;
- permanência da sessão durante a alteração do ganho.

Cronologia resumida:

| Tempo | Evento |
|------|--------|
| 00:00 | Interface já aberta mostrando referência ao ganho |
| 00:20 | Recarregamento da interface HTTP |
| 00:24 | Handshake WebSocket |
| 00:38–00:49 | Movimentação contínua do Gain |
| 00:49–01:19 | Sessão permanece ativa |

A cronologia sincronizada demonstra correlação entre vídeo, PCAP e HAR durante toda a operação. :chatgpt-content-reference{index="2"}

---

# Arquitetura Observada

## ✔ Observado durante os testes

Endpoints principais:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Sessões predominantes:

| Sessão | Pacotes |
|---------|---------:|
| 10.10.1.1:80 → 10.10.1.106:53706 | 6.404 |
| 10.10.1.106:53706 → 10.10.1.1:80 | 3.767 |
| 10.10.1.1:80 → 10.10.1.106:63636 | 2.541 |
| 10.10.1.106:63636 → 10.10.1.1:80 | 1.314 |

Toda a comunicação principal ocorreu através da porta TCP 80 entre o navegador e o equipamento local. :chatgpt-content-reference{index="3"}

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| TCP | ✔ Observado |
| HTTP | ✔ Observado |
| WebSocket | ✔ Observado |
| HTTP 101 Switching Protocols | ✔ Observado |
| Porta 80 | ✔ Observada |
| HTTPS | ✘ Não observado |

Durante o carregamento da interface foram identificados:

- 267 requisições HTTP;
- 262 respostas HTTP 200;
- 4 respostas HTTP 301;
- 1 resposta HTTP 101 Switching Protocols.

O servidor identificado foi **rkdmixer**, atendendo requisições com Host **www.msftconnecttest.com**. :chatgpt-content-reference{index="4"}

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Foi identificado:

- carregamento completo da interface;
- estabelecimento do WebSocket;
- tráfego TCP contínuo;
- comunicação bidirecional;
- troca intensa de mensagens de aplicação.

Após o handshake HTTP 101, a sessão passou a transportar grande volume de dados da aplicação. :chatgpt-content-reference{index="5"}

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

A sessão WebSocket inicia com:

```text
1::
```

Em seguida são enviados comandos de inicialização:

```text
USERTIME^...
SERIAL
SNAPSHOTLIST^Default
CUELIST^Default
MEDIA_GET_PLISTS
```

Posteriormente o servidor envia:

- SETS
- SETD
- RTA
- VU2
- ALIVE
- 2::

Durante a movimentação do ganho o navegador transmite comandos como:

```text
3:::SETD^hw.8.gain^0.2661196891440367
3:::SETD^hw.8.gain^0.2330921662082569
3:::SETD^hw.8.gain^0.20006464327247708
...
3:::SETD^hw.8.gain^0
...
3:::SETD^hw.8.gain^0.425688458...
```

Esses comandos aparecem continuamente enquanto o usuário movimenta o controle de ganho. :chatgpt-content-reference{index="6"}

---

# Parâmetros Identificados

## ✔ Observado durante os testes

| Parâmetro | Valor |
|-----------|-------|
| Modelo | Ui24 |
| Canal visual | Canal 7 / VOZ 1 |
| Índice interno observado | i.6 |
| Entrada física utilizada | hw.8 |
| Parâmetro alterado | gain |

Valores observados:

| Valor aproximado |
|------------------|
| 0,266 |
| 0,233 |
| 0,200 |
| 0 |
| 0,426 |

O relatório destaca que o comando efetivamente registrado foi **SETD^hw.8.gain**, independentemente do índice visual apresentado pela interface. :chatgpt-content-reference{index="7"}

---

# Fluxo de Comunicação

```text
Movimentação do Gain
        │
        ▼
Interface Web
        │
        ▼
WebSocket
        │
        ▼
SETD^hw.8.gain^valor
        │
        ▼
Ui24
        │
        ▼
Atualizações SETS / SETD
        │
        ▼
RTA / VU2 / ALIVE
```

## ✔ Observado durante os testes

Durante toda a alteração do ganho:

- o navegador transmitiu comandos sucessivos;
- a mesa respondeu mantendo a sincronização da sessão;
- continuaram sendo recebidas mensagens de medição (RTA/VU2) e manutenção (ALIVE). :chatgpt-content-reference{index="8"}

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação de alterações.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Mensagens WebSocket:

| Item | Valor |
|------|-------:|
| Total | 5.814 |
| Recebidas | 4.131 |
| Enviadas | 1.683 |
| Dados recebidos | ~1,47 MB |
| Dados enviados | ~13,9 kB |
| Duração da sessão | ~90,1 s |

A comunicação permaneceu ativa durante toda a movimentação do ganho. :chatgpt-content-reference{index="9"}

## Integridade TCP

Distribuição das flags:

| Flag | Quantidade |
|------|-----------:|
| PSH/ACK | 12.118 |
| ACK | 5.620 |
| SYN | 443 |
| RST/ACK | 433 |
| FIN/ACK | 21 |
| SYN/ACK | 11 |

Não foram encontradas duplicações exatas de segmentos contendo payload nas principais sessões TCP.

Os avisos apresentados pelo Wireshark foram considerados compatíveis com a segmentação normal das mensagens WebSocket. :chatgpt-content-reference{index="10"}

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá:

- manter uma sessão WebSocket persistente;
- transmitir comandos de alteração de ganho em tempo real;
- processar mensagens SETS e SETD;
- interpretar mensagens de medição (RTA/VU2);
- manter mensagens periódicas ALIVE.

## ◐ Inferido a partir das evidências coletadas

Existe um mapeamento entre:

- índice visual do canal;
- índice lógico;
- entrada física (`hw.8`).

Esse relacionamento deverá ser documentado nas próximas Sprints para permitir a abstração correta da API. :chatgpt-content-reference{index="11"}

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- o carregamento HTTP da interface foi concluído com sucesso;
- o handshake WebSocket foi realizado por HTTP 101;
- a sessão WebSocket permaneceu ativa durante toda a alteração do ganho;
- o navegador enviou comandos sucessivos `SETD^hw.8.gain^valor`;
- o servidor respondeu continuamente com mensagens SETS, SETD, RTA, VU2 e ALIVE;
- não foram identificadas quedas da sessão durante o experimento;
- a alteração do ganho foi comprovada diretamente pelas mensagens registradas no HAR. :chatgpt-content-reference{index="12"}

## ◐ Inferido a partir das evidências coletadas

O mapeamento entre canal visual, índice lógico e entrada física provavelmente é realizado internamente pela aplicação da Ui24.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- algoritmo de conversão entre valor decimal e ganho em dB;
- confirmação acústica da alteração de ganho;
- sincronização entre múltiplos clientes;
- comportamento em caso de reconexão;
- autenticação adicional da sessão.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- conversão entre valores decimais e ganho em dB;
- mapeamento completo entre canais visuais e entradas físicas;
- broadcast das alterações para outros clientes;
- sincronização entre múltiplos navegadores;
- confirmação da resposta enviada pela mesa após cada alteração de ganho;
- comportamento da sessão WebSocket durante perda de comunicação.
