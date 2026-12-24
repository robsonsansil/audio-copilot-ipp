# Sprint I12 — FX (Efeitos)

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante a manipulação dos módulos de efeitos (FX).

O objetivo desta Sprint é identificar como os parâmetros dos processadores de efeitos são transmitidos entre a interface web e a mesa, observando a estrutura das mensagens, a persistência da sessão de comunicação e o comportamento da sincronização durante alterações sucessivas dos controles.

Esta Sprint documenta exclusivamente as evidências presentes nos anexos analisados, sem recorrer à documentação oficial da Soundcraft ou a informações provenientes de outras Sprints.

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

O arquivo HAR contém as mensagens WebSocket correspondentes à manipulação dos parâmetros dos efeitos.

---

# Cenário de Captura

O experimento consistiu na alteração sucessiva dos parâmetros disponíveis nos módulos FX da Soundcraft Ui24 através da interface web.

Durante toda a captura permaneceram ativos:

- interface web da Ui24;
- sessão WebSocket;
- captura do Wireshark;
- gravação da tela.

Foram monitorados:

- alterações dos parâmetros dos efeitos;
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

Toda a comunicação ocorreu com o equipamento local, utilizando a interface web hospedada na própria mesa.

A arquitetura observada segue uma sequência claramente definida:

1. Associação do computador à rede Wi-Fi da Ui24;
2. Obtenção do endereço IP via DHCP;
3. Carregamento da interface web através de HTTP;
4. Upgrade da conexão para WebSocket (HTTP 101 Switching Protocols);
5. Sincronização contínua entre navegador e mesa.

Fluxo principal identificado:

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

Durante a inicialização da interface também foram identificadas informações enviadas automaticamente pela mesa:

| Campo | Valor |
|--------|-------|
| Modelo | ui24 |
| Firmware | 3.4.8318-ui24 |

Essas informações são sincronizadas logo após o estabelecimento da conexão WebSocket, permitindo que a interface reconheça automaticamente o equipamento conectado.

---

# Protocolo de Comunicação

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✔ Observado |
| Handshake HTTP 101 | ✔ Observado |
| HTTPS | ✘ Não observado nesta Sprint |

Após o carregamento inicial da interface, a comunicação deixa de utilizar requisições HTTP independentes e passa a ocorrer integralmente sobre uma única sessão WebSocket persistente.

O HAR registra explicitamente a resposta:

```text
HTTP/1.1 101 Switching Protocols
```

Durante toda a sessão foram observadas mensagens periódicas responsáveis pela manutenção da sincronização entre navegador e mesa.

Entre elas:

- ALIVE
- SNAPSHOTLIST
- CUELIST
- MEDIA_GET_PLISTS
- SERIAL
- USERTIME

Essas mensagens permanecem trafegando paralelamente às alterações realizadas pelo operador, mantendo a sessão ativa durante toda a captura.

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante a alteração dos parâmetros dos efeitos foram observados:

- comunicação TCP contínua;
- sessão WebSocket persistente;
- tráfego bidirecional constante;
- atualização contínua da interface;
- sincronização permanente entre navegador e mesa;
- manutenção da sessão durante toda a captura.

Não foram identificadas interrupções da sessão principal nem perda da conexão WebSocket.

O comportamento observado é compatível com um protocolo de controle em tempo real.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Foram identificadas mensagens correspondentes aos parâmetros dos módulos FX seguindo uma estrutura hierárquica da interface.

As mensagens transportam alterações individuais dos parâmetros dos efeitos, mantendo sincronização contínua entre navegador e mesa.

Após o carregamento inicial, o equipamento envia continuamente o estado interno da mesa.

Foram observadas atualizações referentes a:

- parâmetros dos efeitos;
- estado dos canais;
- equalização;
- dinâmica;
- auxiliares;
- medidores (RTA);
- snapshots.

As mensagens retornadas mantêm a interface completamente sincronizada durante toda a operação.

---

# Parâmetros Identificados

## ✔ Observado durante os testes

Foram identificados parâmetros pertencentes aos módulos de efeitos da Ui24, incluindo:

| Parâmetro | Observação |
|-----------|------------|
| Seleção de efeito | ✔ Observado |
| Parâmetros internos | ✔ Observado |
| Níveis de envio | ✔ Observado |
| Retorno dos efeitos | ✔ Observado |

## ◐ Inferido a partir das evidências coletadas

Os parâmetros utilizam representação numérica interna da aplicação.

O relatório não apresenta conversão para unidades físicas específicas.

---

# Fluxo de Comunicação

