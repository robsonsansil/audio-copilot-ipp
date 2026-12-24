# Sprint I19 — Medidores em Tempo Real

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento dos medidores em tempo real da interface Web da Soundcraft Ui24 durante operações de áudio, correlacionando os eventos observados no vídeo, no arquivo HAR e na captura PCAPNG.

Esta Sprint tem como objetivo identificar como a interface representa visualmente os níveis de sinal dos canais, como ocorre a atualização contínua dos medidores durante a transmissão dos dados da mesa e como o sistema reage à ocorrência de clipping durante a operação.

Também são analisadas as evidências relacionadas à comunicação TCP/WebSocket, permitindo distinguir os fenômenos pertencentes ao transporte de dados daqueles relacionados ao processamento de áudio da mesa.

Por fim, esta Sprint busca estabelecer as limitações da captura de rede para detecção de clipping, demonstrando quais informações podem ser obtidas diretamente do protocolo de comunicação e quais dependem da observação da interface gráfica.

Esta Sprint foi elaborada exclusivamente a partir das evidências presentes no vídeo, no arquivo HAR, na captura PCAPNG e no relatório de interpretação sincronizada, sem utilizar documentação oficial da Soundcraft nem informações provenientes de outras Sprints.

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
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

A análise foi realizada correlacionando simultaneamente as três fontes principais de evidência (vídeo, HAR e PCAPNG), permitindo relacionar os eventos observados na interface com o tráfego efetivamente transmitido entre o navegador e a Soundcraft Ui24.

O vídeo permitiu identificar o comportamento visual dos medidores, a ocorrência de clipping e as ações executadas pelo operador.

O HAR documentou os carregamentos da interface Web e o estabelecimento da comunicação HTTP/WebSocket.

O PCAPNG registrou toda a comunicação TCP da sessão, possibilitando analisar o comportamento da rede durante a atualização contínua da interface.

---

# Cenário de Captura

O experimento concentrou-se na observação dos medidores em tempo real durante a operação normal da mesa, acompanhando simultaneamente o comportamento da interface Web e o tráfego de rede correspondente.

Durante a captura foram observados os seguintes eventos:

- abertura da interface Web da Ui24;
- carregamento da página do mixer;
- estabelecimento da comunicação TCP e WebSocket;
- atualização contínua dos medidores dos canais;
- movimentação de faders;
- monitoramento visual dos níveis de áudio;
- ocorrência de clipping em um dos canais durante o aumento do nível do sinal;
- continuidade da comunicação de rede durante o evento de clipping;
- encerramento da captura.

Ao longo de toda a sessão, o Wireshark permaneceu monitorando a interface de rede, enquanto o vídeo registrava simultaneamente a operação da interface Web da Ui24.

Essa sincronização permitiu comparar diretamente os eventos observados na interface com o comportamento registrado no tráfego TCP.

---

# Bases Temporais

As três fontes analisadas apresentaram elevada consistência temporal durante toda a captura.

| Fonte | Duração |
|-------|---------:|
| Vídeo | Conforme captura |
| PCAPNG | Conforme captura |
| HAR | Conforme captura |

A análise sincronizada demonstrou elevada correspondência entre os eventos registrados no vídeo e o tráfego observado no PCAPNG.

O HAR documenta os carregamentos da aplicação e o estabelecimento da comunicação Web, enquanto o PCAPNG registra toda a atividade da rede durante a operação.

Essa combinação permitiu correlacionar:

- movimentação dos faders;
- atualização dos medidores;
- ocorrência de clipping;
- comportamento da comunicação TCP;
- atividade contínua da sessão WebSocket.

A utilização conjunta dessas três fontes forneceu elevado grau de confiança para reconstrução cronológica dos eventos observados.

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado que toda a operação ocorreu através da interface Web disponibilizada pela própria Soundcraft Ui24.

O computador acessou a mesa utilizando sua interface HTTP local, estabelecendo posteriormente comunicação persistente através da infraestrutura TCP utilizada pela aplicação Web.

A arquitetura observada durante a captura pode ser representada da seguinte forma:

```text
Computador
Google Chrome
        │
        ▼
HTTP
10.10.1.1/mixer.html
        │
        ▼
Servidor Web da Ui24
        │
        ▼
Sessão TCP Persistente
        │
        ▼
Atualização Contínua da Interface
        │
        ├────────► Medidores (RTA)
        ├────────► Faders
        ├────────► Estado dos Canais
        └────────► Indicação Visual de Clipping
```

Durante toda a captura foi observado que:

- a interface permaneceu continuamente atualizada;
- os medidores responderam em tempo real às variações do sinal;
- os faders refletiram imediatamente as alterações realizadas pelo operador;
- o clipping foi apresentado visualmente pela interface quando ocorreu saturação do sinal;
- a comunicação de rede permaneceu ativa durante toda a operação observada.

As evidências demonstram que a atualização dos medidores e dos controles da interface depende de comunicação contínua entre o navegador e a mesa, enquanto a identificação visual do clipping faz parte do processamento interno da Ui24, sendo apenas representada graficamente na interface Web.

---

# Protocolo de Comunicação

## ✔ Observado durante os testes

A captura demonstra que toda a comunicação entre o navegador e a Soundcraft Ui24 continua sendo realizada através da interface Web hospedada na própria mesa de som.

Durante toda a sessão, a interface permaneceu conectada à Ui24 utilizando comunicação HTTP para carregamento inicial da aplicação e uma sessão WebSocket persistente para atualização contínua do estado do mixer.

O experimento concentrou-se na análise do comportamento dos medidores em tempo real (RTA/Peak Meters), permitindo observar a transmissão contínua dos níveis de áudio enquanto o operador manipulava os canais e provocava variações intencionais do sinal.

Durante toda a captura foram identificados:

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✔ Observado |
| Atualização contínua dos medidores | ✔ Observado |
| Comunicação bidirecional | ✔ Observado |
| HTTPS | ✘ Não observado |

Não foram observadas interrupções da sessão durante o experimento.

---

# Funcionamento dos Medidores (RTA)

## ✔ Observado durante os testes

O principal objetivo desta Sprint foi documentar o comportamento dos medidores de nível apresentados na interface da Ui24.

Durante toda a captura foi observado que os medidores permanecem em atualização praticamente contínua, acompanhando as variações do sinal de áudio recebido pela mesa.

Foram observados:

- atualização praticamente instantânea dos níveis;
- movimentação contínua dos Peak Meters;
- atualização simultânea dos canais ativos;
- sincronização entre o áudio presente na mesa e a representação gráfica exibida no navegador;
- resposta imediata às alterações realizadas pelo operador.

Também foi possível observar situações em que determinados canais atingiram o limite superior da escala dos medidores.

Nesses momentos ocorreu indicação visual de **clipping**, caracterizada pela saturação do medidor no extremo superior da escala, indicando que o nível de áudio ultrapassou a faixa considerada segura para operação.

A indicação de clipping permaneceu sincronizada com o comportamento do sinal recebido pela mesa, demonstrando que a informação é transmitida em tempo real para a interface Web.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Embora esta Sprint tenha como foco principal o comportamento dos medidores em tempo real, as evidências demonstram que a atualização da interface ocorre através da transmissão contínua do estado da mesa utilizando a sessão WebSocket.

Durante a captura foram observados:

- fluxo contínuo de mensagens entre cliente e servidor;
- atualização permanente dos níveis dos canais;
- atualização simultânea de múltiplos medidores;
- sincronização imediata da interface após variações do sinal.

As mensagens transmitidas permitiram que a interface permanecesse continuamente alinhada ao estado interno da mesa, sem necessidade de recarregamento da página.

Também foi observado que a atualização dos medidores ocorre independentemente da movimentação dos controles pelo operador, indicando que a mesa publica continuamente o estado dos níveis de áudio enquanto a sessão permanece ativa.

---

# Fluxo de Comunicação

```text
Sinal de Áudio
        │
        ▼
Pré-amplificador / DSP
        │
        ▼
Processamento Interno da Ui24
        │
        ▼
Atualização dos Medidores
        │
        ▼
Servidor WebSocket
        │
        ▼
Navegador
        │
        ▼
Atualização Visual dos Peak Meters
        │
        ▼
Indicação de Clipping (quando aplicável)
```

## ✔ Observado durante os testes

A sequência observada durante a captura foi consistente durante todo o experimento.

O fluxo funcional identificado foi:

1. entrada do sinal de áudio na mesa;
2. processamento interno pela Ui24;
3. atualização dos níveis internos;
4. transmissão contínua do estado através do WebSocket;
5. atualização imediata dos medidores exibidos na interface;
6. indicação visual de clipping quando o nível ultrapassou o limite da escala.

Não foram observados atrasos perceptíveis entre as alterações do sinal e a atualização dos medidores apresentados no navegador.

---

# Análise do WebSocket

## ✔ Observado durante os testes

As evidências demonstram que a sessão WebSocket permaneceu ativa durante toda a captura.

