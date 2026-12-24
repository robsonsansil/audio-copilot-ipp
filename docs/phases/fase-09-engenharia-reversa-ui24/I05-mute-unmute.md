# Sprint I05 — Mute / Unmute

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a alternância do estado **Mute / Unmute** de um canal.

O objetivo desta Sprint é verificar se a alteração visual do estado de mute corresponde a uma comunicação contínua entre navegador e equipamento, identificando evidências de estabilidade da sessão, estrutura do tráfego de rede e possíveis comandos associados à operação.

Esta Sprint documenta exclusivamente as evidências presentes nos arquivos analisados, sem assumir detalhes do protocolo que não possam ser comprovados.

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
| captura.har | ✔ Presente, porém vazio (`entries: []`) |

O HAR encontrava-se estruturalmente válido, porém não continha registros HTTP nem mensagens WebSocket, impossibilitando a inspeção da comunicação da aplicação. :chatgpt-content-reference{index="0"}

---

# Cenário de Captura

O experimento consistiu em alternar repetidamente o estado **Mute / Unmute** do canal **MIC 3**, mantendo a interface da Ui24 aberta durante toda a captura.

A captura foi iniciada após a interface já estar carregada e com a conexão da aplicação aparentemente estabelecida.

Características da captura:

| Item | Valor |
|------|-------|
| Duração do vídeo | 35,87 s |
| Duração do PCAP | 31,21 s |
| Total de pacotes | 6.878 |

O vídeo inicia aproximadamente nove segundos antes do PCAP e termina cerca de 0,6 s antes do encerramento da captura de rede. :chatgpt-content-reference{index="1"}

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificada comunicação persistente entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Foram observadas duas sessões TCP predominantes:

| Sessão | Pacotes |
|---------|---------:|
| 10.10.1.1:80 → 10.10.1.106:53082 | 3.313 |
| 10.10.1.106:53082 → 10.10.1.1:80 | 1.884 |
| 10.10.1.1:80 ↔ 10.10.1.106:63636 | 1.374 |

A comunicação permaneceu ativa durante toda a captura, mesmo durante as alterações sucessivas do estado de mute. :chatgpt-content-reference{index="2"}

## ◐ Inferido a partir das evidências coletadas

A sessão WebSocket já estava estabelecida antes do início do PCAP, pois o vídeo mostra a aba Network/WS do DevTools contendo uma conexão ativa antes do início da captura de rede. :chatgpt-content-reference{index="3"}

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| TCP | ✔ Observado |
| HTTP | ✔ Observado |
| Porta 80 | ✔ Observada |
| WebSocket | ◐ Evidenciado visualmente, porém não registrado no PCAP |
| HTTPS | ✘ Não observado |
| Porta 8443 | ✘ Não observada nesta Sprint |

O vídeo evidencia atividade WebSocket no DevTools, porém essa comunicação não pôde ser analisada diretamente porque a captura foi iniciada após o estabelecimento da conexão e o HAR não continha registros. :chatgpt-content-reference{index="4"}

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante a alternância de Mute / Unmute foram identificados:

- comunicação TCP contínua;
- sessões persistentes;
- tráfego bidirecional constante;
- ausência de interrupção da sessão principal.

Também foram observados:

- pacotes PSH/ACK;
- ACK;
- SYN;
- FIN/ACK;
- RST;
- RST/ACK.

Distribuição das flags TCP:

| Flag | Quantidade |
|------|-----------:|
| PSH/ACK | 4.722 |
| ACK | 1.862 |
| SYN | 84 |
| RST/ACK | 82 |
| FIN/ACK | 4 |
| SYN/ACK | 2 |
| RST | 1 |

