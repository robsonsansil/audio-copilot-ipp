# Sprint I04 — Fader do Canal

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a movimentação contínua do fader de um canal.

O objetivo desta Sprint é identificar como o tráfego de rede se comporta durante alterações sucessivas do nível do fader, verificando a estabilidade da comunicação, a persistência das conexões TCP e a existência de evidências de perda de sincronismo, retransmissões ou interrupções durante a operação.

Esta Sprint limita-se às evidências presentes nos anexos analisados, não contemplando a interpretação funcional dos comandos do protocolo da Ui24.

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark
- Ferramentas de Desenvolvedor (DevTools)

## Arquivos analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| captura.pcapng | ✔ Utilizado |
| captura.har | ✔ Presente, porém sem entradas |

O arquivo HAR encontrava-se estruturalmente válido, porém continha `entries: []`, não fornecendo informações utilizáveis para análise da comunicação HTTP ou WebSocket.

---

# Cenário de Captura

O experimento consistiu na movimentação repetida do fader do Canal 2 enquanto a comunicação entre navegador e mesa permanecia ativa.

Durante toda a captura foram monitorados:

- tráfego TCP;
- sessões persistentes;
- comportamento da interface;
- mensagens HTTP;
- alertas apresentados pelo Wireshark.

A captura possui as seguintes características:

| Item | Valor |
|------|-------|
| Duração do vídeo | 94,07 s |
| Duração do PCAP | 89,14 s |
| Total de pacotes | 21.996 |

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um fluxo persistente entre o computador cliente e o equipamento.

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Toda a comunicação relevante observada ocorreu através da porta HTTP (80/TCP).

Foram identificadas duas sessões TCP principais:

| Sessão | Pacotes |
|---------|---------:|
| 10.10.1.1:80 → 10.10.1.106:53082 | 9.696 |
| 10.10.1.106:53082 → 10.10.1.1:80 | 5.970 |
| 10.10.1.1:80 → 10.10.1.106:63636 | 3.077 |
| 10.10.1.106:63636 → 10.10.1.1:80 | 1.570 |

As sessões permaneceram estabelecidas praticamente durante toda a captura, indicando estabilidade da comunicação entre navegador e equipamento.

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✘ Não observado nesta Sprint (HAR vazio) |
| HTTPS | ✘ Não observado |
| Porta 80 | ✔ Observada |
| Porta 8443 | ◐ Visualmente indicada no vídeo, porém não confirmada pelo PCAP |

Embora o vídeo apresente referência visual à porta 8443, não foi identificado tráfego correspondente na captura de rede. O relatório considera como possíveis causas o estabelecimento da conexão antes do início da captura ou diferença entre o estado visual da interface e os pacotes efetivamente registrados.

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante toda a movimentação do fader foram observados:

- comunicação TCP contínua;
- troca bidirecional de dados;
- sessões persistentes;
- manutenção da conexão durante toda a operação.

Também foram identificados:

- pacotes SYN;
- pacotes RST/ACK;
- respostas HTTP 301 emitidas pelo servidor local;
- testes periódicos de conectividade do Windows (NCSI).

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Foram identificadas requisições automáticas do Windows para verificação de conectividade.

### Requisição

```http
GET /connecttest.txt HTTP/1.1
User-Agent: Microsoft NCSI
Host: www.msftconnecttest.com
```

### Resposta

```http
HTTP/1.1 301 Moved Permanently
Location: http://www.msftconnecttest.com/
Server: rkdmixer
Content-Type: text/html
Content-Length: 18
```

As respostas foram emitidas pelo equipamento localizado em `10.10.1.1`, evidenciando que a mesa intercepta os testes automáticos de conectividade realizados pelo Windows.

---

# Parâmetros Identificados

## ✔ Observado durante os testes

| Parâmetro | Valor |
|------------|-------|
| Cliente | 10.10.1.106 |
| Equipamento | 10.10.1.1 |
| Porta principal | 80/TCP |
| Servidor HTTP | rkdmixer |
| Status HTTP | 301 Moved Permanently |

## ✘ Não observado nesta Sprint

Não foi possível identificar:

- comandos específicos do fader;
- mensagens WebSocket;
- parâmetros internos da Ui24;
- valores numéricos do fader;
- estrutura dos pacotes de controle.

A ausência dessas informações decorre do fato de o arquivo HAR não conter registros de comunicação.

---

# Fluxo de Comunicação

```text
Movimentação do Fader
        │
        ▼
Interface Web
        │
        ▼
Sessões TCP Persistentes
        │
        ▼
10.10.1.1 (rkdmixer)
        │
        ▼
Resposta contínua durante toda a captura
```

## ✔ Observado durante os testes

A movimentação do fader ocorreu enquanto a comunicação TCP permaneceu ativa e estável, sem interrupções perceptíveis na sessão principal.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados durante o experimento.

Consequentemente, não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação de alterações;
- atualização simultânea entre diferentes interfaces.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

A comunicação permaneceu ativa durante praticamente toda a captura.

As sessões TCP persistiram aproximadamente entre:

- 18:29:30.868
- 18:31:00.009

Não foram identificadas interrupções da sessão principal.

## Retransmissões

Foram observados:

- 512 pacotes RST/ACK;
- 518 pacotes SYN.

Entretanto, a análise do PCAP não identificou duplicações exatas de segmentos contendo payload nas sessões principais da porta 80, não sendo possível concluir que tenham ocorrido retransmissões relevantes na comunicação do mixer.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá ser capaz de:

- manter conexões TCP persistentes;
- suportar comunicação contínua durante alterações sucessivas do fader;
- conviver com tráfego paralelo gerado pelo sistema operacional.

## ◐ Inferido a partir das evidências coletadas

Os testes automáticos de conectividade do Windows (NCSI) geram tráfego HTTP periódico independente da operação da mesa.

Esse tráfego deverá ser filtrado ou ignorado pelo módulo de captura do Audio Copilot, evitando interpretações incorretas durante a análise do protocolo da Ui24.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- existe comunicação TCP persistente entre cliente e mesa;
- a movimentação do fader ocorreu com a sessão ativa;
- a porta HTTP (80/TCP) permaneceu operacional durante toda a captura;
- o equipamento respondeu aos testes NCSI do Windows utilizando o servidor `rkdmixer`;
- não foram identificadas interrupções da comunicação principal.

## ◐ Inferido a partir das evidências coletadas

- a interface permaneceu operacional durante toda a movimentação contínua do fader;
- os alertas visuais apresentados pelo Wireshark não podem ser atribuídos automaticamente a falhas de comunicação da Ui24.

## ✘ Não observado nesta Sprint

Não foi possível comprovar:

- comandos específicos do protocolo referentes ao fader;
- mensagens WebSocket;
- estrutura dos pacotes de controle;
- confirmação do valor transmitido para a posição do fader;
- broadcast entre clientes;
- sincronização entre múltiplas interfaces;
- handshake;
- heartbeat (Ping/Pong);
- autenticação;
- comportamento em caso de reconexão.

---

# Pendências para Próximas Sprints

Deverão ser investigados nas próximas Sprints:

- estrutura das mensagens responsáveis pela movimentação do fader;
- protocolo WebSocket utilizado pela Ui24;
- representação numérica dos valores do fader;
- frequência de envio das atualizações;
- confirmação dos comandos transmitidos pela interface;
- sincronização entre múltiplos clientes;
- broadcast das alterações;
- impacto da movimentação do fader sobre outros navegadores conectados;
- comportamento do protocolo em situações de reconexão e perda de comunicação.
