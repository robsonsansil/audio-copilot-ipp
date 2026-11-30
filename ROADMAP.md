# Audio Copilot IPP

## Roadmap

Versão: 2.1

---

# Missão

Desenvolver um assistente inteligente para operação de áudio em igrejas, capaz de auxiliar o operador antes, durante e após cada programação, reduzindo erros humanos, automatizando tarefas repetitivas e monitorando continuamente a qualidade do áudio.

O operador sempre permanece no controle da mesa de som.

---

# Visão do Produto

O Audio Copilot será um copiloto inteligente para operação de áudio em igrejas.

Seu objetivo é compreender toda a programação, desde o planejamento do culto até sua execução, auxiliando o operador por meio de automações, monitoramento contínuo e inteligência artificial, mantendo sempre o operador como responsável pela decisão final.

O sistema deverá conhecer a igreja, seus equipamentos, participantes, liturgia e forma de trabalho, tornando a preparação e a operação dos eventos mais rápidas, seguras e consistentes.

---

# Princípios do Projeto

1. O operador sempre possui a decisão final.
2. A IA nunca substitui o operador.
3. Toda automação poderá ser ativada ou desativada.
4. Toda ação da IA deverá ser explicável.
5. O sistema deverá ser simples para qualquer operador utilizar.
6. O Audio Copilot será desenvolvido inicialmente para a Igreja Presbiteriana de Piracicaba.
7. Toda a arquitetura deverá permitir expansão para outras igrejas e outras mesas de som.

---

# Escopo Inicial

Primeira igreja suportada
- Igreja Presbiteriana de Piracicaba

Primeira mesa de som
- Soundcraft Ui24R

Primeira plataforma
- Windows

Primeiros usuários
- Equipe de Som da IPP

Primeiro objetivo
- Automatizar e auxiliar toda a operação da Soundcraft Ui24R durante ensaios, cultos e demais programações da igreja.

---

# Modos de Operação

- Manual (IA desligada)
- Assistido (IA apenas sugere)
- Semiautomático (IA executa ações autorizadas)
- Automático (IA controla toda a operação)
- Treinamento (IA aprende com o operador)

---

# Fase 1 - Fundação

Status: ✅ Concluída

## Objetivo

Criar toda a base técnica do projeto.

- [x] Sprint A01 - Configuração do ambiente
- [x] Sprint A02 - Estrutura inicial do projeto
- [x] Sprint A03 - Cliente inicial da Ui24R
- [x] Sprint A04 - Model Channel
- [x] Sprint A05 - Model Profile
- [x] Sprint A06 - Model Preset
- [x] Sprint A07 - Model Event
- [x] Sprint A08 - Persistência em JSON

---

# Fase 2 - Cadastro da Igreja

Status: ✅ Concluída

## Objetivo

Cadastrar todos os recursos permanentes da igreja.

- [x] Sprint B01 - Cadastro de Pessoas
- [x] Sprint B02 - Cadastro de Instrumentistas
- [x] Sprint B03 - Cadastro de Vocalistas
- [x] Sprint B04 - Cadastro de Pregadores
- [x] Sprint B05 - Cadastro de Professores da EBD
- [x] Sprint B06 - Cadastro de Instrumentos
- [x] Sprint B07 - Cadastro de Microfones
- [x] Sprint B08 - Cadastro de Retornos
- [x] Sprint B09 - Cadastro de Perfis
- [x] Sprint B10 - Cadastro de Presets
- [x] Sprint B11 - Cadastro da Mesa de Som
- [x] Sprint B12 - Cadastro dos Canais da Mesa
- [x] Sprint B13 - Cadastro de Equipamentos Extras
- [x] Sprint B14 - Cadastro de Cenas Padrão

---

# Fase 3 - Cadastro de Recursos

Status: ✅ Concluída

## Objetivo

Construir a base de dados permanente do Audio Copilot, cadastrando todas as pessoas, instrumentos, microfones, equipamentos, recursos do templo e canais disponíveis. Essas informações servirão como base para a configuração dos eventos, associação de recursos, aplicação de presets, operação da mesa de som, geração de relatórios e funcionamento da Inteligência Artificial.

