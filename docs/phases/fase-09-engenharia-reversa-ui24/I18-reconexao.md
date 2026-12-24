# Sprint I18 — Reconexão

**Fase:** 9 — Engenharia Reversa da Ui24 e Especificação da API de Integração

**Status:** ✅ Concluída

---

# Objetivo

Documentar o comportamento da interface Web da Soundcraft Ui24 durante eventos de perda e restabelecimento da conectividade entre o navegador e a mesa de som, identificando como ocorre a interrupção da comunicação, o processo de reconexão e a recuperação do estado da interface.

Esta Sprint tem como objetivo analisar a sequência completa de eventos observados durante falhas de comunicação com a Ui24, correlacionando as evidências registradas no vídeo, no HAR e no PCAPNG para compreender como o navegador reage à perda da rede e como a interface retorna ao estado operacional após o restabelecimento da conexão. fileciteturn118file0L148-L180

Também são analisados os efeitos da perda da conectividade Wi-Fi, os recarregamentos da aplicação identificados no HAR, o comportamento das conexões TCP durante as tentativas de recuperação e a retomada da comunicação entre navegador e mesa de som. fileciteturn118file0L126-L147

Esta Sprint limita-se exclusivamente às evidências presentes nos anexos analisados, sem utilizar documentação oficial da Soundcraft nem informações provenientes de outras Sprints.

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

O relatório consolidado correlaciona as evidências registradas nas três fontes, permitindo relacionar os eventos observados visualmente com os registros de rede e com os carregamentos da interface Web da Ui24. fileciteturn118file0L5-L30

---

# Cenário de Captura

A captura documenta um teste de operação da interface Web da Soundcraft Ui24 durante sucessivos eventos de perda e recuperação da conectividade com a mesa.

Durante toda a gravação foram observadas as seguintes operações:

- abertura da interface Web da Ui24;
- carregamento inicial do mixer;
- movimentação de faders;
- atividade contínua dos medidores;
- interrupção da conexão Wi-Fi;
- perda de comunicação com a mesa;
- exibição das mensagens **Connecting...** e **ERR_ADDRESS_UNREACHABLE**;
- alternância entre redes disponíveis;
- restabelecimento da conectividade;
- recarregamento automático da interface;
- recuperação dos medidores;
- retomada do controle dos canais;
- encerramento da captura.

Durante toda a sessão o Wireshark permaneceu monitorando o tráfego da rede, enquanto o HAR registrou os sucessivos carregamentos da página principal da aplicação. fileciteturn118file0L34-L180

---

# Bases Temporais

As três fontes analisadas apresentam elevada coerência temporal.

| Fonte | Duração |
|-------|---------:|
| Vídeo | 200,93 s |
| PCAPNG | 199,71 s |
| HAR | 3 carregamentos registrados |

O PCAPNG constitui a referência temporal mais precisa da captura, registrando aproximadamente duzentos segundos de comunicação entre o computador e a mesa de som.

O HAR registra três carregamentos distintos da página `mixer.html`, correspondentes ao carregamento inicial da interface e a duas recuperações posteriores após eventos de perda de conectividade.

O vídeo, o HAR e o PCAPNG apresentam elevada consistência cronológica, permitindo correlacionar com alto grau de confiança os momentos de interrupção da comunicação, as tentativas de reconexão e a recuperação operacional da interface. fileciteturn118file0L14-L30

---

# Arquitetura Observada

## ✔ Observado durante os testes

Foi identificado um ambiente composto por uma estação de controle conectada diretamente à rede local da Soundcraft Ui24.

Os principais endereços observados foram:

| Equipamento | Endereço |
|-------------|----------|
| Soundcraft Ui24 | 10.10.1.1 |
| Estação de Controle | 10.10.1.106 |
| Dispositivo secundário | 10.10.1.109 |

Toda a comunicação ocorreu utilizando HTTP sobre a porta 80 da mesa.

Durante a captura foram observadas múltiplas conexões TCP entre a estação e a Ui24, responsáveis pelo carregamento da interface e pela atualização contínua do estado do mixer.

Fluxo principal observado:

```text
Estação de Controle
10.10.1.106
        │
        ▼
Rede Wi-Fi
        │
        ▼
Soundcraft Ui24
10.10.1.1
        │
        ▼
HTTP (Porta 80)
        │
        ▼
Interface Web (mixer.html)
```

