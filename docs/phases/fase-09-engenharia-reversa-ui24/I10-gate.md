# Sprint I10 — Gate

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a manipulação dos parâmetros do módulo **Gate**.

O objetivo desta Sprint é identificar como os comandos referentes ao Gate são transmitidos pela interface web, quais parâmetros são alterados durante a operação, como ocorre a atualização do estado da mesa e qual o comportamento da sessão de comunicação durante a manipulação contínua dos controles.

Esta Sprint limita-se exclusivamente às evidências presentes nos anexos analisados, sem utilizar documentação oficial da Soundcraft ou informações provenientes de outras Sprints.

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

O arquivo HAR contém a sessão completa da interface web, incluindo as mensagens WebSocket trocadas durante a manipulação dos controles do Gate.

---

# Cenário de Captura

O experimento consistiu na alteração sucessiva dos controles do módulo **Gate** de um canal da mesa através da interface web.

Durante toda a captura permaneceram ativos:

- interface web da Ui24;
- sessão WebSocket;
- captura do Wireshark;
- gravação da tela.

Foram monitorados:

- alterações dos controles do Gate;
- mensagens WebSocket;
- continuidade da sessão TCP;
- sincronização da interface.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um fluxo persistente entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Toda a comunicação ocorreu com o equipamento local utilizando a rede Wi-Fi da Soundcraft Ui24.

A sequência observada durante a captura foi:

1. Associação do computador à rede Wi-Fi da Ui24;
2. Obtenção de endereço IP via DHCP;
3. Carregamento da interface Web através de HTTP;
4. Estabelecimento da sessão WebSocket (HTTP 101 Switching Protocols);
5. Sincronização contínua do módulo Gate.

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
TCP Porta 80
      │
      ▼
WebSocket Persistente
```

A comunicação ocorreu através da interface web hospedada no próprio equipamento.

Foi observado:

- carregamento HTTP da interface;
- estabelecimento de sessão WebSocket persistente;
- comunicação bidirecional contínua entre navegador e mesa.

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✔ Observado |
| Handshake HTTP 101 | ✔ Observado |
| HTTPS | ✘ Não observado nesta Sprint |

O HAR registra o estabelecimento da sessão WebSocket após o carregamento inicial da interface.

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante a manipulação do Gate foram observados:

- comunicação TCP contínua;
- sessão WebSocket persistente;
- tráfego bidirecional durante toda a operação;
- atualização contínua da interface.

Não foram observadas interrupções da conexão principal.

Além das alterações realizadas pelo operador, o Wireshark mostrou:

- comunicação TCP bidirecional contínua;
- sessão WebSocket persistente;
- atualização incremental do estado interno da mesa;
- ausência de perda da sessão principal;
- sincronização permanente entre navegador e DSP.

O comportamento observado caracteriza uma arquitetura de comunicação em tempo real baseada em atualização incremental dos estados da interface.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Foram identificadas mensagens referentes aos parâmetros do Gate utilizando o padrão:

```text
SETD^i.0.gate.<parâmetro>
```

Entre os parâmetros observados encontram-se:

```text
SETD^i.0.gate.threshold
SETD^i.0.gate.depth
SETD^i.0.gate.attack
SETD^i.0.gate.hold
SETD^i.0.gate.release
SETD^i.0.gate.enabled
```

Também foram observadas mensagens periódicas responsáveis pela sincronização do estado interno da mesa.

Entre elas:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS

O equipamento retorna continuamente informações referentes a:

- canais;
- equalização;
- Gate;
- Compressor;
- auxiliares;
- processadores FX;
- medidores (RTA);
- snapshots.

Esse mecanismo garante que toda alteração realizada em um parâmetro do Gate seja refletida imediatamente na interface Web.

A coexistência entre mensagens de sincronização periódica e mensagens de alteração dos parâmetros indica que o protocolo diferencia claramente comandos de controle das mensagens responsáveis por manter o estado global da interface atualizado.

Também foram observadas mensagens de sincronização inicial contendo o estado completo do canal.

---

# Parâmetros Identificados

## ✔ Observado durante os testes

Foram identificados parâmetros referentes ao módulo Gate:

| Parâmetro | Observação |
|-----------|------------|
| threshold | ✔ Observado |
| depth | ✔ Observado |
| attack | ✔ Observado |
| hold | ✔ Observado |
| release | ✔ Observado |
| enabled | ✔ Observado |

## ◐ Inferido a partir das evidências coletadas

Os valores transmitidos utilizam representação numérica interna da aplicação.

O relatório não apresenta conversão para unidades físicas (dB ou milissegundos).

---

# Fluxo de Comunicação

```text
Usuário altera Gate
        │
        ▼