- [x] Sprint C01 – Cadastro de Pessoas
- [x] Sprint C02 – Cadastro de Vocais
- [x] Sprint C03 – Cadastro de Instrumentistas
- [x] Sprint C04 – Cadastro de Instrumentos
- [x] Sprint C05 – Cadastro de Microfones
- [x] Sprint C06 – Cadastro de Equipamentos
- [x] Sprint C07 – Cadastro de Recursos do Templo
- [x] Sprint C08 – Cadastro de Canais
- [x] Sprint C09 – Biblioteca Geral

---

# Fase 4 - Planejamento das Programações

Status: ✅ Concluída

## Objetivo

Planejar toda a programação do evento, definindo participantes, liturgia, recursos de áudio e configurações que serão utilizadas durante o ensaio e o culto.

- [x] Sprint D01 - Cadastro de Programações
- [x] Sprint D02 - Cadastro de Eventos
- [x] Sprint D03 - Cadastro da Liturgia
- [x] Sprint D04 - Cadastro das Etapas da Liturgia
- [x] Sprint D05 - Seleção dos Participantes
- [x] Sprint D06 - Seleção da Banda
- [x] Sprint D07 - Seleção dos Instrumentos
- [x] Sprint D08 - Seleção dos Microfones
- [x] Sprint D09 - Seleção dos Retornos
- [x] Sprint D10 - Cadastro do Ensaio
- [x] Sprint D11 - Reutilização da Configuração do Ensaio
- [x] Sprint D12 - Checklist Pré-Culto

---

# Fase 5 - UX e Design

Status: ✅ Concluída

## Objetivo

Projetar toda a experiência de utilização do Audio Copilot, definindo a identidade visual, os fluxos operacionais, a interação entre operador e Inteligência Artificial, os protótipos das interfaces, os padrões de usabilidade e o Design System que servirão de base para toda a implementação do sistema.

- [x] Sprint E01 - Identidade Visual
- [x] Sprint E02 - Logo do Audio Copilot
- [x] Sprint E03 - Paleta de Cores
- [x] Sprint E04 - Protótipo da Tela Principal
- [x] Sprint E05 – Protótipo da Programação Técnica
- [x] Sprint E06 – Protótipo da Configuração do Evento
- [x] Sprint E07 – Protótipo da Preparação do Evento
- [x] Sprint E08 - Protótipo do Console de Operação
- [x] Sprint E09 - Protótipo do Painel da IA
- [x] Sprint E10 - Protótipo Mobile
- [x] Sprint E11 - Testes de Usabilidade
- [x] Sprint E12 - Design System
- [x] Sprint E13 - Protótipo do Sistema de Gravação e Replay
- [x] Sprint E14 - Protótipo do Cadastro de Recursos

---

# Fase 6 - Console Inteligente

Status: ✅ Concluída

## Objetivo

Criar a principal interface de operação do Audio Copilot.

- [x] Sprint F01 - Arquitetura do Console Inteligente
- [x] Sprint F02 - Dashboard Operacional
- [x] Sprint F03 - Medidores em Tempo Real
- [x] Sprint F04 - Painel da Liturgia
- [x] Sprint F05 - Motor de Inteligência Operacional
- [x] Sprint F06 - Histórico de Alterações
- [x] Sprint F07 - Destaque Visual das Alterações da IA
- [x] Sprint F08 - Modo Ensaio
- [x] Sprint F09 - Modo Culto
- [x] Sprint F10 - Modo Técnico

---

# Fase 7 - Captura e Gerenciamento de Áudio

Status: ✅ Concluída

## Objetivo

Implementar o subsistema responsável pela captura, reprodução, gerenciamento e análise de gravações de áudio, integrando-as aos eventos do Audio Copilot para apoiar ensaios, cultos, manutenção, aprendizado da IA e documentação técnica.

- [x] Sprint G01 - Sistema de Gravação
- [x] Sprint G02 - Sessão de Gravação
- [x] Sprint G03 - Gerenciamento de Buffer
- [x] Sprint G04 - Marcadores
- [x] Sprint G05 - Reprodução Inteligente
- [x] Sprint G06 - Exportação
- [x] Sprint G07 - Biblioteca de Áudios
- [x] Sprint G08 - Integração com IA
- [x] Sprint G09 - Comparação de Gravações
- [x] Sprint G10 - Relatórios de Áudio

---