:chatgpt-content-reference{index="5"}

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Foram novamente identificados testes automáticos NCSI do Windows.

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
```

O servidor local `rkdmixer` respondeu aos testes automáticos de conectividade do Windows utilizando redirecionamento HTTP 301. :chatgpt-content-reference{index="6"}

## ✘ Não observado nesta Sprint

Não foi possível recuperar:

- mensagens WebSocket;
- comandos MUTE;
- comandos SETD;
- mensagens ALIVE;
- payloads de controle da aplicação.

---

# Parâmetros Identificados

## ✔ Observado durante os testes

| Parâmetro | Valor |
|-----------|-------|
| Cliente | 10.10.1.106 |
| Equipamento | 10.10.1.1 |
| Porta principal | 80/TCP |
| Servidor HTTP | rkdmixer |
| Status HTTP | 301 Moved Permanently |

## ✘ Não observado nesta Sprint

Não foi possível identificar:

- comandos específicos de mute;
- parâmetros internos da Ui24;
- valores binários associados ao estado do canal;
- estrutura dos pacotes de aplicação.

---

# Fluxo de Comunicação

```text
Clique em MUTE
        │
        ▼
Interface Web
        │
        ▼
Sessão TCP Persistente
        │
        ▼
10.10.1.1
        │
        ▼
Atualização visual da Interface
```

## ✔ Observado durante os testes

O vídeo mostra repetidas alterações do botão MUTE entre os estados cinzento e vermelho.

A sessão TCP permaneceu ativa durante toda a interação. :chatgpt-content-reference{index="7"}

## ◐ Inferido a partir das evidências coletadas

A alteração visual é compatível com o envio de comandos à mesa, porém o comando correspondente não pôde ser identificado diretamente nos pacotes capturados. :chatgpt-content-reference{index="8"}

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

A sessão principal permaneceu ativa durante toda a captura.

Não foram identificadas interrupções da comunicação.

Não foram encontradas duplicações exatas de segmentos contendo payload nas sessões analisadas.

Os avisos **"TCP segment of a reassembled PDU"** são compatíveis com segmentação normal de mensagens TCP e não constituem evidência de falha de comunicação. :chatgpt-content-reference{index="9"}

## Retransmissões

Foram observados:

- 82 pacotes RST/ACK;
- 84 pacotes SYN.

Segundo o relatório, esses pacotes estão associados principalmente a tentativas de conexão para portas indisponíveis (como 443) e não representam perda da sessão principal na porta 80. :chatgpt-content-reference{index="10"}

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A API deverá:

- manter conexões TCP persistentes;
- suportar alterações sucessivas de estado sem reinicializar a sessão;
- permanecer operacional durante intenso tráfego bidirecional.

## ◐ Inferido a partir das evidências coletadas

Para correlacionar precisamente um clique com seu comando de aplicação será necessário iniciar a captura antes da abertura da interface, preservando todo o handshake WebSocket e exportando um HAR contendo entradas válidas. :chatgpt-content-reference{index="11"}

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- a comunicação TCP permaneceu estável durante toda a alternância de Mute;
- o equipamento manteve sessões persistentes na porta 80;
- o estado visual do canal foi alterado repetidamente;
- o canal terminou em estado **Mute**;
- não foram identificadas quedas da comunicação principal;
- o servidor `rkdmixer` continuou interceptando os testes NCSI do Windows.

## ◐ Inferido a partir das evidências coletadas

- cada clique provavelmente gerou uma mensagem de aplicação;
- a conexão WebSocket permaneceu ativa durante toda a operação.

Essas conclusões não puderam ser comprovadas diretamente porque a captura iniciou após o estabelecimento da sessão e o HAR encontrava-se vazio. :chatgpt-content-reference{index="12"}

## ✘ Não observado nesta Sprint

Não foi possível confirmar:

- comandos WebSocket de Mute;
- payloads da aplicação;
- estrutura das mensagens;
- handshake;
- heartbeat (Ping/Pong);
- broadcast;
- sincronização entre clientes;
- autenticação;
- tempos individuais de resposta dos comandos.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- estrutura do comando Mute/Unmute;
- representação binária do estado de mute;
- mensagens WebSocket correspondentes aos cliques;
- correlação temporal entre clique e pacote de rede;
- broadcast da alteração para outros clientes;
- sincronização entre múltiplas interfaces;
- heartbeat;
- confirmação da resposta enviada pela mesa após cada alteração de estado.
