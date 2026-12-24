# Sprint I16 — Configurações Gerais

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da comunicação entre a interface web da Soundcraft Ui24 e a mesa de som durante o acesso às configurações gerais do equipamento.

O objetivo desta Sprint é identificar o funcionamento da navegação pelas áreas administrativas da interface, os mecanismos de autenticação, o comportamento da sessão WebSocket e as mensagens observadas durante o acesso às páginas de configuração.

Esta Sprint limita-se exclusivamente às evidências presentes nos anexos analisados, sem utilizar documentação oficial da Soundcraft nem informações provenientes de outras Sprints.

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark
- OBS Studio

## Arquivos analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| captura.pcapng | ✔ Utilizado |
| HAR | ✘ Não fornecido |
| Relatório de interpretação sincronizada | ✔ Utilizado |

O relatório consolidado correlaciona os eventos observados simultaneamente no vídeo e no PCAPNG, permitindo sincronizar as ações do operador com os eventos efetivamente registrados na rede.

---

# Cenário de Captura

Durante a captura o operador realizou uma sessão de diagnóstico da interface administrativa da Soundcraft Ui24.

Foram observadas as seguintes ações:

- abertura da interface Web;
- consulta das configurações de rede;
- tentativa de acesso à área protegida;
- duas tentativas de autenticação;
- retorno à interface principal;
- navegação pelas áreas Access, Shows, Settings, Utility, Patching e About;
- encerramento da captura.

Todo o processo foi registrado simultaneamente pelo vídeo e pelo Wireshark.

---

# Bases Temporais da Captura

As duas fontes analisadas apresentam elevada coerência temporal.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 117,967 s |
| PCAPNG | 107,780 s |
| HAR | Não disponível |

O vídeo possui duração aproximadamente 10 segundos superior à janela capturada pelo PCAPNG.

Essa diferença não compromete a correlação entre os eventos observados, sendo suficiente para sincronizar as ações do operador com os pacotes registrados na rede.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um fluxo persistente entre:

| Origem | Destino |
|---------|----------|
| 10.10.1.106 | 10.10.1.1 |

Toda a comunicação ocorreu utilizando a interface HTTP local da Soundcraft Ui24.

Durante a captura foi observado que o servidor HTTP identifica-se como:

```text
Server: rkdmixer
```

A sequência observada foi:

1. abertura da interface Web;
2. carregamento de `/mixer.html`;
3. download dos recursos da aplicação;
4. estabelecimento da primeira sessão WebSocket;
5. tentativa de acesso à página administrativa;
6. falha de autenticação;
7. retorno à interface principal;
8. estabelecimento de uma nova sessão WebSocket.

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
HTTP (porta 80)
        │
        ▼
HTTP Basic Authentication
        │
        ▼
Upgrade HTTP 101
        │
        ▼
WebSocket Persistente
```

---

# Protocolo de Comunicação

## ✔ Observado durante os testes

Durante a captura foram observados:

- HTTP;
- TCP;
- WebSocket;
- HTTP Basic Authentication;
- HTTP 101 Switching Protocols;
- HTTP 401 Authorization Required.

Não foi observado HTTPS.

---

# Capturas Realizadas (Wireshark)

## ✔ Observado durante os testes

Durante toda a captura foram identificados:

- comunicação TCP contínua;
- duas sessões WebSocket;
- duas respostas HTTP 401;
- respostas HTTP 200;
- respostas HTTP 301;
- comunicação bidirecional entre navegador e mesa.

---

# Comportamento da Interface

## ✔ Observado durante os testes

A interface permaneceu operacional durante toda a captura.

Foi observado:

- carregamento normal da interface;
- acesso às configurações;
- falha de autenticação na área protegida;
- retorno imediato à interface principal;
- restabelecimento da sessão WebSocket.

Não foram observados travamentos da interface.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Durante a captura foram observados os seguintes códigos HTTP:

- 200 OK
- 301 Moved Permanently
- 101 Switching Protocols
- 401 Authorization Required

Também foi identificado o desafio de autenticação:

```text
WWW-Authenticate: Basic
realm="Soundcraft Ui Config Page"
```

O corpo HTML da resposta continha:

```text
Incorrect password

Please try again
```

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que a área administrativa utiliza autenticação HTTP Basic independente da interface principal do mixer.

A interface operacional permanece acessível mesmo quando a autenticação da área administrativa falha.

---

# Fluxo de Comunicação

```text
Operador
        │
        ▼
Interface Web
        │
        ▼
HTTP
        │
        ▼
Autenticação Basic
        │
        ▼
Resposta 401
        │
        ▼
Retorno à Interface
        │
        ▼