# Fase 8 - Motor do Audio Copilot

Status: ✅ Concluída

## Objetivo

Construir toda a lógica interna do sistema, independente da mesa de som.

- [x] Sprint H01 - Gerenciador de Eventos
- [x] Sprint H02 - Gerenciador de Programações
- [x] Sprint H03 - Gerenciador de Liturgia
- [x] Sprint H04 - Gerenciador de Cenas
- [x] Sprint H05 - Motor de Regras
- [x] Sprint H06 - Motor de Alertas
- [x] Sprint H07 - Gerenciador de Estado da Operação
- [x] Sprint H08 - Sistema de Logs
- [x] Sprint H09 - Scheduler de Eventos
- [x] Sprint H10 - API Interna

---

# Fase 9 - Engenharia Reversa da Ui24R e Especificação da API

Status: ✅ Concluída

## Objetivo

Realizar a engenharia reversa completa da Soundcraft Ui24R, documentando toda a arquitetura de comunicação entre a interface web e a mesa de som, desde a inicialização da conexão até o comportamento individual de cada recurso operacional.

O objetivo desta fase não é apenas compreender o funcionamento da interface web, mas produzir uma **especificação técnica completa da API de comunicação da Ui24R**, que servirá como base para o desenvolvimento do módulo de integração do **Audio Copilot IPP**.

Ao final desta fase, toda a comunicação entre o Audio Copilot e a Ui24R deverá estar completamente documentada, permitindo implementar uma integração robusta, bidirecional e independente da interface web original.

Toda Sprint desta fase deverá documentar registrando todas as informações relevantes observadas durante os testes, sempre que aplicável:

- arquitetura da comunicação;
- protocolo utilizado;
- inicialização da conexão;
- autenticação;
- WebSocket e fluxo de mensagens;
- endpoints e portas utilizadas;
- handshake;
- heartbeat (Ping/Pong);
- estrutura dos pacotes;
- parâmetros identificados;
- eventos gerados;
- sincronização entre clientes;
- broadcast de alterações;
- formato dos dados;
- tipos de parâmetros;
- limites dos valores;
- frequência de atualização;
- latência;
- tempo de resposta;
- comportamento em caso de reconexão;
- impacto da alteração na mesa;
- implicações para a API do Audio Copilot;
- recomendações de implementação.

Cada Sprint deverá produzir uma documentação técnica suficientemente detalhada para permitir a implementação do respectivo recurso sem necessidade de novas capturas de rede.

---

## Estrutura padrão de cada Sprint

Cada Sprint desta fase deverá seguir, preferencialmente, a seguinte estrutura:

1. Objetivo
2. Ambiente de testes
3. Cenário de captura
4. Arquitetura observada
5. Protocolo de comunicação
6. Capturas realizadas (Wireshark)
7. Estrutura das mensagens
8. Parâmetros identificados
9. Fluxo de comunicação
10. Sincronização entre clientes
11. Desempenho (latência, frequência e tempo de resposta)
12. Impacto para a API do Audio Copilot
13. Conclusões técnicas

---

## Sprints

- [x] Sprint I00 - Arquitetura Geral da Comunicação da Ui24R
- [x] Sprint I01 - Inicialização da Ui24R
- [x] Sprint I02 - Carregamento da Interface Web
- [x] Sprint I03 - Reconexão da Interface
- [x] Sprint I04 - Fader de Canal
- [x] Sprint I05 - Mute / Unmute
- [x] Sprint I06 - Gain
- [x] Sprint I07 - Pan
- [x] Sprint I08 - Equalizador (EQ)
- [x] Sprint I09 - Compressor
- [x] Sprint I10 - Gate
- [x] Sprint I11 - Auxiliares (Aux Sends)
- [x] Sprint I12 - Efeitos (FX)
- [x] Sprint I13 - Cenas (Shows)
- [x] Sprint I14 - Presets
- [x] Sprint I15 - RTA e Medidores
- [x] Sprint I16 - Configurações Gerais
- [x] Sprint I17 - Sincronização entre Navegadores
- [x] Sprint I18 - Reconexão Automática
- [x] Sprint I19 - Medidores em Tempo Real
- [x] Sprint I20 - Alterações Externas

---

## Resultado Esperado

