# Sprint I17 — Sincronização entre Navegadores

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o mecanismo de sincronização em tempo real utilizado pela interface Web da Soundcraft Ui24 quando múltiplos navegadores permanecem conectados simultaneamente à mesma mesa de som.

Esta Sprint tem como objetivo identificar como a Ui24 propaga alterações de estado entre diferentes clientes Web, analisando a sequência de mensagens transportadas pelo WebSocket e a relação entre os comandos executados por um operador e as atualizações recebidas pelos demais clientes conectados.

Também são estudadas as diferenças entre as mensagens enviadas ao navegador responsável pela operação e aquelas distribuídas aos demais clientes, permitindo compreender a arquitetura de sincronização implementada pela Ui24.

Todas as conclusões desta Sprint foram obtidas exclusivamente a partir da correlação entre vídeo da sessão, captura PCAPNG e arquivo HAR, sem utilização de documentação oficial da Soundcraft ou resultados provenientes de outras Sprints.

---

# Escopo

Esta Sprint concentra-se exclusivamente na sincronização entre dois navegadores Chrome conectados simultaneamente à mesma Soundcraft Ui24.

Foram analisados:

- estabelecimento das conexões TCP;
- criação das sessões WebSocket;
- propagação de alterações entre clientes;
- carregamento de presets de equalização;
- atualização automática da interface;
- diferenças entre mensagens de comando e mensagens de sincronização;
- comportamento observado durante a operação simultânea de dois navegadores.

Não fazem parte desta Sprint:

- engenharia reversa completa do protocolo;
- funcionamento interno dos módulos Gate, Compressor ou Auxiliares;
- múltiplos computadores;
- diferentes versões de firmware.

---

# Ambiente de Testes

## Hardware

- Mesa digital Soundcraft Ui24
- Computador Windows

## Software

- Google Chrome (duas janelas simultâneas)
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

As quatro fontes foram analisadas de forma integrada.

O vídeo permitiu identificar as ações executadas pelo operador.

O PCAPNG registrou toda a comunicação TCP/WebSocket entre computador e mesa.

O HAR documentou uma das sessões WebSocket estabelecidas pelo navegador.

A correlação temporal dessas fontes permitiu reconstruir o mecanismo de sincronização implementado pela Ui24.

---

# Correção do Enquadramento da Captura

## ✔ Observado durante os testes

Uma análise inicial da captura poderia levar à interpretação de que apenas um navegador estava conectado à mesa durante toda a sessão.

Entretanto, a correlação entre vídeo, HAR e PCAPNG demonstra que esse entendimento é incompleto.

Durante todo o experimento permaneceram abertas duas janelas independentes do Google Chrome conectadas simultaneamente à mesma Soundcraft Ui24.

Cada navegador manteve sua própria conexão TCP e sua própria sessão WebSocket com a mesa.

Enquanto um navegador era utilizado para executar comandos de operação, o segundo permanecia conectado recebendo continuamente as atualizações do estado global do mixer.

Essa arquitetura explica a existência de dois fluxos TCP persistentes observados no PCAPNG e a atualização praticamente imediata da segunda interface após cada alteração realizada na primeira.

---

# Cenário Experimental

O experimento teve como objetivo verificar a propagação em tempo real das alterações realizadas em uma interface para outra interface conectada simultaneamente à mesma mesa.

A operação concentrou-se na seção de equalização (EQ) do canal **TECLADO**.

Durante a captura foram observadas as seguintes ações:

- carregamento da interface Web da Ui24;
- estabelecimento das sessões WebSocket;
- seleção do canal TECLADO;
- abertura da aba EQ;
- movimentação manual da curva de equalização;
- abertura da biblioteca de presets;
- carregamento do preset de fábrica **Drums OH**;
- atualização automática da segunda interface;
- carregamento do preset de usuário **Cajon**;
- nova sincronização entre os dois navegadores;
- encerramento da sessão.

