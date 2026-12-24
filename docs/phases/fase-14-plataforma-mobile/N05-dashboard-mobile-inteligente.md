# Sprint N05 — Dashboard Mobile Inteligente

**Fase:** 14 — Plataforma Mobile

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um Dashboard Mobile Inteligente que permita acompanhar, em tempo real, os principais indicadores operacionais do Audio Copilot por meio de dispositivos móveis.

O Dashboard deverá apresentar apenas as informações realmente relevantes para a operação, organizadas de forma clara, intuitiva e responsiva, permitindo que operadores e coordenadores acompanhem a saúde da sonorização mesmo estando distantes do computador principal.

---

# Visão Geral

O Dashboard Mobile representa a principal interface operacional da Plataforma Mobile.

Seu objetivo não é substituir a interface Desktop, mas oferecer uma visão resumida e inteligente da programação em andamento, priorizando informações críticas e reduzindo a necessidade de navegação durante o evento.

Toda atualização deverá ocorrer em tempo real, utilizando o Servidor Local Inteligente e a API REST Segura.

---

# Filosofia do Dashboard

O Dashboard deverá seguir o conceito de **"menos informação, mais decisão"**.

Em vez de apresentar todos os controles da mesa, a interface deverá destacar apenas os indicadores necessários para que o operador compreenda rapidamente o estado da sonorização.

Sempre que possível, o sistema deverá priorizar:

- simplicidade;
- rapidez;
- clareza;
- legibilidade;
- tomada de decisão.

---

# Painel Principal

A tela inicial poderá apresentar indicadores como:

- Health Score;
- estado geral da programação;
- status da IA;
- cena atualmente carregada;
- quantidade de alertas ativos;
- canais críticos;
- estabilidade da operação.

Esses indicadores deverão ser atualizados automaticamente.

---

# Indicadores Operacionais

O Dashboard poderá apresentar:

- canais ativos;
- canais em mute;
- canais monitorados pela IA;
- canais em atenção;
- utilização dos microfones;
- utilização dos retornos;
- quantidade de operadores conectados.

---

# Indicadores da Inteligência Artificial

O operador poderá acompanhar:

- recomendações emitidas;
- recomendações aceitas;
- intervenções automáticas;
- autonomia da IA;
- módulos ativos;
- nível de confiança das recomendações.

Esses indicadores permitirão compreender rapidamente a atuação da Inteligência Artificial.

---

# Alertas em Tempo Real

Sempre que ocorrer um evento importante, o Dashboard deverá destacar imediatamente a informação.

Exemplos:

- microfonia detectada;
- clipping;
- perda de sinal;
- cabo suspeito;
- mau contato;
- ausência de sinal;
- canal em risco;
- intervenção automática da IA.

Os alertas deverão permanecer visíveis até sua resolução ou reconhecimento pelo operador.

---

# Linha do Tempo

O Dashboard poderá apresentar uma linha do tempo resumida contendo:

- início da programação;
- troca de cenas;
- recomendações da IA;
- intervenções automáticas;
- alterações importantes;
- ocorrências críticas.

Isso permitirá compreender rapidamente a sequência dos acontecimentos.

---

# Status da Mesa

O operador poderá visualizar:

- conexão com a Ui24R;
- comunicação com o Servidor Local;
- funcionamento da API;
- sincronização dos dispositivos;
- status dos módulos internos.

Qualquer perda de comunicação deverá ser indicada imediatamente.

---

# Health Score

O Dashboard deverá apresentar o Health Score da programação em tempo real.

Além do valor numérico, poderão ser exibidos:

- tendência;
- evolução;
- fatores que influenciaram o indicador;
- justificativa para eventuais reduções.

---

# Recomendações Inteligentes

Sempre que a IA produzir uma recomendação, o Dashboard poderá exibir:

- recomendação;
- justificativa;
- nível de confiança;
- canal afetado;
- ação sugerida.

Dependendo das permissões do usuário, será possível aceitar ou rejeitar a recomendação.

---

# Personalização

Cada usuário poderá personalizar:

- indicadores exibidos;
- ordem dos painéis;
- tamanho dos cartões;
- notificações;
- tema;
- atualização automática.

Cada perfil poderá possuir um Dashboard diferente.

---

# Modo Operação

O Dashboard poderá oferecer um modo simplificado destinado ao uso durante a programação.

Nesse modo serão exibidos apenas:

- Health Score;
- alertas críticos;
- recomendações da IA;
- status da mesa;
- canais em atenção.

O objetivo será minimizar distrações durante a operação ao vivo.

---

# Modo Coordenação

Usuários com perfil de coordenação poderão visualizar informações adicionais.

Exemplos:

- estatísticas resumidas;
- desempenho da equipe;
- utilização da IA;
- estabilidade da programação;
- indicadores gerenciais.

Esse modo complementará o Dashboard Operacional.

---

# Interface

A interface deverá ser desenvolvida considerando:

- excelente legibilidade;
- operação com uma única mão;
- adaptação para smartphones e tablets;
- suporte aos modos claro e escuro;
- navegação simples;
- baixo número de toques para acessar qualquer informação.

---

# Desempenho

O Dashboard deverá:

- atualizar informações em tempo real;
- consumir pouca bateria;
- minimizar uso da rede;
- manter excelente desempenho mesmo em programações longas;
- adaptar automaticamente a frequência das atualizações conforme a qualidade da conexão.

---

# Segurança

As informações exibidas deverão respeitar o perfil do usuário autenticado.

Dependendo das permissões concedidas, determinados indicadores poderão permanecer ocultos ou em modo somente leitura.

Toda comunicação deverá ocorrer por meio de canais seguros.

---

# Auditoria

Sempre que um usuário executar alguma ação diretamente pelo Dashboard, o sistema deverá registrar:

- usuário;
- dispositivo;
- horário;
- ação realizada;
- resultado da operação.

Esses registros integrarão o sistema de auditoria do Audio Copilot.

---

# Integração com Outras Sprints

Esta Sprint utiliza:

- N01 — Servidor Local Inteligente;
- N02 — API REST Segura;
- N03 — Aplicativo Android;
- N04 — Aplicativo iOS e iPadOS.

Também consolida informações provenientes das fases:

- Monitoramento em Tempo Real;
- IA Operacional;
- IA de Engenharia de Áudio;
- Gestão e Relatórios.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- dashboards totalmente personalizáveis;
- widgets para tela inicial;
- modo TV para monitores auxiliares;
- múltiplos dashboards simultâneos;
- indicadores preditivos da IA;
- gráficos em tempo real;
- integração com smartwatches;
- painéis específicos para diferentes funções da equipe.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá disponibilizar um Dashboard Mobile Inteligente capaz de apresentar, em tempo real, os principais indicadores operacionais da sonorização em uma interface otimizada para dispositivos móveis.

O Dashboard deverá consolidar informações da mesa, da Inteligência Artificial e do sistema de monitoramento em uma experiência simples, rápida e altamente responsiva, permitindo que operadores e coordenadores acompanhem a programação de qualquer lugar da igreja.

Esta Sprint estabelece a principal interface de monitoramento móvel do Audio Copilot, oferecendo uma visão operacional clara, inteligente e orientada à tomada de decisão durante eventos ao vivo.