Ao término desta fase, o projeto deverá possuir uma documentação técnica completa da comunicação da Ui24R, incluindo:

- arquitetura da comunicação;
- especificação do protocolo;
- documentação das mensagens trocadas;
- estrutura dos parâmetros;
- comportamento funcional e técnico de todos os recursos da mesa;
- tempos de resposta;
- frequência das mensagens;
- comportamento em múltiplos clientes;
- especificação funcional e técnica da futura API do Audio Copilot IPP.

Esta documentação será considerada a referência oficial para o desenvolvimento do módulo de integração da Ui24R e sustentará as próximas fases do projeto, especialmente as relacionadas à operação em tempo real, automação, inteligência artificial e monitoramento contínuo.

---

# Fase 10 - Operação ao Vivo

Status: ✅ Concluída

## Objetivo

Desenvolver os recursos que permitirão ao Audio Copilot IPP atuar como um assistente operacional durante eventos ao vivo, acompanhando continuamente a programação, monitorando o estado da Soundcraft Ui24R e auxiliando o operador na tomada de decisões em tempo real.

Ao final desta fase, o sistema deverá ser capaz de acompanhar toda a liturgia, identificar automaticamente o contexto operacional de cada momento do evento, sugerir ou executar ações previamente configuradas, registrar todas as alterações realizadas durante a operação e permitir que o operador assuma manualmente o controle da mesa sempre que necessário.

As funcionalidades desta fase deverão priorizar a redução da carga cognitiva do operador, aumentando a segurança operacional, a padronização dos procedimentos e a rapidez na execução das tarefas durante cultos, eventos e transmissões ao vivo.

Cada Sprint desta fase deverá documentar, sempre que aplicável:
- fluxo operacional da funcionalidade;
- comportamento esperado durante eventos ao vivo;
- integração com a API Ui24R;
- sincronização entre interface e mesa;
- regras de automação;
- prioridades entre ações automáticas e manuais;
- mecanismos de confirmação quando necessários;
- registro das ações executadas;
- impacto sobre a experiência do operador;
- requisitos para futuras funcionalidades de inteligência artificial.

## Estrutura padrão de cada Sprint

1. Objetivo
2. Cenário Operacional
3. Fluxo de Funcionamento
4. Interface do Operador
5. Regras de Operação
6. Integração com a API Ui24R
7. Comportamento em Tempo Real
8. Registro das Operações
9. Impacto para o Audio Copilot
10. Conclusões Técnicas


## Sprints

- [x] Sprint J01 - Navegação pela Liturgia
- [x] Sprint J02 - Aplicação Automática de Cenas
- [x] Sprint J03 - Controle Inteligente dos Microfones
- [x] Sprint J04 - Controle Inteligente dos Instrumentos
- [x] Sprint J05 - Controle dos Retornos
- [x] Sprint J06 - Sugestão de Mudança de Cena
- [x] Sprint J07 - Alertas Operacionais
- [x] Sprint J08 - Registro das Alterações
- [x] Sprint J09 - Histórico em Tempo Real
- [x] Sprint J10 - Botão "Assumir Controle Manual"

---

# Fase 11 - IA Operacional

Status: ✅ Concluída

## Objetivo

Auxiliar o operador na condução da programação.

- [x] Sprint K01 - Sugestão Automática de Presets
- [x] Sprint K02 - Sugestão de Cenas
- [x] Sprint K03 - Acompanhamento da Liturgia
- [x] Sprint K04 - Lembretes Inteligentes
- [x] Sprint K05 - Identificação de Problemas
- [x] Sprint K06 - Aprendizado Baseado no Histórico
- [x] Sprint K07 - Recomendações Durante o Evento
- [x] Sprint K08 - IA Explicável
- [x] Sprint K09 - Modos da IA

---

# Fase 12 - IA de Engenharia de Áudio

Status: ✅ Concluída

## Objetivo

Desenvolver um sistema de Inteligência Artificial capaz de atuar como um Engenheiro de Áudio Virtual, monitorando continuamente toda a operação da Soundcraft Ui24R, analisando a qualidade do áudio em tempo real, identificando anomalias, compreendendo seu contexto operacional e auxiliando o operador através de diagnósticos, recomendações e intervenções inteligentes.