Todo esse processo permaneceu registrado simultaneamente no vídeo e na captura de rede.

---

# Bases Temporais da Captura

As três fontes principais apresentaram elevada consistência temporal.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 141,367 s |
| PCAPNG | 140,176 s |
| HAR | 188,536 s |

O vídeo e o PCAPNG permaneceram praticamente sincronizados durante toda a gravação.

A diferença observada ao final da captura é inferior a dois segundos.

O HAR apresenta duração superior por registrar o tempo observado pelo navegador para uma das conexões WebSocket, não significando necessariamente que todo esse período esteja presente na captura PCAPNG.

A elevada correspondência entre as três fontes permitiu correlacionar com alto grau de confiança as ações realizadas pelo operador com as mensagens efetivamente transmitidas pela Ui24.

---

# Arquitetura Observada

## ✔ Observado durante os testes

A Soundcraft Ui24 operou como servidor central de sincronização para dois clientes Web independentes.

O computador estabeleceu duas conexões TCP persistentes com o endereço local da mesa:

| Cliente | Endereço |
|----------|----------|
| Computador | 10.10.1.106 |
| Soundcraft Ui24 | 10.10.1.1 |

Ambas utilizaram a porta HTTP padrão da Ui24.

O servidor identificado durante a captura foi:

```text
Server: rkdmixer
```

Cada navegador estabeleceu sua própria sessão TCP e posteriormente realizou o handshake WebSocket.

Essa arquitetura permitiu que ambos permanecessem conectados simultaneamente durante toda a operação.

---

# Identificação dos Fluxos TCP

## ✔ Observado durante os testes

O PCAPNG registrou dois fluxos TCP persistentes de longa duração entre computador e mesa.

| Fluxo | Pacotes Mesa → Cliente | Pacotes Cliente → Mesa | Interpretação Funcional |
|--------|-----------------------:|------------------------:|-------------------------|
| 10.10.1.1:80 → 10.10.1.106:61508 | 12.781 | 7.787 | Cliente Operador |
| 10.10.1.1:80 → 10.10.1.106:62831 | 10.935 | 6.344 | Cliente Observador |

Os identificadores "Cliente Operador" e "Cliente Observador" não representam identificação interna do processo Chrome.

Tratam-se de rótulos funcionais obtidos pela correlação temporal entre:

- vídeo;
- mensagens WebSocket;
- sequência dos pacotes registrados.

O PCAPNG registra apenas portas TCP, não sendo possível identificar diretamente qual janela física do navegador corresponde a cada conexão.

---

# Arquitetura Cliente × Servidor

## ✔ Observado durante os testes

A análise conjunta das evidências demonstra que a sincronização não ocorre diretamente entre os navegadores.

Toda a comunicação é intermediada pela própria Soundcraft Ui24.

O modelo observado pode ser representado da seguinte forma:

```text
                 Soundcraft Ui24
             (Estado Global do Mixer)
                       ▲
                       │
        ┌──────────────┴──────────────┐
        │                             │
        │                             │
 Chrome Operador               Chrome Observador
     TCP 61508                     TCP 62831
        │                             │
        └──────────────┬──────────────┘
                       │
              WebSocket Independente
```

Nesse modelo, cada navegador mantém sua própria sessão WebSocket.

As alterações executadas por um cliente são processadas pela Ui24, que posteriormente distribui o novo estado aos demais clientes conectados.

Nenhum indício foi encontrado de comunicação direta entre os navegadores.

---

# Fluxo de Sincronização Observado

## ✔ Observado durante os testes

A análise sincronizada entre vídeo, PCAPNG e HAR permitiu reconstruir o fluxo utilizado pela Soundcraft Ui24 para propagar alterações entre dois navegadores conectados simultaneamente.

O comportamento observado demonstra que a Ui24 atua como autoridade central sobre o estado do mixer.

Sempre que um operador executa uma alteração, a mesa processa o comando internamente e, em seguida, distribui o novo estado aos demais clientes conectados.