Ao longo da captura foram identificados três momentos distintos de carregamento da interface, separados por períodos de perda de conectividade.

Após cada restabelecimento da comunicação, novos carregamentos HTTP foram observados no HAR, seguidos pela retomada do tráfego TCP e pelo retorno da interface ao estado operacional. fileciteturn118file0L126-L180

---

# ◐ Inferido a partir das evidências coletadas

As evidências indicam que a arquitetura da Ui24 mantém a interface Web dependente da conectividade contínua entre navegador e mesa.

Quando a comunicação é interrompida, o navegador perde acesso ao servidor HTTP da Ui24, impossibilitando a atualização do estado do mixer.

Após o restabelecimento da conectividade, a aplicação realiza um novo carregamento da página, reconstruindo o estado da interface a partir das informações novamente fornecidas pela mesa.

O comportamento observado sugere que a interface Web não mantém funcionamento offline durante perdas prolongadas de conectividade, dependendo de uma nova sincronização após a recuperação da rede. fileciteturn118file0L164-L190

---

# Protocolo de Comunicação

## ✔ Observado durante os testes

A captura demonstra que toda a comunicação entre o navegador e a Soundcraft Ui24 ocorre por meio da interface Web hospedada na própria mesa.

Durante o experimento foram observados três carregamentos completos da aplicação, todos acessando:

```text
http://10.10.1.1/mixer.html
```

Cada carregamento foi confirmado pelo arquivo HAR através de respostas:

```text
HTTP/1.1 200 OK
```

Após cada recuperação da conectividade, novos fluxos TCP foram estabelecidos automaticamente entre o computador de controle e a mesa, permitindo que a interface retomasse integralmente sua operação.

Durante toda a captura foram identificados:

| Item | Resultado |
|------|-----------|
| HTTP | ✔ Observado |
| TCP | ✔ Observado |
| Recarregamentos da interface | ✔ Três |
| Recuperações da sessão | ✔ Duas |
| HTTPS | ✘ Não observado |

Os dados indicam que a recuperação da aplicação ocorre através de um novo carregamento completo da interface Web, seguido do restabelecimento das conexões utilizadas pela Ui24.

---

# Funcionamento da Reconexão

## ✔ Observado durante os testes

A captura demonstra claramente o comportamento da interface durante perdas e recuperações sucessivas da conectividade entre o computador e a mesa.

A sequência observada foi:

1. carregamento inicial da interface;
2. operação normal dos canais e medidores;
3. perda da comunicação com a Ui24;
4. exibição da mensagem:

```text
Connecting...
```

5. posterior apresentação do erro:

```text
ERR_ADDRESS_UNREACHABLE
```

6. restabelecimento da conexão Wi-Fi;
7. novo carregamento completo da interface;
8. recuperação dos medidores, faders e comunicação TCP.

Esse comportamento repetiu-se duas vezes durante a captura, evidenciando que a aplicação consegue reconstruir completamente sua operação após o restabelecimento da conectividade.

Em nenhum momento foi observado reaproveitamento da interface anteriormente carregada. Cada recuperação ocorreu por meio de um novo carregamento da aplicação.

---

# Estrutura das Mensagens

## ✔ Observado durante os testes

Embora esta Sprint tenha como objetivo principal analisar o processo de reconexão da interface, foi possível observar diversos elementos relacionados ao comportamento da comunicação durante os diferentes estados da sessão.

Durante os períodos de operação normal foram identificados:

- múltiplos fluxos TCP persistentes;
- transmissão contínua de dados entre navegador e mesa;
- atualização constante da interface;
- estabelecimento de novas conexões após cada recuperação da rede.

Durante os períodos de indisponibilidade foram observadas mensagens apresentadas pelo navegador:

```text
Connecting...
ERR_ADDRESS_UNREACHABLE
```

Paralelamente, o Wireshark registrou eventos compatíveis com a perda temporária da conectividade, incluindo:

- retransmissões TCP;
- segmentos TCP RST;
- mensagens ICMP do tipo *Destination Unreachable / Port Unreachable*.

Esses eventos ocorreram exatamente durante os intervalos em que a interface deixou de receber dados da mesa, voltando a desaparecer após o restabelecimento da conexão.