Nesta fase, o Audio Copilot deixa de atuar apenas como um assistente operacional e passa a compreender o comportamento do sistema de sonorização, antecipando problemas antes que eles afetem a qualidade do áudio.

Sempre que autorizado pelo operador, a IA poderá executar intervenções automáticas, graduais e controladas, limitadas exclusivamente ao recurso envolvido, preservando a estabilidade da operação e mantendo o operador como autoridade máxima sobre toda a sonorização.

---

## Visão Geral da Fase

A Fase 12 representa a evolução do Audio Copilot para um sistema de engenharia de áudio inteligente.

Durante toda a operação, a Inteligência Artificial realizará monitoramento contínuo dos sinais da mesa, analisando níveis, dinâmica, espectro de frequências, comportamento dos canais, funcionamento dos processadores internos e o estado geral da sonorização.

Diferentemente de sistemas baseados apenas em regras fixas, a IA deverá compreender o contexto operacional de cada situação. Isso inclui reconhecer mudanças de locutores, diferenças entre perfis vocais, alterações na dinâmica dos instrumentos, condições de operação da mesa e o comportamento histórico de cada canal.

A partir dessas informações, o sistema deverá identificar tendências, prever possíveis falhas e agir preventivamente sempre que possível.

Entre as situações monitoradas estarão:

- tendência de microfonia;
- clipping;
- plosivas (P/B);
- variações abruptas de ganho;
- mudanças de perfil vocal;
- ausência de sinal;
- cabos defeituosos;
- mau contato;
- desequilíbrio entre instrumentos;
- problemas na equalização;
- funcionamento dos compressores e gates;
- estabilidade dos retornos de palco;
- saúde operacional da Soundcraft Ui24R.

Quando uma condição anormal for identificada, a IA deverá classificar sua gravidade, explicar sua provável causa, registrar o ocorrido e recomendar a ação mais adequada.

Nas situações previamente autorizadas pelo operador, o Audio Copilot poderá realizar intervenções inteligentes e graduais, atuando apenas sobre o recurso diretamente relacionado ao problema, monitorando continuamente os resultados e interrompendo automaticamente qualquer ação caso a condição seja normalizada ou apresente comportamento inesperado.

Toda atuação automática deverá ser transparente, rastreável, reversível e registrada em histórico, garantindo total supervisão humana durante toda a operação.

---

## Resultado Esperado

Ao término desta fase, o Audio Copilot deverá ser capaz de atuar como um Engenheiro de Áudio Virtual, monitorando continuamente toda a operação da Soundcraft Ui24R e auxiliando o operador na manutenção da qualidade sonora em tempo real.

O sistema deverá compreender o comportamento dos canais, reconhecer padrões operacionais, identificar alterações de contexto, aprender com o histórico de utilização e antecipar problemas antes que eles sejam perceptíveis ao operador ou à congregação.

Além da capacidade de diagnóstico, o Audio Copilot deverá fornecer recomendações técnicas fundamentadas e, quando autorizado, executar intervenções inteligentes, graduais e limitadas ao recurso afetado, buscando preservar a estabilidade da sonorização sem interferir desnecessariamente na operação.

Todas as decisões deverão ser explicáveis, registradas em histórico e passíveis de auditoria, permitindo ao operador compreender os motivos de cada recomendação ou intervenção realizada.

Ao final desta fase, o Audio Copilot estará apto a atuar como um verdadeiro engenheiro de áudio virtual, combinando monitoramento contínuo, aprendizado adaptativo, diagnóstico inteligente, prevenção de falhas e correções assistidas, estabelecendo as bases para as futuras fases de automação avançada e operação autônoma do sistema de sonorização.

- [x] Sprint L01 - Detecção Inteligente de Microfonia
- [x] Sprint L02 - Correção Inteligente de Microfonia
- [x] Sprint L03 - Controle Adaptativo de Ganho
- [x] Sprint L04 - Equalização Adaptativa
- [x] Sprint L05 - Balanceamento Inteligente da Banda
- [x] Sprint L06 - Detecção Inteligente de Plosivas (P/B)
- [x] Sprint L07 - Detecção Inteligente de Clipping
- [x] Sprint L08 - Detecção Inteligente de Cabos Defeituosos
- [x] Sprint L09 - Detecção Inteligente de Mau Contato
- [x] Sprint L10 - Detecção Inteligente de Ausência de Sinal
- [x] Sprint L11 - Monitor Inteligente de Saúde da Mesa
- [x] Sprint L12 - Recomendações Inteligentes de Correção
- [x] Sprint L13 - Gerenciamento da Autonomia da IA