O mecanismo observado segue a seguinte sequência:

```text
Operador

      │

Seleciona um preset

      │

      ▼

READPRESET

      │

      ▼

Soundcraft Ui24

(Processa a solicitação)

      │

Atualiza o estado interno

      │

      ▼

SETS

SETD

      │

      ▼

Clientes conectados

(atualização automática)
```

Esse fluxo foi observado de forma consistente durante toda a sessão analisada.

---

# Cronologia Sincronizada da Sessão

## ✔ Observado durante os testes

A correlação entre vídeo e captura de rede permitiu estabelecer a sequência operacional dos eventos observados.

| Tempo aproximado | Navegador Operador | Navegador Observador | Evidência de Rede |
|-----------------|--------------------|----------------------|-------------------|
| 00:00–00:20 | Preparação da interface | Segunda interface conectada | Dois fluxos TCP persistentes |
| ~00:20 | Interface carregada | Recebimento do estado inicial | Handshake WebSocket |
| 00:51–01:53 | Seleção do canal TECLADO e ajustes de EQ | Interface permanece sincronizada | Atualizações contínuas via WebSocket |
| ~01:54–02:05 | Seleção do preset **Drums OH** | Atualização automática da curva | READPRESET seguido de SETS e SETD |
| ~02:05–02:15 | Seleção do preset **Cajon** | Nova atualização automática | READPRESET seguido de SETS e SETD |
| ~02:16–02:21 | Encerramento da gravação | Estado permanece sincronizado | Sessões ainda ativas por alguns instantes |

A sequência observada indica que ambas as interfaces permaneceram conectadas durante toda a sessão e receberam continuamente atualizações da mesa.

---

# Evento 1 — Carregamento do Preset Drums OH

## ✔ Observado durante os testes

Durante o carregamento do preset de fábrica **Drums OH**, foi registrada inicialmente uma mensagem no fluxo TCP associado ao navegador operador.

```text
READPRESET^eqch^f:Drums OH
```

Essa mensagem identifica:

- biblioteca de presets de equalização (`eqch`);
- preset de fábrica (`f:`);
- nome do preset (**Drums OH**);
- conjunto completo de parâmetros armazenados.

Poucos milissegundos após essa resposta, a segunda conexão WebSocket recebeu mensagens de sincronização contendo o novo estado da equalização.

Entre elas:

```text
SETS^i.0.eq.prname^Drums OH

SETD^i.0.eq.prmod^0

SETD^i.0.eq.hpf.freq^0

SETD^i.0.eq.b1.freq^0

...
```

A diferença temporal observada foi de aproximadamente **28 milissegundos**.

Esse intervalo é compatível com o processamento interno da mesa antes da distribuição do novo estado aos demais clientes conectados.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que o fluxo operacional ocorre da seguinte forma:

1. o operador solicita o carregamento do preset;

2. a Ui24 localiza o preset correspondente;

3. a mesa aplica internamente os novos parâmetros;

4. o estado global do canal é atualizado;

5. a Ui24 distribui automaticamente esse novo estado aos demais clientes.

Não foram encontrados indícios de comunicação direta entre os navegadores.

Toda a sincronização parece ocorrer exclusivamente através da Soundcraft Ui24.

---

# Evento 2 — Carregamento do Preset Cajon

## ✔ Observado durante os testes

Posteriormente foi registrado um segundo carregamento, agora utilizando um preset de usuário.

A primeira mensagem identificada foi:

```text
READPRESET^eqch^u:Cajon
```

Nessa mensagem foi possível identificar:

- biblioteca de equalização (`eqch`);
- preset de usuário (`u:`);
- nome do preset (**Cajon**);
- conjunto completo de parâmetros de equalização;
- parâmetros adicionais relacionados ao de-esser.

Após aproximadamente **34 milissegundos**, a segunda conexão WebSocket recebeu as mensagens responsáveis pela atualização do estado.

