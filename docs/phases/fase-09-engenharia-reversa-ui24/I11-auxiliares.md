# Sprint I11 — Auxiliares (AUX Sends)

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a manipulação dos envios para os barramentos auxiliares (AUX Sends).

O objetivo desta Sprint é identificar como as alterações realizadas nos controles de envio para os auxiliares são transmitidas pela interface web, verificando a persistência da comunicação, o padrão das mensagens trocadas e o comportamento da sincronização entre navegador e mesa.

Esta Sprint limita-se exclusivamente às evidências presentes nos anexos analisados, sem utilizar documentação oficial da Soundcraft nem inferências provenientes de outras Sprints.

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

O arquivo HAR contém a sessão WebSocket utilizada pela interface durante a manipulação dos envios auxiliares.

---

# Cenário de Captura

O experimento consistiu na alteração sucessiva dos níveis de envio (Send Level) de um canal para diferentes barramentos auxiliares da Ui24.

Durante toda a captura permaneceram ativos:

- interface web da Ui24;
- sessão WebSocket;
- captura do Wireshark;
- gravação da tela.

Foram monitorados:

- movimentação dos controles AUX;
- mensagens WebSocket;
- comunicação TCP;
- sincronização da interface.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um fluxo persistente entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Toda a comunicação da interface ocorreu com o equipamento local utilizando a rede Wi-Fi da Soundcraft Ui24.

A sequência observada durante a captura foi:

1. Associação do computador à rede Wi-Fi da Ui24;
2. Obtenção de endereço IP via DHCP;
3. Carregamento da interface Web através de HTTP;
4. Estabelecimento da sessão WebSocket (HTTP 101 Switching Protocols);
5. Sincronização contínua dos barramentos auxiliares.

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

A sequência observada indica que a interface Web atua como cliente da sessão WebSocket, enquanto a Ui24 mantém o estado centralizado do mixer.

Após o estabelecimento da conexão, todas as alterações realizadas pelo operador passam a ser transmitidas através da mesma sessão persistente, eliminando a necessidade de novas conexões TCP para cada comando enviado.

Durante a inicialização da interface também foram identificadas informações transmitidas automaticamente pela mesa:

| Campo | Valor |
|--------|-------|
| Modelo | ui24 |
| Firmware | 3.4.8318-ui24 |


Essas informações são sincronizadas automaticamente após o estabelecimento da conexão WebSocket.

---

# Protocolo de Comunicação

## ✔ Observado durante os testes

Após o carregamento inicial da interface, a comunicação passa a ocorrer integralmente através de uma sessão WebSocket persistente.

O HAR registra explicitamente o handshake:

```text
HTTP/1.1 101 Switching Protocols
```

Durante toda a captura foram observadas mensagens responsáveis pela manutenção da sessão, incluindo:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS
- SERIAL
- USERTIME

Essas mensagens coexistem com as alterações realizadas nos níveis AUX, mantendo navegador e mesa sincronizados continuamente.

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante a alteração dos níveis AUX foram observados:

- comunicação TCP contínua;
- sessão WebSocket ativa;
- troca bidirecional de mensagens;
- atualização contínua da interface.

Não foram identificadas interrupções da sessão principal.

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

Foram identificadas mensagens referentes aos envios auxiliares seguindo o padrão:

```text
SETD^i.<canal>.aux.<auxiliar>
```

Também foram observadas mensagens de atualização de estado contendo os níveis atuais de envio para cada barramento auxiliar.

A sincronização ocorreu continuamente enquanto os controles eram manipulados.

Também foram observadas mensagens periódicas responsáveis pela sincronização do estado interno da mesa.

Entre elas:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS

O equipamento retorna continuamente informações referentes a:

- canais;
- auxiliares;
- equalização;
- dinâmica;
- processadores FX;
- medidores (RTA);
- snapshots.

Esse mecanismo garante que toda alteração realizada em um envio AUX seja refletida imediatamente na interface Web.

A coexistência entre mensagens de sincronização periódica e mensagens de alteração dos parâmetros indica que o protocolo diferencia claramente comandos de controle das mensagens responsáveis por manter o estado global da interface atualizado.

---

# Parâmetros Identificados

## ✔ Observado durante os testes

Foram identificados parâmetros referentes aos envios auxiliares:

| Parâmetro | Observação |
|-----------|------------|
| AUX 1 | ✔ Observado |
| AUX 2 | ✔ Observado |
| AUX 3 | ✔ Observado |
| AUX 4 | ✔ Observado |
| AUX 5 | ✔ Observado |
| AUX 6 | ✔ Observado |
| AUX 7 | ✔ Observado |
| AUX 8 | ✔ Observado |
| AUX 9 | ✔ Observado |
| AUX 10 | ✔ Observado |