Enquanto a conexão permaneceu estabelecida foram observados:

- atualização contínua dos medidores;
- sincronização dos níveis em tempo real;
- atualização permanente dos canais ativos;
- resposta imediata às alterações do áudio.

Não foram identificadas reconexões, renegociações da sessão ou interrupções do fluxo de dados durante o experimento.

A atualização dos medidores ocorreu continuamente enquanto havia sinal presente na mesa.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que a Ui24 utiliza um mecanismo de publicação contínua do estado dos medidores através do WebSocket.

Nesse modelo, a mesa permanece responsável por calcular internamente os níveis de áudio e transmitir periodicamente esses valores para todos os clientes conectados.

O navegador atua apenas como cliente de visualização, reconstruindo continuamente a representação gráfica dos medidores com base nos valores recebidos.

Esse comportamento é compatível com um modelo de sincronização centralizada do estado da mesa.

---

# HAR × PCAPNG

## ✔ Observado durante os testes

As duas fontes analisadas apresentaram funções complementares.

O arquivo HAR documentou o carregamento da interface Web e o estabelecimento da sessão WebSocket utilizada durante a captura.

Já o arquivo PCAPNG registrou toda a comunicação de rede correspondente ao funcionamento da aplicação, permitindo observar:

- estabelecimento da conexão TCP;
- manutenção da sessão WebSocket;
- transmissão contínua dos dados;
- comunicação permanente entre navegador e mesa.

A análise conjunta confirma que o comportamento observado na interface é sustentado pela comunicação registrada no tráfego de rede.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- o HAR comprova o estabelecimento da interface Web;
- o PCAPNG documenta o comportamento contínuo da comunicação durante a operação;
- somente a correlação entre vídeo, HAR e PCAPNG permite relacionar a movimentação dos medidores com o tráfego efetivamente produzido pela Ui24.

---

# Cronologia da Captura

## ✔ Observado durante os testes

A sequência cronológica reconstruída foi:

1. abertura da interface Web da Ui24;
2. estabelecimento da sessão WebSocket;
3. carregamento completo do mixer;
4. início da transmissão contínua dos níveis dos canais;
5. atualização permanente dos Peak Meters;
6. variações dos níveis de áudio durante o experimento;
7. ocorrência de momentos de clipping em determinados canais;
8. atualização imediata da indicação visual de saturação;
9. continuidade da transmissão dos níveis em tempo real;
10. encerramento da captura com a sessão permanecendo operacional.

A correlação entre vídeo, HAR e PCAPNG demonstra que os medidores permaneceram sincronizados durante toda a captura, refletindo continuamente o estado interno da Soundcraft Ui24, inclusive nos momentos em que ocorreu indicação de clipping.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

A análise sincronizada entre vídeo, HAR e PCAPNG permitiu documentar o comportamento dos medidores de nível em tempo real da Soundcraft Ui24 durante uma sessão contínua de operação.

Foi possível confirmar que a atualização visual dos medidores ocorre de forma contínua enquanto a sessão WebSocket permanece estabelecida.

Durante a captura foram observadas as seguintes evidências:

- comunicação TCP persistente;
- sessão WebSocket contínua;
- atualização permanente dos Peak Meters;
- sincronização em tempo real entre o sinal de áudio e a interface Web;
- atualização simultânea de múltiplos canais;
- indicação visual de clipping quando determinados canais atingiram o limite superior da escala;
- ausência de recarregamentos da interface durante toda a sessão.

Também foi observado que o comportamento dos medidores permaneceu consistente durante toda a captura, sem interrupções perceptíveis na atualização visual.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

As evidências demonstram que a Ui24 disponibiliza continuamente o estado operacional dos canais enquanto a sessão WebSocket permanece ativa.

Para que o Audio Copilot possa reproduzir o comportamento observado na interface oficial, a futura API deverá ser capaz de:

- manter conexão WebSocket persistente;
- acompanhar continuamente a atualização dos níveis dos canais;
- detectar alterações instantâneas dos medidores;
- identificar situações de clipping;
- atualizar a interface do usuário em tempo real;
- manter sincronização contínua entre múltiplos clientes conectados.

Também será necessário que a API trate os medidores como informações dinâmicas de alta frequência, distintas das configurações estáticas do mixer.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que os medidores não dependem de consultas individuais realizadas pelo navegador.

O comportamento observado indica que a própria Ui24 publica continuamente o estado dos níveis de áudio para os clientes conectados.

Esse modelo reduz a necessidade de requisições periódicas pelo navegador e favorece uma arquitetura baseada em eventos (event-driven).