Entre elas:

```text
SETS^i.0.eq.prname^Cajon

SETD^i.0.eq.hpf.freq^0.156998627

SETD^i.0.eq.b1.freq^0.1974106453

...
```

A interface do segundo navegador atualizou imediatamente sua curva de equalização para refletir os valores transmitidos pela mesa.

---

## ✔ Observado durante os testes

O comportamento registrado durante o carregamento do preset **Cajon** repetiu exatamente o mesmo padrão observado anteriormente com o preset **Drums OH**.

Em ambos os casos foi registrada a seguinte sequência:

1. leitura do preset (`READPRESET`);

2. processamento interno pela Ui24;

3. atualização do estado global;

4. transmissão das mensagens `SETS`;

5. transmissão das mensagens `SETD`;

6. atualização automática da segunda interface.

A repetição desse comportamento fortalece a hipótese de que esse mecanismo faz parte do protocolo normal de sincronização da Ui24.

---

# Diferença entre READPRESET, SETS e SETD

## ✔ Observado durante os testes

A análise das mensagens revelou funções distintas para cada tipo de pacote observado.

### READPRESET

Responsável por retornar o conteúdo completo de um preset solicitado pelo cliente.

Essa mensagem foi observada apenas no fluxo associado ao navegador que realizou a operação.

Exemplos:

```text
READPRESET^eqch^f:Drums OH

READPRESET^eqch^u:Cajon
```

---

### SETS

Responsável por informar alterações de estado da mesa.

Exemplo:

```text
SETS^i.0.eq.prname^Drums OH

SETS^i.0.eq.prname^Cajon
```

---

### SETD

Responsável por transmitir individualmente os parâmetros aplicados ao canal.

Entre eles:

- HPF;
- LPF;
- frequências;
- fatores Q;
- ganhos;
- demais parâmetros da equalização.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que essas mensagens exercem papéis diferentes dentro do protocolo.

`READPRESET` representa uma resposta direcionada ao cliente que solicitou o preset.

Já `SETS` e `SETD` aparentam representar mensagens de sincronização do estado global da mesa.

Esse comportamento explica por que essas mensagens foram observadas em conexões distintas durante o experimento.

---

# Papel de Cada Navegador

## ✔ Observado durante os testes

A correlação temporal das mensagens permite atribuir papéis funcionais aos dois navegadores observados.

### Navegador Operador

Associado ao fluxo TCP local **61508**.

Recebeu diretamente as mensagens relacionadas à leitura dos presets.

Entre elas:

```text
READPRESET^eqch^f:Drums OH

READPRESET^eqch^u:Cajon
```

Esse navegador corresponde à interface utilizada para executar as operações durante o experimento.

---

### Navegador Observador

Associado ao fluxo TCP local **62831**.

Recebeu as mensagens responsáveis pela atualização do estado do mixer.

Entre elas:

```text
SETS^i.0.eq.prname^Drums OH

SETS^i.0.eq.prname^Cajon
```

Também recebeu todas as mensagens `SETD` contendo os parâmetros completos da equalização.

Seu comportamento é compatível com uma interface utilizada exclusivamente para acompanhar o estado da mesa em tempo real.

---

## ◐ Inferido a partir das evidências coletadas

Essa atribuição é baseada exclusivamente na correlação temporal entre vídeo e captura de rede.

O PCAPNG registra apenas portas TCP e não identifica diretamente qual janela física do Google Chrome corresponde a cada conexão.

Assim, os termos **Navegador Operador** e **Navegador Observador** representam classificações funcionais adotadas para facilitar a interpretação dos eventos observados.

---

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

As evidências obtidas nesta Sprint demonstram que a Ui24 utiliza um modelo de sincronização baseado em distribuição contínua de estado para todos os clientes conectados.