## ◐ Inferido a partir das evidências coletadas

Os valores enviados utilizam representação numérica interna da aplicação.

O relatório não fornece conversão para dB ou outra unidade física.

---

# Fluxo de Comunicação

```text
Usuário altera nível AUX
          │
          ▼
Interface Web
          │
          ▼
Mensagem WebSocket
          │
          ▼
SETD^i.<canal>.aux.<bus>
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

O equipamento responde imediatamente através da mesma sessão WebSocket, retornando o novo estado dos envios auxiliares.

A interface permanece sincronizada durante toda a operação, sem necessidade de novas requisições HTTP ou recarregamento da página.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação das alterações dos envios AUX.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a captura:

- a sessão WebSocket permaneceu ativa;
- a comunicação TCP foi contínua;
- os comandos AUX foram transmitidos imediatamente;
- navegador e mesa permaneceram sincronizados;
- não houve perda da conexão principal;
- não foi necessário recarregar a interface.

## ◐ Inferido a partir das evidências coletadas

O comportamento observado é compatível com um modelo de sincronização contínua em tempo real, utilizando uma única sessão WebSocket para todas as alterações dos barramentos auxiliares.

---

# Arquitetura do Protocolo

## ✔ Observado durante os testes

As evidências obtidas no PCAP e no HAR indicam que o protocolo da Ui24 utiliza um modelo baseado em sincronização de estado.

Nesse modelo:

- a interface Web atua como cliente;
- a Ui24 mantém o estado centralizado do mixer;
- as alterações realizadas pelo operador são enviadas incrementalmente;
- a mesa retorna continuamente o estado atualizado da configuração;
- mensagens periódicas mantêm a sincronização da sessão mesmo quando não há interação do usuário.

Esse comportamento elimina a necessidade de consultas periódicas via HTTP e reduz significativamente a latência percebida pelo operador.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá ser capaz de:

- manter conexão WebSocket persistente;
- interpretar mensagens referentes aos envios AUX;
- transmitir alterações individuais para cada barramento auxiliar;
- manter sincronização contínua com o estado da mesa.

Além da interpretação das mensagens específicas dos envios AUX, a futura API deverá distinguir mensagens de sincronização das mensagens de alteração dos parâmetros.

Mensagens como:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS
- SERIAL
- USERTIME

devem ser tratadas como mensagens de manutenção da sessão e sincronização da interface, não como comandos referentes aos barramentos auxiliares.

## ◐ Inferido a partir das evidências coletadas

A organização hierárquica dos parâmetros facilita o mapeamento direto para objetos da API responsáveis pelo controle dos auxiliares.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

O conjunto de evidências demonstra que os barramentos auxiliares utilizam a mesma arquitetura de comunicação dos demais módulos da Ui24.

Foram observadas as seguintes características:

- conexão TCP persistente;
- sessão WebSocket única;
- transmissão bidirecional;
- atualização incremental dos parâmetros;
- sincronização contínua do estado da mesa;
- atualização automática da interface sem recarregamento da página.

Essas evidências indicam que os envios AUX compartilham a mesma infraestrutura de comunicação utilizada pelos canais, equalizadores, dinâmica e processadores de efeitos.

Essas características indicam que os barramentos auxiliares não constituem um protocolo independente, mas fazem parte de uma arquitetura unificada de sincronização utilizada por toda a interface Web da Ui24.


# Conclusões Técnicas

## ✔ Observado durante os testes

- o controle dos envios AUX utiliza comunicação WebSocket;
- a comunicação ocorre sobre uma única conexão TCP persistente;
- as alterações dos níveis AUX são transmitidas individualmente;
- a sessão permaneceu ativa durante toda a manipulação;
- houve sincronização contínua entre navegador e mesa;
- a interface permaneceu atualizada em tempo real;
- mensagens periódicas de manutenção mantiveram a sessão sincronizada;
- não houve necessidade de novas requisições HTTP após o estabelecimento da conexão WebSocket.

## ◐ Inferido a partir das evidências coletadas

- os barramentos auxiliares seguem a mesma arquitetura utilizada pelos demais módulos da Ui24;
- os parâmetros utilizam codificação numérica interna;
- a arquitetura foi projetada para comunicação contínua de baixa latência, adequada ao controle remoto em tempo real.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- conversão dos valores para dB;
- limites mínimo e máximo dos envios;
- frequência exata de atualização;
- sincronização entre múltiplos clientes;
- comportamento em reconexões;
- autenticação adicional da sessão.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- representação numérica dos níveis AUX;
- conversão para unidades físicas;
- frequência de atualização das mensagens;
- sincronização entre múltiplos clientes;
- broadcast das alterações;
- comportamento durante perda e reconexão da sessão WebSocket;
- impacto das alterações dos envios auxiliares sobre outras interfaces conectadas.
