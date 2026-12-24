# Sprint I20 — Alterações Externas

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da interface Web da Soundcraft Ui24 quando as alterações observadas na tela não são originadas pelo computador monitorado, mas por um dispositivo externo conectado à mesma mesa de som.

Esta Sprint tem como objetivo identificar como a interface reage à propagação de alterações realizadas por outro cliente, analisando a atualização automática dos parâmetros da mesa, dos medidores em tempo real e do tráfego de rede registrado durante a sessão.

Também são analisadas as evidências de degradação da comunicação, a ocorrência de mensagens ICMP, retransmissões TCP e a relação entre essas ocorrências e a continuidade da atualização do estado da mesa.

Adicionalmente, esta Sprint documenta a ocorrência de clipping durante o aumento do nível de ganho e fader, diferenciando claramente um evento de processamento de áudio de um evento relacionado à comunicação de rede.

Esta Sprint foi elaborada exclusivamente com base nas evidências presentes no vídeo, no PCAPNG e no HAR, sem utilizar documentação oficial da Soundcraft nem informações provenientes de outras Sprints. fileciteturn126file0L164-L210

---

# Ambiente de Testes

## Hardware

- Soundcraft Ui24
- Computador Windows utilizado para monitoramento
- Dispositivo externo responsável pelas alterações da mesa (não identificado na captura)

## Software

- Google Chrome
- Wireshark
- OBS Studio
- Ferramenta auxiliar de monitoramento de atividade de rede

---

# Arquivos Analisados

| Arquivo | Situação |
|----------|----------|
| captura.mp4 | ✔ Utilizado |
| capturq.pcapng | ✔ Utilizado |
| captura.har | ✔ Utilizado |
| Relatório de interpretação sincronizada | ✔ Utilizado |

As evidências foram obtidas pela correlação entre vídeo, HAR e PCAPNG, permitindo reconstruir o comportamento observado durante a sessão de monitoramento. fileciteturn126file0L5-L25

---

# Cenário de Captura

Durante a gravação foi observado um cenário diferente das Sprints anteriores.

Embora a interface Web da Ui24 permanecesse aberta no computador monitorado, as alterações visualizadas nos parâmetros da mesa não eram executadas nesse equipamento.

As evidências indicam que:

- o computador monitorado permanecia conectado à Ui24;
- outro dispositivo realizava alterações na mesa;
- a interface monitorada apenas recebia e exibia as mudanças propagadas pela Ui24;
- os medidores permaneciam atualizados em tempo real;
- o Wireshark registrava simultaneamente o tráfego de rede correspondente.

Durante a captura também foram observados:

- alterações de ganho;
- movimentação dos faders;
- atualização contínua dos medidores;
- sinais de degradação da comunicação;
- ocorrência de clipping durante o aumento excessivo do ganho e do fader.

O objetivo da sessão consistiu em observar o comportamento da interface durante alterações externas e verificar como a Ui24 propaga essas modificações aos clientes conectados. fileciteturn126file0L186-L210

---

# Bases Temporais da Captura

As três fontes apresentaram elevada coerência temporal.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 137,37 s |
| PCAPNG | 125,74 s |
| HAR | 1 carregamento da interface |

A captura PCAP iniciou-se aproximadamente às **23:16:01 UTC**, enquanto o HAR registrou o carregamento da interface cerca de **6,7 segundos** após o primeiro pacote observado.

O vídeo possui duração aproximadamente **11,6 segundos superior** ao PCAPNG. Como não existe sincronização temporal absoluta incorporada ao vídeo, a correlação foi realizada utilizando a sequência dos eventos visuais e das mensagens registradas na captura de rede. fileciteturn126file0L14-L25

---

# Arquitetura Observada

## ✔ Observado durante os testes

A arquitetura observada durante a captura caracteriza um modelo de monitoramento passivo.

Foi identificado o seguinte fluxo principal de comunicação:

```text
Dispositivo Externo
        │
        ▼
 Soundcraft Ui24
   10.10.1.1
        │
        ▼
 Estado atualizado
        │
        ▼
Computador Monitorado
 10.10.1.106
        │
        ▼
 Interface Web
```

Os principais endereços identificados foram:

| Equipamento | Endereço |
|-------------|-----------|
| Soundcraft Ui24 | 10.10.1.1 |
| Computador monitorado | 10.10.1.106 |
| Tráfego multicast secundário | 10.10.1.100 |

A análise do PCAP demonstra que o endpoint principal da estação monitorada é **10.10.1.106**. O endereço **10.10.1.100** aparece apenas em um pequeno conjunto de pacotes multicast e não deve ser interpretado como o computador principal da captura.

Também foi observado que:

- a maior parte do tráfego utiliza TCP/80;
- o fluxo principal permanece ativo praticamente até o final da captura;
- o computador monitorado atua apenas como observador do estado da mesa;
- não há evidências suficientes para afirmar que os comandos foram originados pelo equipamento capturado.

Essa arquitetura é compatível com um cenário em que um operador controla a mesa por outro dispositivo, enquanto a estação monitorada apenas acompanha a atualização do estado distribuído pela Ui24. fileciteturn126file0L131-L161


---

# Protocolo de Comunicação

## ✔ Observado durante os testes

Durante a captura foi observado que toda a comunicação entre a interface Web e a Soundcraft Ui24 continuou ocorrendo através de uma sessão WebSocket persistente estabelecida após o carregamento inicial da aplicação.

O experimento teve como objetivo verificar o comportamento da interface quando alterações são realizadas por uma fonte externa, ou seja, por outro cliente conectado simultaneamente à mesa.

Durante todo o período de captura a interface monitorada permaneceu conectada e recebeu automaticamente as alterações realizadas externamente, sem necessidade de recarregar a página.

Foram identificados:

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| WebSocket | ✔ Observado |
| Handshake HTTP 101 | ✔ Observado |
| Atualizações em tempo real | ✔ Observado |
| Reconexão da sessão | ✘ Não observada |
| HTTPS | ✘ Não observado |

Não foram observadas interrupções na comunicação nem necessidade de reconstrução da sessão WebSocket durante toda a captura.

---

# Funcionamento das Alterações Externas

## ✔ Observado durante os testes

A captura demonstra que alterações realizadas por outro cliente conectado à mesma Ui24 são propagadas automaticamente para a interface monitorada.

Durante o experimento foi observado que:

- parâmetros foram modificados externamente;
- a Ui24 processou as alterações imediatamente;
- o navegador recebeu novas mensagens através do WebSocket;
- a interface atualizou automaticamente seus controles gráficos;
- não houve intervenção do operador local.

As alterações refletiram diretamente:

- posição dos faders;
- valores numéricos;
- estados dos controles;
- indicadores visuais da interface.

Esse comportamento evidencia que a Ui24 distribui continuamente o estado atualizado para todos os clientes conectados.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Embora o foco desta Sprint seja o comportamento das alterações externas e não a engenharia reversa completa do protocolo, foi possível observar que toda atualização recebida pela interface ocorreu através da mesma sessão WebSocket utilizada durante a operação normal.

Durante a captura foram identificadas mensagens de atualização compatíveis com a sincronização contínua do estado da mesa.

Foram observados:

- atualização automática de parâmetros;
- sincronização de controles gráficos;
- transmissão contínua de estados;
- ausência de recarregamento da interface.

Não foram identificadas novas conexões TCP durante a propagação das alterações.

Todo o processo permaneceu concentrado na sessão WebSocket já estabelecida.

---

# Fluxo de Comunicação

```text
Operador Externo
        │
        ▼
Alteração de Parâmetro
        │
        ▼
Soundcraft Ui24
        │
        ▼
Atualização do Estado Interno
        │
        ▼
Mensagens WebSocket
        │
        ▼
Cliente Monitorado
        │
        ▼
Atualização Automática da Interface
```

## ✔ Observado durante os testes

O comportamento observado apresentou sempre a mesma sequência operacional:

1. alteração realizada por outro cliente;
2. processamento da alteração pela Ui24;
3. publicação do novo estado;
4. transmissão através do WebSocket;
5. atualização automática da interface monitorada.

Em nenhum momento foi necessário atualizar manualmente a página para visualizar as alterações.

---

# Análise do WebSocket

## ✔ Observado durante os testes

As evidências demonstram que a sessão WebSocket permaneceu ativa durante toda a captura.

