# Sprint I07 — PAN

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a manipulação do controle **PAN** de um canal.

O objetivo desta Sprint é verificar se os movimentos do controle PAN produzem tráfego de rede observável entre o navegador e a mesa, bem como identificar se a mesa devolve atualizações de estado durante a operação.

Esta Sprint documenta exclusivamente as evidências presentes nos anexos analisados, não utilizando conhecimento externo nem inferências não suportadas pelo relatório. :chatgpt-content-reference{index="0"}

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

O arquivo HAR apresentou estrutura válida, porém continha `entries: []`, não fornecendo informações utilizáveis para correlação HTTP ou WebSocket. :chatgpt-content-reference{index="1"}

---

# Cenário de Captura

O experimento consistiu na movimentação do controle **PAN**, deslocando-o sucessivamente para:

- esquerda;
- direita;
- centro;
- repetições da sequência.

Durante toda a captura foram monitorados:

- tráfego TCP;
- comunicação entre navegador e mesa;
- resposta visual da interface;
- continuidade da sessão.

Características da captura:

| Item | Valor |
|------|-------:|
| Total de pacotes | 11.442 |
| Duração do PCAP | 48,397 s |

O início útil da captura ocorre quando o Wireshark já registra a interação entre navegador e equipamento. :chatgpt-content-reference{index="2"}

---

# Arquitetura Observada

## ✔ Observado durante os testes

A comunicação concentrou-se entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Foram identificadas duas sessões TCP principais:

| Sessão |
|---------|
| 10.10.1.106:53706 ↔ 10.10.1.1:80 |
| 10.10.1.106:63636 ↔ 10.10.1.1:80 |

◐ Inferido a partir das evidências coletadas

- 10.10.1.106 corresponde ao computador que executa a interface web.
- 10.10.1.1 corresponde ao equipamento Soundcraft ou ao serviço responsável pelo controle da mesa.

O próprio PCAP não identifica textualmente os dispositivos; essa associação decorre da topologia observada. :chatgpt-content-reference{index="3"}

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| TCP | ✔ Observado |
| HTTP | ◐ Inferido (porta 80 utilizada) |
| WebSocket | ✘ Não observado nesta Sprint |
| HTTPS | ✘ Não observado |
| Porta 80 | ✔ Observada |

O relatório baseia-se exclusivamente na análise do PCAP, uma vez que o HAR não continha informações úteis para reconstrução das mensagens HTTP ou WebSocket. :chatgpt-content-reference{index="4"}

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante toda a movimentação do PAN foi observado:

- comunicação TCP bidirecional contínua;
- manutenção das conexões durante toda a captura;
- atualização permanente da interface.

A sequência temporal observada foi:

| Intervalo | Evento observado |
|-----------|------------------|
| 00:00–00:03 | Preparação da captura |
| 00:03–00:15 | Comunicação contínua entre navegador e mesa |
| 00:15–00:25 | Movimentação do PAN para esquerda, direita e centro |
| 00:25–00:35 | Continuidade dos testes |
| 00:35–00:45 | Sessão permanece responsiva |
| 00:45–fim | Captura encerrada sem perda visual da operação |

Durante toda a sequência a interface permaneceu responsiva. :chatgpt-content-reference{index="5"}

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

O PCAP confirma que:

- o navegador envia mensagens TCP para 10.10.1.1:80;
- a mesa responde utilizando as mesmas sessões TCP;
- há comunicação bidirecional contínua durante toda a movimentação do PAN.

## ✘ Não observado nesta Sprint

Não foi possível identificar:

- comandos HTTP;
- mensagens WebSocket;
- estrutura semântica do protocolo;
- formato dos comandos PAN.

O tráfego observado é composto por payloads binários ou serializados, impossibilitando a identificação direta dos valores transmitidos apenas a partir desta captura. :chatgpt-content-reference{index="6"}

---

# Parâmetros Identificados

## ✔ Observado durante os testes

| Parâmetro | Valor |
|-----------|-------|
| Cliente | 10.10.1.106 |
| Equipamento | 10.10.1.1 |
| Porta principal | 80/TCP |

Volume de comunicação:

| Sentido | Valor |
|----------|-------:|
| Mesa → Computador | 7.115 pacotes TCP / 793.839 bytes |
| Computador → Mesa | 4.100 pacotes TCP / 19.014 bytes |

Também foram observados payloads de:

- 9 bytes;
- 15 bytes;
- 25 bytes;
- 30 bytes;
- 41 bytes;
- 168 bytes;
- 581 bytes.

O padrão indica comandos compactos enviados pelo navegador e respostas mais extensas provenientes da mesa. :chatgpt-content-reference{index="7"}

---

# Fluxo de Comunicação

```text
Movimentação do PAN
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
Resposta contínua da mesa
        │
        ▼
Atualização da interface
```

## ✔ Observado durante os testes

A cadeia observada foi:

1. O usuário movimenta o controle PAN.
2. O navegador envia mensagens TCP para a mesa.
3. A mesa responde pelas mesmas sessões.
4. A interface permanece sincronizada durante toda a operação. :chatgpt-content-reference{index="8"}

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos clientes conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre navegadores;
- propagação de alterações.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a captura:

- a comunicação permaneceu contínua;
- a interface permaneceu responsiva;
- não houve evidência visual de perda de controle.

## ◐ Inferido a partir das evidências coletadas

Embora existam indicadores de retransmissões, ACKs repetidos e reenvios TCP, o relatório conclui que esses eventos não podem ser interpretados automaticamente como falhas do controle PAN.

Também não foi possível medir com precisão:

- latência percebida;
- perda de comandos;
- tempo exato de resposta da mesa. :chatgpt-content-reference{index="9"}

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá:

- manter sessões TCP persistentes;
- suportar envio contínuo de comandos durante o arraste do controle PAN;
- processar respostas contínuas provenientes da mesa.

## ◐ Inferido a partir das evidências coletadas

O protocolo aparentemente utiliza mensagens compactas enviadas pelo cliente e respostas mais extensas contendo atualização de estado.

A API deverá considerar essa assimetria para otimizar processamento e monitoramento da comunicação. :chatgpt-content-reference{index="10"}

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- a movimentação do PAN gera comunicação de rede entre navegador e mesa;
- existe comunicação TCP bidirecional contínua;
- a interface permanece responsiva durante toda a operação;
- o estado da mesa é atualizado continuamente durante os movimentos do PAN;
- a comunicação permaneceu ativa até o encerramento da captura. :chatgpt-content-reference{index="11"}

## ◐ Inferido a partir das evidências coletadas

- o controle PAN é transmitido através de mensagens compactas;
- a mesa devolve atualizações de estado durante toda a interação.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- estrutura interna do protocolo;
- representação numérica dos valores de PAN;
- posições L, C e R no protocolo;
- mensagens WebSocket;
- handshake;
- heartbeat;
- autenticação;
- sincronização entre múltiplos clientes;
- comportamento em reconexões.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- decodificação do protocolo utilizado para o PAN;
- representação dos valores esquerdo, centro e direito;
- estrutura completa das mensagens de controle;
- identificação dos campos correspondentes ao canal e ao valor PAN;
- sincronização entre múltiplos clientes;
- broadcast das alterações;
- comportamento da comunicação durante reconexões;
- confirmação dos comandos enviados pelo navegador.