---

# Fase 13 - Gestão e Relatórios

Status: ✅ Concluída

## Objetivo

Registrar, organizar e disponibilizar todo o histórico operacional do Audio Copilot, permitindo consultas, auditorias, análises estatísticas e geração de relatórios inteligentes que auxiliem a evolução contínua da equipe de sonorização.

---

## Visão Geral da Fase

Durante cada programação, o Audio Copilot produz uma grande quantidade de informações.

Esses dados incluem configurações utilizadas, alterações realizadas, recomendações emitidas, intervenções automáticas, eventos detectados, métricas operacionais e indicadores de desempenho.

A Fase 13 tem como objetivo transformar esse conjunto de informações em conhecimento útil para operadores, líderes do ministério de louvor e equipes técnicas.

Os registros deverão permitir consultas históricas, comparação entre eventos, acompanhamento da evolução da operação e geração de relatórios detalhados que apoiem a tomada de decisões e o planejamento de melhorias.

## Resultado Esperado

---

Ao término desta fase, o Audio Copilot deverá ser capaz de registrar integralmente todo o histórico operacional da sonorização, produzir estatísticas consolidadas, gerar relatórios técnicos e inteligentes, exportar dados para ferramentas externas e fornecer uma visão histórica completa da operação da igreja.

- [x] Sprint M01 — Histórico Inteligente de Eventos
- [x] Sprint M02 — Histórico de Programações
- [x] Sprint M03 — Histórico de Configurações
- [x] Sprint M04 — Auditoria de Alterações
- [x] Sprint M05 — Geração Inteligente de Relatórios PDF
- [x] Sprint M06 — Estatísticas Operacionais
- [x] Sprint M07 — Exportação e Integração de Dados
- [x] Sprint M08 — Relatório Inteligente Pós-Programação

---

# Fase 14 - Plataforma Mobile

Status: ✅ Concluída

## Objetivo

Desenvolver a Plataforma Mobile do Audio Copilot, permitindo que operadores, técnicos e coordenadores acompanhem e interajam remotamente com a aplicação por meio de dispositivos móveis.

A plataforma deverá oferecer monitoramento em tempo real, consulta às informações operacionais, recebimento de notificações inteligentes e execução de ações autorizadas, sempre respeitando os níveis de permissão definidos para cada usuário.

O objetivo desta fase é ampliar a mobilidade da equipe técnica, tornando o Audio Copilot acessível em qualquer lugar da igreja, sem comprometer a segurança, a estabilidade e a confiabilidade da operação.

---

## Visão Geral da Fase

A Plataforma Mobile representa a expansão natural do Audio Copilot para além do computador principal de operação.

Por meio de um servidor local e de uma API segura, será possível conectar dispositivos Android, iPhone e iPad à aplicação, permitindo acompanhar indicadores em tempo real, consultar históricos, visualizar dashboards, receber notificações inteligentes e executar ações remotas autorizadas.

A plataforma deverá oferecer uma experiência otimizada para dispositivos móveis, disponibilizando apenas as informações e funcionalidades relevantes para cada perfil de usuário.

Todos os acessos deverão respeitar mecanismos de autenticação, autorização, auditoria e rastreabilidade, garantindo que qualquer operação remota seja registrada e executada com segurança.

---

## Resultado Esperado

Ao término desta fase, o Audio Copilot deverá disponibilizar uma plataforma móvel completa, composta por um servidor local, uma API de integração segura e aplicativos nativos para Android e iOS.

Os usuários deverão ser capazes de acompanhar a operação em tempo real, consultar informações históricas, visualizar dashboards, receber notificações inteligentes e executar comandos autorizados diretamente pelo dispositivo móvel.

A Plataforma Mobile deverá funcionar como uma extensão natural da aplicação principal, preservando desempenho, segurança, rastreabilidade, confiabilidade e total integração com todas as funcionalidades desenvolvidas nas fases anteriores do projeto.

