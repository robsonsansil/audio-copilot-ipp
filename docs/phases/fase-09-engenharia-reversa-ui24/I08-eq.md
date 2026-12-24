# Sprint I08 — Equalização (EQ)

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a manipulação dos pontos de equalização (EQ) de um canal.

O objetivo desta Sprint é verificar como o tráfego de rede se comporta durante alterações sucessivas dos parâmetros de equalização, identificando padrões de comunicação, persistência das conexões TCP, fluxo de atualização de estado e possíveis indícios de retransmissões ou perda de sincronização.

Esta Sprint limita-se exclusivamente às evidências presentes nos anexos analisados, não contemplando a interpretação do protocolo interno da Ui24 nem a decodificação dos valores transmitidos. :chatgpt-content-reference{index="0"}

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark

## Arquivos analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| captura.pcapng | ✔ Utilizado |
| captura.har | ✔ Presente, porém sem entradas |

O arquivo HAR apresentou estrutura válida, porém continha `pages: []` e `entries: []`, não permitindo correlação entre HTTP, WebSocket ou comandos da interface. Toda a análise foi baseada no PCAP e na captura de vídeo. :chatgpt-content-reference{index="1"} :chatgpt-content-reference{index="2"}

---

# Cenário de Captura

O ensaio consistiu na manipulação dos pontos da curva de equalização do canal identificado visualmente como **Alexander**.

Durante toda a captura permaneceram ativos:

- interface web da Ui24;
- captura do Wireshark;
- gravação da tela.

Foram monitorados:

- movimentação dos pontos de EQ;
- atividade TCP;
- continuidade da sessão;
- alertas apresentados pelo Wireshark.

Características da captura:

| Item | Valor |
|------|-------:|
| Duração do vídeo | 241,3 s |
| Duração do PCAP | 240,026 s |
| Total de pacotes | 48.142 |

O vídeo possui aproximadamente 1,27 s a mais que o intervalo efetivamente registrado no PCAP, motivo pelo qual a sincronização temporal deve ser considerada aproximada. :chatgpt-content-reference{index="3"} :chatgpt-content-reference{index="4"}

---

# Arquitetura Observada

## ✔ Observado durante os testes

A comunicação principal ocorreu entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Fluxo predominante:

| Sessão | Pacotes |
|---------|---------:|
| 10.10.1.1:80 → 10.10.1.106:63636 | 27.159 |
| 10.10.1.106:63636 → 10.10.1.1:80 | 18.645 |

Também foram observadas pequenas sessões TCP utilizando a porta 443, porém sem participação relevante na comunicação principal. :chatgpt-content-reference{index="5"}

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| TCP | ✔ Observado |
| HTTP | ◐ Inferido (porta 80 utilizada) |
| WebSocket | ✘ Não observado nesta Sprint |
| HTTPS | ◐ Observadas pequenas sessões TCP |
| Porta 80 | ✔ Observada |
| Porta 443 | ✔ Observada (fluxos secundários) |

Embora existam conexões TCP na porta 443, o relatório conclui que elas não são responsáveis pelo fluxo principal da interface durante o ensaio. :chatgpt-content-reference{index="6"}

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante a manipulação do EQ foram observados:

- comunicação TCP contínua;
- fluxo bidirecional permanente;
- manutenção da sessão durante toda a captura;
- atividade intensa enquanto os pontos de EQ eram movimentados.

Linha temporal resumida:

| Intervalo | Evento |
|-----------|--------|
| 00:00–00:04 | Preparação da captura |
| 00:04–01:14 | Manipulação dos pontos de EQ |
| 01:14–01:16 | Transição para ensaio de PAN |
| Restante | Continuidade da sessão TCP |

Nos primeiros 20 segundos da manipulação do EQ foram registrados:

- 2.448 payloads TCP;
- 328 payloads computador → mesa;
- 2.120 payloads mesa → computador.

O padrão observado demonstra predominância das respostas enviadas pela mesa. :chatgpt-content-reference{index="7"}

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Durante a movimentação dos pontos de equalização:

- o navegador envia comandos compactos para a mesa;
- a mesa responde com atualizações de estado mais volumosas;
- a comunicação permanece contínua enquanto o mouse está em movimento.

## ✘ Não observado nesta Sprint

Não foi possível identificar:

- comandos textuais;
- parâmetros de equalização;
- estrutura do protocolo;
- mensagens WebSocket;
- representação numérica das bandas.