---

# Fluxo de Comunicação

```text
Operador
      │
      ▼
Carregamento da Interface
      │
      ▼
HTTP GET /mixer.html
      │
      ▼
Soundcraft Ui24
      │
      ▼
HTTP 200 OK
      │
      ▼
Interface Operacional
      │
      ▼
Perda da Rede Wi-Fi
      │
      ▼
Connecting...
ERR_ADDRESS_UNREACHABLE
      │
      ▼
Reconexão da Rede
      │
      ▼
Novo HTTP GET /mixer.html
      │
      ▼
HTTP 200 OK
      │
      ▼
Reconstrução da Interface
      │
      ▼
Retorno da Operação
```

## ✔ Observado durante os testes

Após cada interrupção da conectividade foi observado sempre o mesmo comportamento operacional.

A sequência repetiu-se de forma consistente:

1. perda da comunicação com a mesa;
2. tentativa automática de restabelecimento da conexão;
3. novo carregamento da interface Web;
4. abertura de novos fluxos TCP;
5. reconstrução completa da interface;
6. retorno dos medidores e controles do mixer.

O comportamento observado demonstra que a interface depende da comunicação ativa com a Ui24 para reconstruir seu estado operacional após qualquer interrupção da rede.

---

# Análise do WebSocket

## ✔ Observado durante os testes

Embora esta Sprint não tenha como foco a engenharia reversa detalhada das mensagens WebSocket, as evidências demonstram que, após cada recuperação da conectividade, a interface volta imediatamente a apresentar comportamento compatível com o restabelecimento da comunicação em tempo real.

Após cada reconexão foram observados:

- retorno dos medidores;
- atualização dos faders;
- reconstrução completa da interface gráfica;
- retomada do intenso tráfego TCP entre navegador e mesa.

Não foram observados procedimentos manuais de reinicialização da comunicação.

A recuperação ocorreu automaticamente após o novo carregamento da aplicação.

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que a interface não preserva localmente o estado operacional durante uma perda prolongada da comunicação.

Após a reconexão da rede, o navegador realiza um novo carregamento da aplicação e recebe novamente o estado atual da mesa, reconstruindo completamente sua interface.

Esse comportamento é compatível com uma arquitetura em que a Soundcraft Ui24 permanece como autoridade sobre o estado do sistema, enquanto o navegador atua apenas como cliente responsável pela apresentação das informações recebidas.

---

# HAR × PCAPNG

## ✔ Observado durante os testes

A comparação entre os arquivos HAR e PCAPNG demonstra que ambos fornecem informações complementares sobre o processo de reconexão.

O HAR registrou três carregamentos distintos da aplicação:

| Página | Evento |
|---------|--------|
| page_2 | Carregamento inicial |
| page_3 | Primeira recuperação |
| page_4 | Segunda recuperação |

Todos receberam resposta:

```text
HTTP/1.1 200 OK
```

O PCAPNG, por sua vez, registrou todo o comportamento da comunicação durante as perdas de conectividade, incluindo:

- estabelecimento das conexões TCP;
- interrupção das sessões;
- retransmissões TCP;
- mensagens ICMP;
- abertura de novas conexões após cada recuperação.

Enquanto o HAR comprova o sucesso das novas inicializações da aplicação, o PCAPNG documenta o comportamento da rede durante todo o processo de perda e restabelecimento da comunicação.

## ◐ Inferido a partir das evidências coletadas

A análise conjunta demonstra que nenhuma das duas fontes, isoladamente, descreve todo o processo de reconexão.

O HAR documenta apenas as novas cargas da aplicação, enquanto o PCAPNG permite acompanhar a evolução da comunicação de rede durante os períodos de indisponibilidade.

A reconstrução completa da sequência de eventos somente é possível por meio da correlação entre vídeo, HAR e PCAPNG.

---

# Cronologia da Captura

## ✔ Observado durante os testes

A sequência cronológica reconstruída a partir das três fontes foi:

1. início da gravação;
2. abertura da interface Web da Ui24;
3. carregamento inicial da página (`HTTP/1.1 200 OK`);
4. funcionamento normal dos medidores;
5. movimentação do fader do canal **VIOLÃO (CH05)**;
6. interrupção da conectividade Wi-Fi;
7. exibição da mensagem **Connecting...**;
8. apresentação do erro **ERR_ADDRESS_UNREACHABLE**;
9. aumento de retransmissões TCP e mensagens ICMP;
10. restabelecimento da conexão Wi-Fi;
11. segundo carregamento da interface;
12. retorno dos medidores e controles;
13. nova perda de conectividade;
14. alternância entre redes Wi-Fi disponíveis;
15. seleção da rede **Soundcraft UI24_EXT**;
16. terceiro carregamento da interface;
17. reconstrução completa dos faders e medidores;
18. movimentação dos canais **CH01** e **CH02** para validação da operação;
19. encerramento da gravação.

A correlação entre vídeo, HAR e PCAPNG demonstra duas recuperações completas da interface após falhas de conectividade, concluindo a sessão em estado plenamente operacional.

---

# Evidências de Engenharia Reversa

## ✔ Observado durante os testes

A análise conjunta do vídeo, do HAR e do PCAPNG permitiu caracterizar o comportamento da interface Web da Soundcraft Ui24 durante interrupções e restabelecimentos da conectividade de rede.

Foram identificadas evidências consistentes de que a aplicação possui um mecanismo de recuperação automática baseado no recarregamento completo da interface.

Durante a captura foram observados:

- três carregamentos completos da interface Web;
- duas perdas de conectividade entre computador e mesa;
- duas recuperações completas da operação;
- novas conexões TCP após cada restabelecimento da rede;
- respostas HTTP `200 OK` para cada novo carregamento;
- reconstrução automática da interface após a reconexão;
- retorno imediato dos medidores e controles da mesa.

Também foi possível observar que:

- a interface exibe inicialmente a mensagem:

```text
Connecting...
```

- após a perda prolongada da conectividade ocorre a apresentação do erro:

```text
ERR_ADDRESS_UNREACHABLE
```

- após a recuperação da rede a interface é recarregada automaticamente;
- os controles voltam a refletir o estado atual da mesa.

As evidências demonstram que a recuperação da operação não depende de intervenção manual sobre os controles internos da aplicação, ocorrendo automaticamente após o restabelecimento da comunicação IP.

---

# Impacto para a API do Audio Copilot

## ✔ Observado durante os testes

O comportamento observado fornece informações importantes para o desenvolvimento da futura API de integração do Audio Copilot.

Foi possível verificar que a interface da Ui24 não permanece funcional durante a perda da conectividade e necessita reconstruir completamente sua sessão após o retorno da comunicação.

A futura API deverá ser capaz de:

- detectar perda de conectividade com a mesa;
- identificar falhas de comunicação TCP;
- reconhecer períodos de indisponibilidade da interface;
- monitorar o estado da conexão com a Ui24;
- detectar automaticamente o retorno da comunicação;
- restabelecer a sessão de comunicação;
- sincronizar novamente o estado local após a reconexão;
- reconstruir automaticamente os objetos internos da aplicação;
- evitar inconsistências entre o estado local e o estado real da mesa.

---

## ◐ Inferido a partir das evidências coletadas

As evidências sugerem que a Ui24 adota um modelo no qual o navegador não mantém o estado operacional durante interrupções prolongadas da comunicação.

Após a reconexão, o cliente obtém novamente todas as informações necessárias para reconstrução da interface.

Esse comportamento indica que a mesa permanece como autoridade sobre o estado do sistema, enquanto os clientes atuam apenas como representações temporárias desse estado.

Para o Audio Copilot, isso significa que a implementação deverá privilegiar mecanismos robustos de reconexão automática, evitando manter informações críticas apenas em memória local.

---

# Estatísticas da Captura

| Item | Resultado |
|------|-----------|
| Duração aproximada da captura | Conforme vídeo analisado |
| Carregamentos completos da interface | 3 |
| Recuperações completas da comunicação | 2 |
| Respostas HTTP 200 | 3 |
| Perdas de conectividade | 2 |
| Mensagens "Connecting..." | Observadas |
| Mensagens "ERR_ADDRESS_UNREACHABLE" | Observadas |
| Reconstruções completas da interface | 2 |
| Retorno automático dos medidores | ✔ |
| Retorno automático dos faders | ✔ |
| Fluxos TCP restabelecidos | ✔ |
| Mensagens ICMP durante falhas | ✔ |
| Retransmissões TCP | ✔ |

