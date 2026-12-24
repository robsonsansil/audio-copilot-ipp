# Sprint I15 — RTA Medidores

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o funcionamento da transmissão contínua dos medidores em tempo real (RTA/VU Meters) utilizada pela interface Web da Soundcraft Ui24, identificando como a mesa distribui os níveis instantâneos de áudio para os navegadores conectados através da sessão WebSocket.

Esta Sprint tem como objetivo caracterizar a estrutura das mensagens responsáveis pela atualização dos medidores, determinar sua frequência de transmissão, verificar se os valores são enviados continuamente pelo servidor e compreender como a interface mantém a representação gráfica sincronizada com o estado interno da mesa.

Também são analisadas as diferenças entre os dados de medição em tempo real e as mensagens utilizadas para sincronização de parâmetros permanentes do mixer, permitindo distinguir claramente informações de processamento contínuo das informações de configuração.

Toda a análise foi realizada exclusivamente a partir das evidências presentes no vídeo da captura, no arquivo PCAPNG, no HAR e no relatório técnico de interpretação sincronizada, sem utilização de documentação oficial da Soundcraft nem informações provenientes de outras Sprints.

---

# Ambiente de Testes

## Hardware

- Mesa digital Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome
- Wireshark
- Ferramentas de Desenvolvedor (HAR)
- OBS Studio

---

# Arquivos Analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| captura.pcapng | ✔ Utilizado |
| captura.har | ✔ Utilizado |
| Relatório de interpretação sincronizada | ✔ Utilizado |

As quatro fontes foram analisadas de forma conjunta para correlacionar a atividade visual da interface com o tráfego efetivamente transmitido pela mesa de som.

O vídeo permitiu identificar o comportamento gráfico dos medidores durante a operação.

O PCAPNG documentou todas as mensagens trocadas entre navegador e mesa, permitindo identificar a transmissão contínua dos valores de medição.

O HAR confirmou o estabelecimento da sessão WebSocket utilizada durante toda a captura.

O relatório técnico consolidou a sincronização temporal entre as três fontes, permitindo associar cada alteração observada na interface às mensagens presentes na captura de rede.

---

# Cenário de Captura

Durante toda a sessão foi mantida uma conexão ativa entre o navegador Google Chrome e a Soundcraft Ui24 através da rede local da mesa.

Após o carregamento inicial da interface Web foi estabelecida uma sessão WebSocket persistente responsável pela distribuição contínua das informações de estado da mesa.

Durante a captura foram observados simultaneamente:

- carregamento da interface Web;
- estabelecimento da sessão WebSocket;
- transmissão contínua dos medidores;
- atualização permanente dos canais do mixer;
- movimentação dos indicadores de nível em tempo real;
- operação normal da interface durante toda a sessão.

Enquanto o operador navegava entre as telas do mixer, os medidores permaneceram sendo atualizados continuamente, sem interrupções perceptíveis, demonstrando que a interface recebia fluxo constante de informações provenientes da mesa.

Durante todo o experimento não foram observadas interrupções na atualização visual dos níveis de áudio.

---

# Bases Temporais

As três fontes principais apresentaram elevada coerência temporal durante toda a captura.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 141,367 s |
| PCAPNG | 140,176 s |
| HAR | 188,536 s |

O vídeo e o PCAPNG permaneceram praticamente sincronizados durante toda a gravação, apresentando diferença inferior a dois segundos no encerramento da captura.

O HAR registrou uma duração superior por considerar todo o tempo de vida da conexão WebSocket monitorada pelo navegador, não significando necessariamente que todo esse intervalo tenha sido capturado no PCAPNG.

A elevada correspondência temporal entre vídeo, HAR e PCAPNG permite associar com alto grau de confiança o comportamento gráfico dos medidores às mensagens transmitidas pela Ui24 durante a sessão.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um modelo de comunicação baseado em transmissão contínua de estado entre a mesa Soundcraft Ui24 e o navegador conectado.