Nova Sessão WebSocket
```

---

# Interpretação Funcional

## ✔ Observado durante os testes

### Network

Foi observada apenas consulta das configurações de rede.

Não foram identificadas alterações persistentes.

### Access

Foi acessada a área de permissões.

Não foram observadas modificações.

### Shows

Foram consultados os Shows existentes.

Foi observado visualmente um item denominado **TESTE**.

Não foi identificada alteração de Shows.

### Settings

Foram consultadas opções gerais da mesa.

Não foi possível confirmar alterações persistentes.

### Utility

Foram observadas funções relacionadas à manutenção da aplicação, importação/exportação de presets e recarregamento da interface.

Nenhuma operação foi confirmada.

### Patching

Foi observada a matriz de roteamento.

Não foram identificadas alterações.

### About

Foi observada a identificação do equipamento.

O vídeo exibe:

- modelo Ui24;
- firmware versão 3.3.8261;
- número de série.

---

# Sincronização entre Clientes

## ✘ Não observado nesta Sprint

Apenas um navegador permaneceu conectado durante toda a captura.

Não foi possível avaliar:

- múltiplos clientes;
- sincronização simultânea;
- broadcast;
- concorrência.

---

# HAR versus PCAPNG

## ✔ Observado durante os testes

Esta Sprint não possui arquivo HAR.

Toda a análise da comunicação foi baseada exclusivamente no PCAPNG.

O PCAP permitiu identificar:

- carregamento da interface;
- estabelecimento das sessões WebSocket;
- autenticação HTTP Basic;
- respostas HTTP 401;
- respostas HTTP 101.

---

# Segurança

## ✔ Observado durante os testes

Toda a comunicação ocorreu utilizando HTTP local, sem criptografia.

Foi observado que:

- a autenticação utiliza HTTP Basic;
- o tráfego permanece em texto claro;
- o PCAP contém informações de configuração da mesa.

## ◐ Inferido a partir das evidências coletadas

Caso uma captura semelhante seja compartilhada, recomenda-se:

- alterar a senha administrativa;
- proteger os arquivos PCAP;
- tratar SSID, firmware e número de série como informações sensíveis;
- utilizar rede isolada para gerenciamento;
- utilizar HTTPS, caso suportado pelo firmware.

---

# Estado da Sessão

## ✔ Observado durante os testes

Durante a captura foram observados:

- primeiro WebSocket;
- tentativa de autenticação;
- retorno à interface;
- segundo WebSocket.

A interface permaneceu operacional durante toda a sessão.

---

# Consistência das Evidências

## ✔ Observado durante os testes

As conclusões desta Sprint foram obtidas pela correlação entre:

- vídeo;
- PCAPNG.

A concordância entre essas duas fontes permitiu confirmar:

- carregamento da interface;
- autenticação HTTP Basic;
- duas respostas HTTP 401;
- duas sessões WebSocket;
- navegação pelas áreas administrativas.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

Foram identificados:

- servidor HTTP rkdmixer;
- autenticação HTTP Basic;
- duas respostas HTTP 401;
- duas respostas HTTP 101;
- comunicação HTTP local;
- WebSocket persistente;
- navegação pelas áreas administrativas.

Também foi observado que a falha de autenticação não impede o funcionamento da interface principal do mixer.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração do vídeo | 117,967 s |
| Duração do PCAP | 107,780 s |
| HAR | Não disponível |
| Respostas HTTP 200 | 271 |
| Respostas HTTP 301 | 9 |
| Respostas HTTP 101 | 2 |
| Respostas HTTP 401 | 2 |
| Respostas HTTP 403 | 0 |
| Sessões WebSocket | 2 |
| HTTPS | ✘ |

---

# Grau de Confiança

## Muito alto

- existência das respostas HTTP 401;
- autenticação HTTP Basic;
- servidor identificado como rkdmixer;
- endereços IP observados;
- estabelecimento de duas sessões WebSocket.

## Alto

- sequência de navegação entre as páginas administrativas;
- correlação entre vídeo e PCAPNG.

## Moderado

- sincronização temporal exata entre alguns eventos do vídeo e os pacotes capturados.

## Não confirmado

- endereço IP 10.10.1.100 mostrado visualmente no vídeo, pois não aparece na captura de rede.

---

# Limitações desta Sprint

Esta Sprint foi executada utilizando apenas um navegador.

Não foram avaliados:

- autenticação bem-sucedida;
- alteração persistente das configurações;
- múltiplos clientes;
- HTTPS;
- diferentes versões de firmware.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- a interface principal utiliza HTTP e WebSocket;
- a página administrativa utiliza autenticação HTTP Basic;
- falhas de autenticação retornam HTTP 401;
- a interface principal permanece funcional após a falha de autenticação;
- uma nova sessão WebSocket é estabelecida após o retorno à interface.

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que a interface administrativa constitui um subsistema independente da interface operacional da mesa.

O comportamento observado sugere que os mecanismos de autenticação protegem apenas determinadas áreas administrativas, preservando o funcionamento normal da interface principal.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- autenticação bem-sucedida;
- estrutura completa das páginas administrativas;
- mensagens WebSocket relacionadas às configurações;
- permissões de acesso;
- alterações persistentes de configuração;
- sincronização das configurações entre múltiplos clientes;
- comportamento após alteração de parâmetros de rede;
- impacto das configurações sobre clientes conectados.