Da mesma forma, a detecção de clipping poderá ser realizada em tempo real pela API, permitindo o desenvolvimento de funcionalidades automáticas como:

- alertas visuais;
- avisos sonoros;
- registro de ocorrências de clipping;
- geração de estatísticas de operação;
- monitoramento contínuo da qualidade do áudio.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração aproximada da captura | Conforme vídeo analisado |
| Sessões TCP | 1 principal |
| Sessões WebSocket | 1 |
| Reconexões | 0 |
| Atualização contínua dos medidores | ✔ |
| Peak Meters sincronizados | ✔ |
| Atualização em tempo real | ✔ |
| Eventos de clipping observados | ✔ |
| Interrupções da interface | 0 |

---

# Segurança

## ✔ Observado durante os testes

Toda a comunicação permaneceu utilizando a infraestrutura local da Soundcraft Ui24.

Durante a captura não foram observadas conexões HTTPS.

As informações relacionadas ao funcionamento dos medidores trafegaram através da sessão WebSocket mantida entre o navegador e a mesa.

Não foram identificados mecanismos adicionais de criptografia específicos para os dados de monitoramento em tempo real.

---

## ◐ Inferido a partir das evidências coletadas

Como a atualização dos medidores depende da comunicação contínua entre cliente e servidor, qualquer interrupção da sessão poderá interromper imediatamente a atualização visual da interface.

As evidências também indicam que dispositivos conectados ao mesmo segmento de rede podem capturar esse tráfego caso possuam acesso à infraestrutura utilizada pela mesa.

Recomenda-se:

- restringir o acesso à rede da Ui24;
- utilizar redes dedicadas para operação da mesa;
- evitar compartilhamento de capturas contendo dados operacionais;
- manter o firmware atualizado sempre que novas versões forem disponibilizadas.

---

# Grau de Confiança

| Evidência | Grau |
|-----------|------|
| Atualização contínua dos medidores | Muito Alto |
| Sessão WebSocket persistente | Muito Alto |
| Sincronização em tempo real | Muito Alto |
| Correspondência entre áudio e Peak Meters | Muito Alto |
| Indicação visual de clipping | Muito Alto |
| Comunicação contínua entre navegador e mesa | Alto |
| Publicação contínua do estado pela Ui24 | Alto |
| Modelo interno de geração dos medidores | Moderado |

---

# Limitações desta Sprint

Esta Sprint concentrou-se exclusivamente no comportamento dos medidores de nível apresentados na interface Web da Ui24.

Não foram analisados:

- algoritmos internos de cálculo do RTA;
- taxa exata de atualização das mensagens;
- estrutura binária das informações transmitidas;
- processamento interno do DSP;
- comportamento em múltiplos navegadores simultâneos;
- diferenças entre versões de firmware;
- influência da carga de processamento sobre a frequência de atualização.

Também não foram realizadas medições laboratoriais para determinar a latência exata entre o sinal físico de áudio e a atualização visual da interface.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- os medidores permanecem sincronizados continuamente com o estado da mesa;
- a atualização ocorre em tempo real enquanto a sessão WebSocket permanece ativa;
- múltiplos canais podem ser atualizados simultaneamente;
- a interface responde imediatamente às variações do sinal de áudio;
- situações de clipping são apresentadas visualmente no navegador;
- não ocorreram interrupções perceptíveis durante a captura.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que a Soundcraft Ui24 adota um modelo de sincronização contínua dos medidores baseado na transmissão permanente do estado operacional.

Nesse modelo:

- a mesa permanece como autoridade sobre os níveis de áudio;
- o navegador atua apenas como cliente de visualização;
- os valores dos medidores são transmitidos continuamente durante a sessão;
- o clipping é identificado pela própria Ui24 e refletido imediatamente na interface;
- o estado visual é reconstruído continuamente a partir das informações enviadas pela mesa.

Esse comportamento é compatível com arquiteturas orientadas a eventos e favorece a implementação de monitoramento em tempo real por aplicações externas.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- frequência exata de atualização dos medidores;
- formato completo das mensagens responsáveis pelos Peak Meters;
- mecanismo utilizado para sinalização de clipping;
- latência entre o processamento interno e a atualização visual;
- comportamento dos medidores com múltiplos clientes simultâneos;
- sincronização dos medidores após reconexão da sessão;
- monitoramento em tempo real de Auxiliares, Matrix e Main LR;
- integração do monitoramento contínuo com os módulos inteligentes do Audio Copilot.