- [x] Sprint N01 - Servidor Local
- [x] Sprint N02 - API REST
- [x] Sprint N03 - Aplicativo Android
- [x] Sprint N04 - Aplicativo iPhone/iPad
- [x] Sprint N05 - Dashboard Mobile
- [x] Sprint N06 - Notificações Push

---

# Fase 15 — Expansão

Status: ✅ Concluída

---

# Objetivo

Expandir o ecossistema do Audio Copilot, permitindo sua utilização em diferentes igrejas, equipamentos, plataformas e sistemas externos.

Esta fase consolida o Audio Copilot como uma plataforma aberta, interoperável e escalável, preparada para atender organizações de diferentes portes e integrar-se ao ecossistema de tecnologias utilizadas em sonorização, transmissão e automação de eventos.

---

# Visão Geral da Fase

Após a conclusão das fases anteriores, o Audio Copilot estará apto a operar de forma completa em um ambiente local, oferecendo monitoramento inteligente, automação, Inteligência Artificial, operação remota e gestão operacional.

A Fase 15 amplia esse cenário, permitindo que a plataforma ultrapasse os limites de uma única instalação e passe a operar em múltiplas igrejas, diferentes modelos de mesas de som e diversas soluções utilizadas durante eventos ao vivo.

Também serão disponibilizados mecanismos de integração para aplicações de terceiros, armazenamento em nuvem, compartilhamento de conhecimento técnico e novas formas de interação entre operadores e o sistema.

O foco desta fase é transformar o Audio Copilot em uma plataforma extensível, preparada para crescer continuamente sem comprometer a segurança, a estabilidade e a filosofia construída ao longo das fases anteriores.

---

# Resultado Esperado

Ao término desta fase, o Audio Copilot deverá estar preparado para operar em ambientes distribuídos, suportando múltiplas igrejas, diferentes fabricantes de mesas de som, aplicações móveis, plataformas web e sistemas externos de áudio, vídeo e iluminação.

A plataforma deverá oferecer mecanismos seguros de integração, compartilhamento de recursos, armazenamento em nuvem e comunicação com softwares de terceiros, preservando a identidade operacional, a rastreabilidade e a Inteligência Artificial desenvolvidas ao longo do projeto.

Esta fase estabelece as bases para que o Audio Copilot evolua de uma solução local para uma plataforma completa de engenharia de áudio, preparada para adoção em diferentes organizações e cenários de operação.

- [x] Sprint O01 - Multi-Igrejas
- [x] Sprint O02 - Suporte a Múltiplas Mesas de Som
- [x] Sprint O03 - Dashboard Web Inteligente
- [x] Sprint O04 - Compartilhamento Inteligente de Presets
- [x] Sprint O05 - Backup Inteligente em Nuvem
- [x] Sprint O06 - Controle por Voz
- [x] Sprint O07 - Integração com OBS Studio
- [x] Sprint O08 - Integração com ProPresenter
- [x] Sprint O09 - Integração com Sistemas de Iluminação
- [x] Sprint O10 - Plataforma para Desenvolvedores

---

# Ideias Futuras

- Multi-igrejas
- Multi-mesas de som
- Aplicativo Android
- Aplicativo iOS
- Controle por voz
- Integração com OBS
- Integração com ProPresenter
- Integração com sistemas de iluminação
- Backup automático na nuvem

---

# Histórico

## v0.1.0

- Criação do projeto
- Estrutura inicial
- Primeiro Model (Channel)


# Fluxo de Operação

Durante a Semana
- Cadastro da programação.
- Cadastro da liturgia.
- Escala da banda.
- Escala dos participantes.
- Seleção dos instrumentos.
- Seleção dos microfones.
- Seleção dos retornos.

Ensaio
- Aplicação automática da configuração.
- Ajustes finos realizados pelo operador.
- Aprendizado da IA com os ajustes.
- Salvamento da configuração do ensaio.

Antes do Culto
- Reutilizar a configuração do ensaio.
- Confirmar participantes.
- Confirmar pregador.
- Confirmar banda.
- Confirmar instrumentos.
- Confirmar microfones.

Durante o Culto
- A IA acompanha toda a liturgia e auxilia o operador.