Quando um operador realiza uma alteração na interface, o navegador responsável pela ação recebe inicialmente a resposta funcional da operação (`READPRESET`). Em seguida, a mesa publica o novo estado do canal através de mensagens `SETS` e `SETD`, permitindo que todos os demais clientes reconstruam automaticamente a interface.

Esse comportamento foi observado durante o carregamento dos presets **Drums OH** e **Cajon**, repetindo exatamente a mesma sequência de mensagens.

O modelo observado pode ser resumido da seguinte forma:

```text
Cliente Operador
        │
        ▼
READPRESET
        │
        ▼
Soundcraft Ui24
        │
        ▼
Atualização do Estado Interno
        │
        ▼
Publicação Global
(SETS + SETD)
        │
        ├──────────────► Navegador Operador
        │
        └──────────────► Navegador Observador
```

A propagação das alterações ocorreu poucos milissegundos após o processamento do comando, mantendo ambas as interfaces sincronizadas.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que a Ui24 adota um modelo de autoridade centralizada ("single source of truth"), no qual a mesa é responsável por manter o estado oficial do processamento.

Nesse modelo:

- o navegador envia solicitações;
- a Ui24 processa a operação;
- a mesa atualiza seu estado interno;
- todos os clientes recebem novamente os parâmetros efetivamente aplicados.

Essa arquitetura reduz inconsistências entre interfaces simultâneas e elimina a necessidade de cada navegador calcular localmente os resultados das operações.

Esse comportamento deverá ser reproduzido pela futura API do Audio Copilot.

---

# Modelo Arquitetural Observado

## ✔ Observado durante os testes

A arquitetura identificada durante a captura pode ser representada pelo seguinte fluxo:

```text
                Cliente Operador
                       │
                       │ READPRESET
                       ▼
               Soundcraft Ui24
                       │
      Atualização do Estado Interno
                       │
                       ▼
             Publicação Global
             (SETS / SETD)
              ┌───────────────┐
              ▼               ▼
 Cliente Operador     Cliente Observador
```

Nesse modelo, apenas um cliente executa a ação, enquanto a mesa distribui o estado atualizado para todos os clientes conectados.

Não foram observadas comunicações diretas entre navegadores.

Toda a sincronização ocorre exclusivamente através da Ui24.

---

# Estado da Sessão

## ✔ Observado durante os testes

Durante toda a captura foram observadas duas conexões WebSocket simultâneas permanecendo ativas.

Não foram identificados:

- encerramento das conexões;
- renegociação de sessão;
- reconexões automáticas;
- troca de identificadores TCP;
- perda de sincronização entre as interfaces.

Mesmo durante o carregamento dos presets, ambas as conexões permaneceram estáveis.

---

# Consistência das Evidências

## ✔ Observado durante os testes

As conclusões desta Sprint foram obtidas pela correlação simultânea entre:

- vídeo da captura;
- PCAPNG;
- HAR.

A combinação dessas três fontes permitiu confirmar:

- existência de dois navegadores Chrome ativos;
- existência de duas conexões WebSocket independentes;
- carregamento dos presets Drums OH e Cajon;
- distribuição automática do estado entre clientes;
- atualização simultânea da segunda interface.

Nenhuma das três fontes, isoladamente, seria suficiente para reconstruir toda a arquitetura observada.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

Foi possível identificar diversos componentes do mecanismo de sincronização utilizado pela Ui24.

Foram observados:

- duas conexões TCP persistentes;
- duas sessões WebSocket simultâneas;
- comunicação bidirecional independente;
- mensagens `READPRESET`;
- mensagens `SETS`;
- mensagens `SETD`;
- propagação automática do estado entre clientes.

Também foi possível identificar que:

- `READPRESET` corresponde à resposta da operação solicitada pelo cliente operador;
- `SETS` informa alterações de estado;
- `SETD` transmite individualmente os parâmetros atualizados.