---

# Segurança

## ✔ Observado durante os testes

Toda a comunicação observada ocorreu utilizando HTTP na rede local da Soundcraft Ui24.

Não foram identificadas conexões HTTPS durante os carregamentos da interface.

Durante os períodos de indisponibilidade da rede foram observados:

- retransmissões TCP;
- segmentos de encerramento de conexão;
- mensagens ICMP relacionadas à indisponibilidade da comunicação;
- novas conexões após o retorno da rede.

Também foi observado que a interface permanece indisponível enquanto a comunicação IP não é restabelecida.

---

## ◐ Inferido a partir das evidências coletadas

Como a comunicação depende exclusivamente da disponibilidade da rede local, qualquer interrupção do enlace provoca perda temporária da interface de controle.

Após a recuperação da conectividade, a reconstrução completa da sessão garante que o navegador volte a representar corretamente o estado atual da mesa.

Recomenda-se:

- utilizar redes Wi-Fi estáveis;
- minimizar mudanças entre pontos de acesso durante a operação;
- evitar oscilações na infraestrutura de rede;
- monitorar continuamente o estado da conectividade durante eventos ao vivo.

---

# Grau de Confiança

| Evidência | Grau |
|-----------|------|
| Três carregamentos completos da interface | Muito Alto |
| Duas perdas de conectividade | Muito Alto |
| Duas recuperações completas da operação | Muito Alto |
| Respostas HTTP 200 após cada recuperação | Muito Alto |
| Mensagens "Connecting..." | Muito Alto |
| Mensagens "ERR_ADDRESS_UNREACHABLE" | Muito Alto |
| Reconstrução automática da interface | Alto |
| Restabelecimento automático da comunicação | Alto |
| Reconstrução completa do estado da aplicação | Alto |
| Mecanismo interno utilizado pela Ui24 para reconstrução do estado | Moderado |

---

# Limitações desta Sprint

Esta Sprint concentrou-se exclusivamente no comportamento da interface durante perdas e recuperações da conectividade.

Não foram avaliados:

- desconexão física da mesa de som;
- reinicialização da Ui24;
- alterações de firmware durante a operação;
- comportamento com múltiplos navegadores simultâneos;
- persistência de configurações durante reinicializações da mesa;
- recuperação automática após falhas de alimentação elétrica;
- mecanismos internos do protocolo WebSocket durante a reconexão.

As conclusões apresentadas limitam-se às evidências registradas nos arquivos analisados.

---

# Conclusões Técnicas

## ✔ Observado durante os testes

Foi possível confirmar que:

- a interface Web depende integralmente da conectividade IP com a Ui24;
- perdas de comunicação interrompem imediatamente a operação da interface;
- durante a indisponibilidade são exibidas mensagens de tentativa de reconexão;
- após o retorno da rede ocorre novo carregamento completo da aplicação;
- cada recuperação estabelece novas conexões TCP;
- a interface volta a sincronizar automaticamente medidores, faders e controles;
- duas recuperações completas foram observadas durante a captura.

---

## ◐ Inferido a partir das evidências coletadas

As evidências indicam que:

- a Ui24 adota um modelo de reconstrução completa da sessão após interrupções da comunicação;
- o navegador não preserva o estado operacional durante perdas prolongadas da rede;
- o estado corrente da mesa é novamente obtido após cada reconexão;
- a mesa permanece como fonte autoritativa das informações apresentadas na interface;
- esse modelo reduz inconsistências entre clientes após falhas temporárias de conectividade.

---

# Pendências para Próximas Sprints

Deverão ser investigados:

- comportamento do WebSocket durante interrupções breves;
- tempo médio necessário para recuperação completa da interface;
- persistência de parâmetros durante reinicialização da mesa;
- sincronização entre múltiplos navegadores após reconexão;
- impacto da reconexão sobre presets carregados;
- comportamento de medidores, RTA e processamentos durante falhas prolongadas;
- mecanismos internos utilizados pela Ui24 para reconstrução do estado após perda da comunicação;
- estratégias de reconexão automática aplicáveis à futura API do Audio Copilot.