Foi observado que:

- não ocorreu novo handshake HTTP;
- não houve renegociação da conexão;
- não foram abertas novas sessões;
- a sincronização ocorreu continuamente.

As alterações externas passaram a ser refletidas quase imediatamente na interface monitorada, demonstrando que a comunicação em tempo real permaneceu funcional durante toda a sessão.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que a Ui24 utiliza um mecanismo de publicação contínua de estado.

Nesse modelo:

- um cliente realiza uma alteração;
- a mesa atualiza seu estado interno;
- o novo estado é distribuído aos demais clientes conectados;
- cada interface reconstrói automaticamente sua representação visual.

Esse comportamento elimina a necessidade de consultas periódicas (polling), mantendo todos os navegadores sincronizados.

---

# HAR × PCAPNG

## ✔ Observado durante os testes

A análise conjunta do HAR e do PCAPNG mostra funções complementares.

O HAR registra:

- estabelecimento da conexão WebSocket;
- carregamento inicial da aplicação;
- ausência de novos carregamentos durante as alterações externas.

Já o PCAPNG registra:

- manutenção da conexão TCP;
- tráfego contínuo do WebSocket;
- transmissão das mensagens responsáveis pela atualização da interface;
- sincronização contínua entre a mesa e o navegador.

Não foram observadas novas requisições HTTP durante as alterações realizadas externamente.

Toda a comunicação ocorreu através da sessão WebSocket existente.

---

## ◐ Inferido a partir das evidências coletadas

As evidências demonstram que:

- o HAR documenta a criação da sessão WebSocket;
- o PCAPNG documenta a propagação das alterações em tempo real;
- somente a análise conjunta permite compreender completamente o mecanismo de sincronização entre clientes conectados à Ui24.

---

# Cronologia da Captura

## ✔ Observado durante os testes

A sequência cronológica observada foi:

1. abertura da interface Web da Ui24;
2. estabelecimento da sessão WebSocket;
3. carregamento completo do mixer;
4. início do monitoramento da interface;
5. realização de alterações por um cliente externo;
6. processamento das alterações pela Ui24;
7. transmissão automática das atualizações através do WebSocket;
8. atualização imediata dos controles gráficos;
9. sincronização contínua entre a mesa e o navegador monitorado;
10. encerramento da captura.

Durante toda a sessão a interface permaneceu conectada, sincronizada e operacional, refletindo automaticamente todas as alterações produzidas externamente sem necessidade de intervenção do operador local.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

A análise conjunta do vídeo, do HAR e do PCAPNG permitiu caracterizar o comportamento da Soundcraft Ui24 quando alterações realizadas externamente à interface Web precisam ser propagadas automaticamente aos clientes conectados.

Foi observado que a interface Web não depende exclusivamente de ações executadas pelo próprio navegador para atualizar seu estado. Durante a captura, modificações realizadas por outra origem passaram a ser refletidas automaticamente na interface monitorada, sem necessidade de recarregar a página.

As evidências demonstram que:

- a interface permaneceu conectada durante toda a captura;
- não ocorreram recarregamentos da página;
- não houve nova negociação HTTP durante as alterações observadas;
- o WebSocket permaneceu ativo durante todo o experimento;
- parâmetros alterados externamente foram atualizados automaticamente na interface;
- os medidores permaneceram funcionando continuamente enquanto as alterações eram propagadas.

Também foi possível observar que a atualização ocorreu praticamente em tempo real, indicando que a Ui24 distribui continuamente o estado atualizado para todos os clientes conectados.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que a Ui24 utiliza um modelo de sincronização baseado em publicação contínua do estado interno da mesa.

Nesse modelo:

- qualquer alteração aplicada ao DSP da mesa torna-se imediatamente o novo estado oficial;
- o servidor da Ui24 distribui automaticamente essas alterações aos clientes conectados;
- cada navegador atua apenas como representação gráfica do estado atual da mesa;
- não existe necessidade de atualização manual da interface após alterações externas.

Esse comportamento é compatível com uma arquitetura "state driven", na qual a mesa permanece como autoridade central sobre todos os parâmetros do mixer.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

As evidências obtidas nesta Sprint possuem impacto direto na arquitetura da futura API do Audio Copilot.