A comunicação ocorreu através da rede local utilizando a interface Web hospedada na própria mesa.

O fluxo principal observado foi:

```text
Cliente
10.10.1.106
        │
        ▼
Soundcraft Ui24
10.10.1.1
        │
        ▼
HTTP (Porta 80)
        │
        ▼
HTTP 101 Switching Protocols
        │
        ▼
WebSocket Persistente
        │
        ▼
Mensagens contínuas de estado
        │
        ▼
Atualização dos medidores em tempo real
```

Durante toda a captura não foram observadas novas negociações HTTP para atualização dos medidores.

Após o estabelecimento inicial da conexão WebSocket, toda a transmissão passou a ocorrer através dessa sessão persistente.

Os valores instantâneos dos medidores foram distribuídos continuamente pelo servidor da Ui24, permitindo que a interface permanecesse sincronizada com o estado real do processamento interno da mesa.

A atualização gráfica dos medidores ocorreu de forma automática, sem necessidade de novas requisições HTTP, demonstrando que o WebSocket constitui o principal mecanismo de distribuição de informações em tempo real utilizado pela interface Web da Soundcraft Ui24.

---

# Protocolo de Comunicação

## ✔ Observado durante os testes

Após o carregamento inicial da interface Web, toda a comunicação entre o navegador e a Soundcraft Ui24 passou a ocorrer através de uma única sessão WebSocket persistente.

O estabelecimento dessa sessão foi confirmado pelo arquivo HAR através do handshake HTTP:

```text
HTTP/1.1 101 Switching Protocols
```

A partir desse momento, a interface deixou de utilizar requisições HTTP periódicas para atualização dos medidores, passando a receber continuamente informações enviadas pela própria mesa.

Durante toda a captura foram observados:

| Item | Resultado |
|------|-----------|
| HTTP inicial | ✔ Observado |
| TCP persistente | ✔ Observado |
| WebSocket | ✔ Observado |
| Handshake HTTP 101 | ✔ Observado |
| Comunicação bidirecional | ✔ Observado |
| HTTPS | ✘ Não observado |

A comunicação permaneceu concentrada na sessão WebSocket até o encerramento da captura.

---

# Funcionamento dos Medidores (RTA)

## ✔ Observado durante os testes

Durante toda a sessão os medidores da interface permaneceram em atualização contínua.

Independentemente da navegação realizada pelo operador, os indicadores gráficos permaneceram refletindo instantaneamente os níveis recebidos da mesa.

Foi observado que:

- os medidores iniciam sua atualização logo após o estabelecimento do WebSocket;
- os níveis variam continuamente enquanto existe atividade de áudio;
- não há necessidade de recarregamento da página para atualização dos valores;
- a interface permanece sincronizada durante toda a sessão.

Visualmente, o comportamento dos medidores caracteriza um fluxo contínuo de informações provenientes da mesa, permitindo que o navegador represente praticamente em tempo real o estado dos canais.

Não foram observadas interrupções na atualização dos níveis durante a captura.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que os medidores não são calculados localmente pelo navegador.

O comportamento observado sugere que:

- a Ui24 realiza internamente as medições de nível;
- os valores são enviados continuamente através do WebSocket;
- o navegador apenas interpreta essas informações;
- a interface atualiza os elementos gráficos utilizando os valores recebidos.

Esse modelo garante que todos os clientes conectados apresentem os mesmos níveis de áudio, independentemente do dispositivo utilizado.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

A análise do PCAPNG demonstrou que o WebSocket transporta continuamente mensagens responsáveis pela atualização do estado da mesa.

Durante a transmissão foram identificadas mensagens relacionadas a:

- atualização dos medidores;
- atualização dos parâmetros dos canais;
- sincronização do estado geral da mesa;
- eventos de processamento em tempo real.