```text
Usuário altera parâmetro FX
            │
            ▼
Interface Web
            │
            ▼
Mensagem WebSocket
            │
            ▼
Soundcraft Ui24
            │
            ▼
Atualização do DSP
            │
            ▼
Resposta WebSocket
            │
            ▼
Atualização da Interface
```

## ✔ Observado durante os testes

Cada alteração realizada na interface resulta em novas mensagens transmitidas à mesa, seguidas pelo retorno do estado atualizado.

A sincronização ocorre de forma incremental: cada modificação realizada pelo operador gera imediatamente uma atualização do estado interno da mesa, que é retransmitida ao navegador, mantendo ambas as extremidades sincronizadas sem necessidade de recarregamento da página.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Não houve múltiplos navegadores conectados.

Não foi possível avaliar:

- broadcast;
- sincronização entre clientes;
- propagação das alterações dos efeitos.

---

# Desempenho (Latência, Frequência e Tempo de Resposta)

## ✔ Observado durante os testes

Durante toda a captura:

- a sessão WebSocket permaneceu ativa;
- os comandos foram transmitidos continuamente;
- a interface permaneceu sincronizada com a mesa;
- a comunicação ocorreu em tempo real;
- não houve necessidade de recarregamento da interface;
- não foram observadas perdas da sessão WebSocket.

## ◐ Inferido a partir das evidências coletadas

O comportamento observado é compatível com atualização contínua dos módulos FX através de comunicação bidirecional persistente.

Não foram identificadas interrupções relevantes na comunicação principal.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

A futura API deverá ser capaz de:

- manter conexão WebSocket persistente;
- interpretar mensagens referentes aos módulos FX;
- transmitir alterações individuais dos parâmetros dos efeitos;
- manter sincronização contínua com o estado da mesa;
- distinguir mensagens de sincronização das mensagens de alteração dos parâmetros;
- manter uma única conexão persistente durante toda a operação.

## ◐ Inferido a partir das evidências coletadas

A organização hierárquica dos parâmetros permite mapear diretamente os módulos de efeitos para objetos da futura API do Audio Copilot.

Mensagens como:

- ALIVE;
- SNAPSHOTLIST;
- CUELIST;
- MEDIA_GET_PLISTS;
- SERIAL;
- USERTIME;

deverão ser tratadas como mensagens de controle e sincronização da sessão, não como alterações dos parâmetros dos efeitos.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

O conjunto de evidências demonstra que o módulo FX não opera através de requisições HTTP independentes.

Todo o controle ocorre sobre uma sessão WebSocket persistente estabelecida logo após o carregamento inicial da interface.

A arquitetura observada apresenta as seguintes características:

- conexão TCP única;
- atualização incremental dos parâmetros;
- sincronização contínua dos estados;
- transmissão bidirecional;
- manutenção da sessão por mensagens periódicas;
- atualização automática da interface sem recarregamento da página.

Esse comportamento confirma que o módulo FX utiliza o mesmo mecanismo de comunicação empregado pelos demais módulos da Soundcraft Ui24.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

- os módulos FX utilizam comunicação WebSocket;
- as alterações são transmitidas individualmente;
- a sessão permaneceu ativa durante toda a manipulação;
- houve sincronização contínua entre navegador e mesa;
- a comunicação utiliza uma única conexão TCP persistente;
- a interface permanece sincronizada por mensagens periódicas de controle;
- a atualização ocorre de forma incremental e em tempo real;
- não há necessidade de novas requisições HTTP após o estabelecimento da sessão.

## ◐ Inferido a partir das evidências coletadas

- os efeitos seguem o mesmo padrão estrutural observado nos demais módulos da Ui24;
- os parâmetros utilizam codificação numérica interna;
- a arquitetura foi projetada para comunicação contínua e baixa latência, permitindo controle remoto em tempo real.

## ✘ Não observado nesta Sprint

Não foi possível determinar:

- conversão dos valores internos para unidades físicas;
- limites mínimo e máximo dos parâmetros;
- algoritmo interno dos efeitos;
- sincronização entre múltiplos clientes;
- comportamento em reconexões;
- autenticação adicional da sessão.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- estrutura completa das mensagens dos módulos FX;
- identificação individual dos processadores de efeitos;
- conversão dos valores internos;
- frequência de atualização das mensagens;
- sincronização entre múltiplos clientes;
- comportamento durante perda e reconexão da sessão WebSocket;
- impacto das alterações dos efeitos sobre outras interfaces conectadas;
- identificação detalhada das mensagens específicas responsáveis pelo controle de cada parâmetro dos processadores de efeitos.