Interface Web
        │
        ▼
Mensagem WebSocket
        │
        ▼
SETD^i.0.gate.<parâmetro>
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

Cada alteração realizada pelo operador gera uma atualização incremental do estado interno da mesa.

O equipamento responde imediatamente através da mesma sessão WebSocket, retornando o novo estado do Gate.

A interface permanece sincronizada durante toda a operação, sem necessidade de novas requisições HTTP ou recarregamento da página.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação das alterações do Gate.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a captura:

- a sessão WebSocket permaneceu ativa;
- a comunicação TCP foi contínua;
- os comandos do Gate foram transmitidos imediatamente;
- navegador e mesa permaneceram sincronizados;
- não houve perda da conexão principal;
- não foi necessário recarregar a interface.

## ◐ Inferido a partir das evidências coletadas

O comportamento observado é compatível com um modelo de sincronização contínua em tempo real, utilizando uma única sessão WebSocket para todas as alterações do módulo Gate.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá:

- manter conexão WebSocket persistente;
- interpretar mensagens `SETD`;
- transmitir alterações individuais para cada parâmetro do Gate;
- manter sincronização contínua com o estado da mesa.

Além da interpretação das mensagens específicas do Gate, a futura API deverá distinguir mensagens de sincronização das mensagens de alteração dos parâmetros.

Mensagens como:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS
- SERIAL
- USERTIME

devem ser tratadas como mensagens de manutenção da sessão e sincronização da interface, não como comandos referentes ao processamento do Gate.

## ◐ Inferido a partir das evidências coletadas

A organização hierárquica dos parâmetros (`gate.threshold`, `gate.attack`, etc.) favorece o mapeamento direto para objetos da API.

---

# Arquitetura do Protocolo

## ✔ Observado durante os testes

As evidências obtidas no PCAP e no HAR indicam que o módulo Gate utiliza um modelo baseado em sincronização contínua de estado.

Nesse modelo:

- a interface Web atua como cliente;
- a Ui24 mantém o estado centralizado do mixer;
- as alterações realizadas pelo operador são transmitidas incrementalmente;
- a mesa retorna continuamente o estado atualizado dos parâmetros do Gate;
- mensagens periódicas mantêm a sincronização da sessão mesmo quando não há interação do usuário.

Esse comportamento elimina a necessidade de consultas periódicas via HTTP e reduz significativamente a latência percebida pelo operador.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

O conjunto de evidências demonstra que o módulo Gate utiliza a mesma arquitetura de comunicação observada nos demais módulos da Ui24.

Foram identificadas as seguintes características:

- conexão TCP persistente;
- sessão WebSocket única;
- transmissão bidirecional;
- atualização incremental dos parâmetros;
- sincronização contínua do estado da mesa;
- atualização automática da interface sem recarregamento da página.

Essas evidências indicam que o Gate não utiliza um protocolo independente, mas compartilha a mesma infraestrutura de comunicação utilizada pelos canais, equalização, dinâmica, auxiliares e processadores FX.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- o módulo Gate utiliza comunicação WebSocket;
- a comunicação ocorre sobre uma única conexão TCP persistente;
- os parâmetros do Gate são transmitidos individualmente;
- a sessão permaneceu ativa durante toda a manipulação;
- houve sincronização contínua entre navegador e mesa;
- a interface permaneceu atualizada em tempo real;
- mensagens periódicas de manutenção mantiveram a sessão sincronizada;
- não houve necessidade de novas requisições HTTP após o estabelecimento da conexão WebSocket.

## ◐ Inferido a partir das evidências coletadas

- o módulo Gate segue a mesma arquitetura utilizada pelos demais módulos da Ui24;
- os parâmetros utilizam codificação numérica interna;
- a arquitetura foi projetada para comunicação contínua de baixa latência, adequada ao controle remoto em tempo real.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- conversão dos valores internos para unidades físicas;
- limites mínimo e máximo dos parâmetros;
- algoritmo interno do Gate;
- sincronização entre múltiplos clientes;
- comportamento em reconexões;
- autenticação adicional da sessão.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- escala física dos parâmetros do Gate;
- conversão entre valores internos e unidades reais;
- frequência de atualização das mensagens;
- confirmação da aplicação dos parâmetros no DSP;
- sincronização entre múltiplos clientes;
- comportamento durante perda e reconexão da sessão WebSocket;
- impacto das alterações do Gate sobre outros navegadores conectados.