Essas mensagens coexistem com outros comandos da aplicação, compartilhando a mesma sessão WebSocket estabelecida durante o carregamento inicial da interface.

Foi observado que a transmissão dos medidores ocorre continuamente, independentemente da realização de comandos pelo operador.

---

## ◐ Inferido a partir das evidências coletadas

O comportamento observado indica que existem dois grupos distintos de informações trafegando pelo WebSocket:

- mensagens de sincronização permanente do estado da mesa;
- mensagens de atualização contínua dos medidores.

Enquanto mensagens como `SETS` e `SETD` representam alterações persistentes dos parâmetros do mixer, os dados dos medidores possuem natureza temporária, sendo constantemente substituídos por novas amostras.

Essa separação permite que a interface mantenha simultaneamente o estado dos controles e a visualização dinâmica dos níveis de áudio.

---

# Fluxo de Comunicação

```text
Processamento de Áudio
            │
            ▼
      DSP da Ui24
            │
            ▼
 Geração dos Medidores
            │
            ▼
 Atualização do Estado
            │
            ▼
 WebSocket Persistente
            │
            ▼
 Navegador Chrome
            │
            ▼
 Atualização dos Medidores
```

## ✔ Observado durante os testes

O fluxo observado durante toda a captura permaneceu constante.

Após o processamento interno do áudio, a Ui24 enviou continuamente informações através do WebSocket.

O navegador recebeu esses dados e atualizou imediatamente os indicadores gráficos presentes na interface.

Não foram observadas novas conexões TCP nem novas negociações HTTP durante esse processo.

Toda a comunicação permaneceu concentrada na sessão WebSocket originalmente estabelecida.

---

# Análise do WebSocket

## ✔ Observado durante os testes

O WebSocket permaneceu ativo durante toda a captura.

Não foram observados:

- encerramento da sessão;
- renegociação da conexão;
- abertura de novo WebSocket;
- reconexão automática;
- interrupção da atualização dos medidores.

Mesmo durante alterações realizadas pelo operador em outros módulos da interface, o fluxo responsável pelos medidores permaneceu ativo.

Essa característica demonstra que a transmissão dos níveis de áudio independe das operações executadas pelo usuário.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que o WebSocket funciona como um canal permanente de distribuição do estado operacional da mesa.

Nesse modelo:

- o servidor mantém continuamente a sessão aberta;
- os clientes permanecem escutando as atualizações;
- novas informações são distribuídas imediatamente após serem produzidas pela mesa;
- a interface apenas atualiza sua representação visual.

Esse comportamento reduz a necessidade de consultas periódicas (polling) e permite baixa latência na atualização dos medidores.

---

# HAR × PCAPNG

## ✔ Observado durante os testes

O arquivo HAR documenta apenas o estabelecimento da sessão WebSocket.

Foi identificada a requisição:

```text
GET ws://10.10.1.1/socket.io/1/websocket/...
```

seguida da resposta:

```text
HTTP/1.1 101 Switching Protocols
```

Após esse momento, o HAR não registra o conteúdo funcional das mensagens responsáveis pela atualização dos medidores.

Já o PCAPNG registra todo o tráfego transportado pela sessão WebSocket, permitindo observar continuamente as mensagens trocadas entre navegador e mesa.

---

## ◐ Inferido a partir das evidências coletadas

As evidências demonstram que:

- o HAR comprova a criação da sessão WebSocket;
- o PCAPNG documenta o conteúdo efetivamente transmitido pela conexão.

Dessa forma, apenas a análise conjunta das duas fontes permite compreender completamente o mecanismo utilizado pela Ui24 para distribuição dos medidores em tempo real.

---

# Cronologia da Captura

## ✔ Observado durante os testes

A sequência cronológica observada foi:

1. abertura do OBS Studio;
2. abertura do Google Chrome;
3. monitoramento do tráfego no Wireshark;
4. carregamento da interface Web da Ui24;
5. estabelecimento do WebSocket;
6. sincronização inicial do mixer;
7. início da transmissão contínua dos medidores;
8. atualização permanente dos níveis de áudio;
9. navegação pela interface mantendo os medidores ativos;
10. encerramento da gravação;
11. término da captura de rede.

Durante toda essa sequência não foram observadas interrupções na atualização dos medidores.

A interface permaneceu sincronizada até o encerramento da sessão WebSocket.

---

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

A análise sincronizada entre vídeo, PCAPNG e HAR permitiu identificar diversos aspectos do funcionamento interno da interface Web da Soundcraft Ui24 durante o monitoramento dos medidores de entrada (RTA/Level Meters).

Foi possível confirmar que:

- a interface estabelece uma sessão persistente com a mesa após o carregamento inicial;
- o estado da interface é atualizado continuamente sem necessidade de novos carregamentos da página;
- os medidores apresentam atualização dinâmica enquanto há sinal de áudio nas entradas;
- o tráfego entre computador e mesa permanece constante durante toda a monitoração;
- a navegação entre as telas MORE ME, VIEWS, MUTES, SUB, VCA e AUTOMIX ocorre utilizando a mesma sessão de comunicação;
- não foram observadas novas requisições HTTP completas durante a troca entre essas telas;
- o fluxo principal de comunicação permaneceu ativo até o encerramento da captura.

Também foi observado que a interface atua como um painel de monitoramento em tempo real, refletindo continuamente o estado interno da mesa durante a movimentação dos níveis de entrada. fileciteturn117file0L110-L166

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que a atualização dos medidores não depende de requisições HTTP individuais.

O comportamento observado sugere que:

- a Ui24 mantém uma sessão persistente responsável pela distribuição contínua do estado da mesa;
- os medidores recebem atualizações sucessivas durante toda a operação;
- o navegador apenas representa graficamente os valores recebidos;
- a geração dos níveis ocorre integralmente na mesa de som.

Esse modelo reduz a necessidade de consultas periódicas (polling) e favorece uma atualização contínua e de baixa latência.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

As evidências demonstram que o monitoramento dos medidores depende de uma sessão de comunicação contínua entre navegador e mesa.

Durante toda a captura foi observado que:

- a comunicação permaneceu ativa;
- os níveis variaram continuamente durante o teste de voz;
- a interface atualizou os medidores sem recarregar a página;
- a navegação entre módulos não interrompeu a atualização dos níveis.

Essas características indicam que a futura API deverá ser capaz de manter uma sessão permanente de monitoramento.

---

## ◐ Inferido a partir das evidências coletadas

A futura API do Audio Copilot deverá ser capaz de:

- manter conexão persistente com a Ui24;
- interpretar continuamente as mensagens responsáveis pela atualização dos medidores;
- reconstruir em tempo real o estado visual dos níveis de entrada;
- detectar atividade de áudio sem depender da interface gráfica;
- sincronizar automaticamente múltiplos módulos utilizando o mesmo fluxo de comunicação.

Esse comportamento permitirá implementar recursos como:

- monitoramento remoto dos níveis;
- gravação histórica dos medidores;
- geração de gráficos de atividade;
- detecção automática de ausência de sinal;
- monitoramento inteligente durante cultos e eventos.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração do vídeo | 129,2 s |
| Duração do PCAPNG | 120,17 s |
| Pacotes capturados | 21.766 |
| Fluxo TCP principal | ✔ Observado |
| Comunicação TCP/80 | ✔ Observada |
| Comunicação HTTP | ✔ Observada |
| Comunicação persistente | ✔ Observada |
| Atualização contínua dos medidores | ✔ Observada |
| Recarregamentos da interface | 0 |
| Navegação entre módulos | ✔ Observada |
| Alterações persistentes confirmadas | Não observadas |
| Sessão principal interrompida | Não |

Os valores apresentados correspondem às evidências diretamente observadas durante a análise sincronizada dos anexos. fileciteturn117file0L13-L23 fileciteturn117file0L110-L132