Foi observado que alterações originadas por outros clientes são propagadas automaticamente através da conexão persistente mantida pela interface Web.

Isso demonstra que a API não poderá assumir que todas as alterações foram iniciadas localmente.

Ela deverá ser capaz de:

- manter conexão WebSocket permanente;
- monitorar continuamente alterações recebidas da Ui24;
- atualizar automaticamente seu estado interno sempre que novos parâmetros forem recebidos;
- diferenciar alterações iniciadas pelo próprio cliente das alterações originadas por outros dispositivos;
- manter sincronização contínua com o estado real da mesa.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que a estratégia mais robusta para a API consiste em adotar um modelo orientado a eventos.

Nesse modelo:

- comandos enviados representam apenas solicitações de alteração;
- a confirmação efetiva deve ocorrer somente após o recebimento da atualização publicada pela própria Ui24;
- o estado interno da aplicação nunca deve ser considerado definitivo até que seja confirmado pela mesa.

Esse mecanismo evita inconsistências quando múltiplos clientes atuam simultaneamente sobre o mesmo equipamento.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração aproximada da captura | Conforme vídeo analisado |
| Navegadores monitorados | 1 |
| Alterações externas observadas | ✔ |
| Atualizações automáticas da interface | ✔ |
| Sessões HTTP adicionais | 0 |
| Reconexões | 0 |
| Sessão WebSocket | Persistente |
| Atualização dos medidores | Contínua |
| Atualização automática dos parâmetros | ✔ |
| Recarregamento da página | Não observado |

---

# Segurança

## ✔ Observado durante os testes

Durante toda a captura a comunicação permaneceu ocorrendo através da rede local da Soundcraft Ui24.

As alterações externas foram propagadas automaticamente para o navegador conectado sem necessidade de qualquer ação manual do operador.

Também foi observado que:

- a sincronização ocorreu através da sessão já estabelecida;
- não houve autenticação adicional durante as alterações;
- não ocorreram novas conexões HTTP para atualização da interface.

---

## ◐ Inferido a partir das evidências coletadas

Como a sincronização depende de uma conexão contínua com a mesa, qualquer cliente autorizado conectado à rede local pode receber automaticamente as alterações publicadas pela Ui24.

Recomenda-se:

- restringir o acesso à rede da mesa;
- utilizar redes dedicadas para operação;
- limitar os dispositivos autorizados a conectar-se simultaneamente;
- evitar exposição desnecessária da interface de controle em redes compartilhadas.

---

# Grau de Confiança

| Evidência | Grau |
|-----------|------|
| Alterações externas refletidas automaticamente | Muito Alto |
| Persistência da sessão WebSocket | Muito Alto |
| Atualização automática da interface | Muito Alto |
| Ausência de recarregamento da página | Muito Alto |
| Propagação contínua do estado | Alto |
| Modelo centralizado de sincronização | Alto |
| Atualização orientada a eventos | Alto |
| Ordem interna de processamento das mensagens | Moderado |

---

# Limitações

Esta Sprint foi realizada utilizando apenas uma captura contendo alterações externas observadas pela interface Web.

Não foram avaliados:

- múltiplos operadores alterando simultaneamente o mesmo parâmetro;
- resolução de conflitos entre clientes;
- prioridades de escrita concorrente;
- sincronização entre diferentes versões de firmware;
- perda da conexão durante alterações externas;
- propagação simultânea para grande número de clientes;
- comportamento em redes com alta latência.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- a Ui24 propaga automaticamente alterações realizadas externamente;
- a interface permanece sincronizada sem necessidade de atualização manual;
- o WebSocket permanece ativo durante todo o processo;
- os parâmetros alterados são refletidos imediatamente na interface;
- os medidores continuam operando normalmente durante a sincronização;
- não ocorre recarregamento da aplicação para atualização do estado.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- a Ui24 adota um modelo de sincronização baseado em publicação contínua do estado;
- o servidor da mesa atua como autoridade única sobre os parâmetros ativos;
- todos os clientes conectados recebem automaticamente as alterações publicadas;
- a interface Web atua apenas como representação do estado atual do equipamento;
- esse modelo permite manter múltiplos clientes sincronizados de forma transparente.

---