Essa separação funcional tornou possível distinguir a resposta ao comando da publicação global do estado da mesa.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Navegadores Chrome | 2 |
| Sessões TCP principais | 2 |
| Sessões WebSocket | 2 |
| Handshakes HTTP 101 observados | 2 (PCAPNG) |
| Sessões WebSocket registradas no HAR | 1 |
| Presets carregados | 2 |
| Preset de fábrica | Drums OH |
| Preset de usuário | Cajon |
| Diferença READPRESET → SETS (Drums OH) | ~28 ms |
| Diferença READPRESET → SETS (Cajon) | ~34 ms |
| Reconexões observadas | 0 |
| Perda de sincronização | Não observada |

---

# Segurança

## ✔ Observado durante os testes

Toda a comunicação ocorreu utilizando HTTP na rede local da Ui24.

Não foram observadas conexões HTTPS.

As mensagens trafegaram em formato legível, permitindo identificar:

- nomes dos presets;
- parâmetros completos de equalização;
- frequências;
- ganhos;
- fatores Q;
- parâmetros do de-esser;
- mensagens de sincronização entre clientes.

---

## ◐ Inferido a partir das evidências coletadas

Como o protocolo não utiliza criptografia, qualquer dispositivo conectado ao mesmo segmento de rede poderá capturar as mensagens WebSocket e reconstruir o estado transmitido pela mesa.

Recomenda-se:

- restringir o acesso à rede da Ui24;
- utilizar redes dedicadas para operação;
- evitar compartilhamento de capturas contendo parâmetros operacionais.

---

# Grau de Confiança

| Evidência | Grau |
|-----------|------|
| Existência de dois navegadores simultâneos | Muito Alto |
| Existência de duas conexões TCP/WebSocket | Muito Alto |
| READPRESET no fluxo 61508 | Muito Alto |
| SETS/SETD no fluxo 62831 | Muito Alto |
| Propagação automática entre clientes | Muito Alto |
| Associação funcional entre as portas TCP e os navegadores | Alto |
| Atualização em tempo real da segunda interface | Alto |
| Identificação física exata de cada janela Chrome | Moderado |

---

# Limitações desta Sprint

Esta Sprint concentrou-se na sincronização de dois navegadores Chrome conectados simultaneamente à mesma mesa.

Não foram avaliados:

- três ou mais clientes simultâneos;
- clientes executando comandos concorrentes;
- sincronização entre dispositivos diferentes;
- perda completa da conexão;
- reconexão automática;
- sincronização de Gate;
- sincronização de Compressor;
- sincronização de Auxiliares;
- sincronização de outros módulos da Ui24.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- a Ui24 mantém uma sessão WebSocket independente para cada cliente conectado;
- o carregamento de presets ocorre inicialmente no navegador operador;
- a mesa transmite o estado atualizado aos demais clientes através de mensagens `SETS` e `SETD`;
- o processo ocorreu tanto para o preset **Drums OH** quanto para **Cajon**;
- a propagação das alterações ocorreu em poucos milissegundos;
- ambas as interfaces permaneceram sincronizadas durante toda a sessão.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que a Ui24 implementa um mecanismo de sincronização baseado em publicação de estado ("state replication"), no qual a mesa atua como autoridade central.

Esse modelo apresenta as seguintes características:

- o cliente envia apenas a solicitação da operação;
- a Ui24 processa internamente a alteração;
- o novo estado é publicado para todos os clientes;
- cada navegador reconstrói sua interface utilizando os valores recebidos.

Essa arquitetura favorece ambientes com múltiplos operadores conectados simultaneamente e reduz o risco de divergência entre diferentes interfaces.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- sincronização com três ou mais navegadores;
- resolução de conflitos entre operadores simultâneos;
- comportamento durante perda da conexão WebSocket;
- mecanismo de reconexão automática;
- propagação de alterações em Gate e Compressor;
- sincronização dos envios AUX;
- sincronização dos VCA e DCA;
- propagação de alterações em cenas completas;
- comportamento entre diferentes versões de firmware da Ui24.