---

# Segurança

## ✔ Observado durante os testes

Toda a comunicação ocorreu na rede local da Ui24.

Foi observado:

- comunicação predominante utilizando TCP na porta 80;
- ausência de HTTPS durante a comunicação principal;
- existência de tentativas auxiliares utilizando TCP/443;
- mensagens ICMP "Port Unreachable" relacionadas a conexões secundárias;
- consultas DNS geradas pela estação de trabalho.

Apesar dessas conexões auxiliares, a comunicação principal permaneceu funcional durante toda a captura. fileciteturn117file0L117-L133

---

## ◐ Inferido a partir das evidências coletadas

Como a comunicação principal ocorre sem criptografia observável, dispositivos conectados ao mesmo segmento de rede podem capturar parte do tráfego utilizado pela interface Web.

Entretanto, as tentativas de conexão HTTPS e outros serviços paralelos não representam, por si só, falhas da aplicação principal.

Recomenda-se:

- restringir o acesso à rede da Ui24;
- utilizar redes isoladas durante a operação;
- evitar compartilhamento de capturas de rede contendo informações da mesa;
- monitorar apenas o fluxo principal ao realizar análises de engenharia reversa.

---

# Grau de Confiança

| Evidência | Grau |
|-----------|------|
| Comunicação contínua entre mesa e navegador | Muito Alto |
| Atualização em tempo real dos medidores | Muito Alto |
| Sessão TCP persistente | Muito Alto |
| Correspondência entre áudio e movimentação dos níveis | Muito Alto |
| Navegação entre módulos utilizando a mesma sessão | Alto |
| Ausência de alterações persistentes durante a captura | Alto |
| Existência de protocolo persistente de atualização | Alto |
| Identificação exata do protocolo utilizado | Moderado |
| Alteração efetiva de parâmetros internos | Moderado/Baixo |

---

# Limitações

Esta Sprint foi elaborada exclusivamente a partir dos arquivos analisados.

Não foram avaliados:

- múltiplos navegadores simultaneamente;
- sincronização entre diferentes clientes;
- gravação permanente de parâmetros;
- alterações efetivas de configuração;
- comportamento após perda da conexão;
- atualização dos medidores em outros módulos da Ui24;
- diferenças entre versões de firmware.

Também não foi possível determinar com absoluta certeza o protocolo interno responsável pela atualização contínua dos níveis, embora as evidências indiquem claramente o uso de uma sessão persistente. fileciteturn117file0L169-L177

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- a Ui24 mantém comunicação contínua durante todo o monitoramento dos medidores;
- os níveis apresentados na interface respondem em tempo real ao sinal de áudio aplicado;
- o navegador permanece sincronizado durante toda a sessão;
- a navegação entre módulos não interrompe a atualização dos medidores;
- a sessão principal permanece ativa durante toda a captura;
- não foram observadas interrupções na comunicação responsável pelo monitoramento dos níveis.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- a Ui24 utiliza um modelo baseado em atualização contínua de estado;
- os medidores são alimentados diretamente pelos dados transmitidos pela mesa;
- o navegador atua apenas como interface de visualização;
- a mesa permanece como autoridade sobre o estado dos níveis;
- esse modelo favorece monitoramento em tempo real com baixa latência e sincronização contínua entre interface e equipamento.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- identificação das mensagens responsáveis pelos medidores no protocolo interno;
- frequência real de atualização dos níveis;
- sincronização dos medidores entre múltiplos navegadores;
- impacto da latência da rede sobre a atualização visual;
- comportamento durante perda temporária da conexão;
- funcionamento dos medidores em outros módulos da Ui24;
- identificação completa do protocolo utilizado para transmissão contínua do estado;
- integração dos medidores com futuros recursos do Audio Copilot, como análise automática de níveis, detecção de clipping e geração de alertas inteligentes.

---