Exemplos:
- lembrar de abrir o microfone sem fio para perguntas ou orações;
- sugerir mutar a banda após o último cântico;
- lembrar de reabrir a banda para o hino final;
- aplicar cenas automaticamente;
- monitorar clipping;
- monitorar riscos de microfonia;
- ajustar níveis de voz quando autorizado;
- monitorar ruídos e falhas;
- detectar cabos e conectores com problemas;
- registrar todas as alterações realizadas.

Após o Culto
- Gerar relatório.
- Salvar histórico.
- Atualizar estatísticas.
- Registrar sugestões para o próximo evento.
- Alimentar o aprendizado da IA.

---

# Ciclo de Operação

Planejamento
↓
Ensaio
↓
Aprendizado da IA
↓
Culto
↓
Monitoramento
↓
Relatório
↓
Aprendizado para o próximo evento

---

# Objetivo Final

O Audio Copilot deverá ser capaz de:

- Planejar uma programação completa.
- Auxiliar durante o ensaio.
- Configurar automaticamente a mesa.
- Acompanhar a liturgia em tempo real.
- Monitorar continuamente a qualidade do áudio.
- Explicar todas as ações realizadas pela IA.
- Permitir que o operador assuma o controle a qualquer momento.
- Aprender continuamente com a equipe de áudio.
- Tornar a operação mais segura, eficiente e consistente.

---

# Visão de Longo Prazo

O Audio Copilot não será apenas um software para controlar uma mesa de som.

Ele será um verdadeiro copiloto da operação de áudio da igreja.

Seu papel será compreender a programação, a liturgia, os participantes, os equipamentos e a mesa de som, auxiliando o operador em todas as etapas da operação, desde o planejamento até a análise pós-evento.

O objetivo não é substituir o operador, mas permitir que ele concentre sua atenção na qualidade da adoração e da mensagem, enquanto o Audio Copilot cuida das tarefas repetitivas, reduz os erros humanos, monitora a saúde do sistema de áudio e fornece suporte inteligente durante toda a programação.

---

# Arquitetura do Sistema

O Audio Copilot será desenvolvido em módulos independentes para facilitar manutenção, testes e futuras expansões.

Principais módulos:

- Cadastro
- Planejamento
- Motor do Audio Copilot
- Comunicação com a Mesa
- Interface do Operador
- Inteligência Artificial
- Monitoramento
- Relatórios
- Plataforma Mobile

# Estrutura Inicial do Projeto

src/

├── ai/
├── clients/
├── config/
├── controllers/
├── models/
├── repositories/
├── rules/
├── services/
├── ui/
├── utils/
└── main.py

---

# Ambiente de Desenvolvimento

Desenvolvimento:
- Windows 11
- Visual Studio Code
- Python 3.14
- Git
- GitHub

Hardware de produção:
- Soundcraft Ui24R
- Notebook Windows
- Rede local da igreja

---

# Tecnologias

Linguagem
- Python

Interface
- Flet (inicialmente)
- Interface Web (futuro)

Persistência
- JSON
- SQLite (futuro)

Comunicação
- WebSocket
- REST API

Controle de versão
- Git
- GitHub

Editor
- Visual Studio Code

Sistema Operacional
- Windows 11

---

# Metas das Versões

v0.1
- Estrutura inicial do projeto

v0.2
- Modelos de dados

v0.3
- Persistência

v0.4
- Cadastro da igreja

v0.5
- Planejamento dos eventos

v0.6
- Interface inicial

v0.7
- Console inteligente

v0.8
- Integração com a Ui24R

v0.9
- Operação em tempo real

v1.0
Primeira operação completa durante um culto da Igreja Presbiteriana de Piracicaba.

v2.0
Primeira IA operacional funcionando durante um culto.

v3.0
Primeira versão comercial do Audio Copilot.

---

# Filosofia do Projeto

O Audio Copilot não tem como objetivo substituir o operador de áudio.

Seu propósito é atuar como um copiloto inteligente, reduzindo tarefas repetitivas, diminuindo erros humanos e oferecendo suporte técnico durante toda a operação.

Toda decisão importante continuará pertencendo ao operador.

A inteligência artificial deverá atuar de forma transparente, explicando suas recomendações e permitindo que qualquer ação automática seja autorizada, desfeita ou desativada.

O sucesso do projeto será medido não pela quantidade de automações implementadas, mas pela confiança que o operador terá em trabalhar ao lado do Audio Copilot.