Os payloads observados são binários/serializados e não permitem interpretação direta do significado de cada campo. :chatgpt-content-reference{index="8"} :chatgpt-content-reference{index="9"}

---

# Parâmetros Identificados

## ✔ Observado durante os testes

| Parâmetro | Valor |
|-----------|-------|
| Cliente | 10.10.1.106 |
| Mesa | 10.10.1.1 |
| Porta principal | 80/TCP |

Distribuição de payload:

| Sentido | Valor |
|----------|-------:|
| Mesa → Computador | 27.791 pacotes / 3.682.975 bytes |
| Computador → Mesa | 19.277 pacotes / 265.211 bytes |

Payloads mais frequentes:

**Mesa → Computador**

- 1 byte
- 5 bytes
- 7 bytes
- 581 bytes

**Computador → Mesa**

- 9 bytes
- 45 bytes
- 48 bytes
- 49 bytes
- 50 bytes

O padrão é compatível com comandos pequenos enviados pelo navegador e atualizações de estado mais extensas retornadas pela mesa. :chatgpt-content-reference{index="10"}

---

# Fluxo de Comunicação

```text
Movimentação dos pontos de EQ
            │
            ▼
Interface Web
            │
            ▼
Mensagens TCP
            │
            ▼
10.10.1.1:80
            │
            ▼
Processamento da mesa
            │
            ▼
Atualização contínua da interface
```

## ✔ Observado durante os testes

O comportamento observado foi:

1. O usuário arrasta um ponto de EQ.
2. O navegador envia um ou mais comandos TCP.
3. A mesa processa a alteração.
4. A mesa envia atualizações de estado.
5. A interface atualiza continuamente o controle visual.

Enquanto o mouse permanece em movimento ocorre aumento do tráfego computador → mesa sobre um fluxo contínuo de atualizações provenientes da mesa. :chatgpt-content-reference{index="11"}

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação das alterações de EQ.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

A comunicação permaneceu contínua durante toda a captura.

O vídeo demonstra que:

- a interface permaneceu funcional;
- os controles responderam continuamente;
- não houve perda visual da sessão.

## ◐ Inferido a partir das evidências coletadas

Durante os movimentos mais rápidos surgiram alertas do Wireshark:

- TCP Previous Segment Not Captured;
- TCP Retransmission;
- TCP Out-of-Order.

Esses eventos indicam condições de transporte não ideais, porém não constituem evidência de perda dos comandos de equalização.

A pilha TCP aparenta recuperar automaticamente a comunicação durante a transmissão. :chatgpt-content-reference{index="12"}

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá:

- manter conexões TCP persistentes;
- suportar envio contínuo de comandos durante o arraste dos pontos de EQ;
- processar grande volume de atualizações provenientes da mesa.

## ◐ Inferido a partir das evidências coletadas

A assimetria observada sugere que:

- comandos enviados pelo cliente são compactos;
- a mesa responde com atualizações de estado significativamente maiores.

Esse comportamento deverá ser considerado na implementação do mecanismo de captura e sincronização da API. :chatgpt-content-reference{index="13"}

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- a manipulação do EQ gera comunicação TCP observável;
- existe comunicação bidirecional contínua durante toda a operação;
- a maior parte do tráfego é enviada da mesa para o computador;
- a interface permanece operacional durante toda a captura;
- a sessão principal utiliza a porta 80/TCP.

## ◐ Inferido a partir das evidências coletadas

- os comandos enviados pelo navegador são compactos;
- a mesa devolve atualizações de estado mais volumosas;
- a pilha TCP compensa automaticamente eventuais perdas de transporte.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- estrutura do protocolo interno;
- representação numérica dos parâmetros de EQ;
- identificação individual das bandas;
- frequência exata de atualização;
- mensagens WebSocket;
- handshake;
- heartbeat;
- autenticação;
- broadcast;
- sincronização entre múltiplos clientes;
- comportamento em reconexões.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- decodificação dos comandos de equalização;
- identificação dos parâmetros transmitidos;
- estrutura interna dos payloads;
- representação dos valores de frequência, ganho e Q;
- sincronização entre múltiplos clientes;
- broadcast das alterações;
- protocolo WebSocket;
- comportamento durante reconexões;
- confirmação da correspondência entre comandos enviados e valores internos da Ui24.
