# Sprint O08 — Integração com ProPresenter

**Fase:** 15 — Expansão

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver uma integração nativa entre o Audio Copilot e o ProPresenter, permitindo sincronização da programação, monitoramento da liturgia, compartilhamento de eventos e automação de funcionalidades entre as duas plataformas.

A integração deverá fornecer à Inteligência Artificial informações sobre o andamento da programação, permitindo recomendações mais precisas, contextualizadas e alinhadas ao momento do culto.

---

# Visão Geral

O ProPresenter é amplamente utilizado para gerenciamento da projeção durante cultos e eventos.

Sua integração permitirá que o Audio Copilot acompanhe em tempo real o andamento da liturgia, identificando apresentações, músicas, vídeos, leituras bíblicas, anúncios e demais momentos da programação.

Essas informações enriquecerão a análise realizada pela IA, tornando suas decisões mais inteligentes.

---

# Filosofia

O Audio Copilot deverá compreender não apenas o estado da mesa de som, mas também o contexto da programação.

Ao conhecer o momento da liturgia, a plataforma poderá antecipar comportamentos esperados, reduzir falsos alertas e oferecer recomendações muito mais relevantes.

A integração deverá preservar a autonomia do ProPresenter, funcionando como uma colaboração entre sistemas.

---

# Comunicação

A integração deverá utilizar os mecanismos oficiais disponibilizados pelo ProPresenter.

Quando disponíveis, poderão ser utilizados:

- APIs oficiais;
- WebSocket;
- eventos em tempo real;
- autenticação segura.

Toda comunicação deverá ocorrer de forma controlada e segura.

---

# Monitoramento

O Audio Copilot poderá acompanhar informações como:

- apresentação ativa;
- slide atual;
- documento aberto;
- tema utilizado;
- vídeos em reprodução;
- temporizadores;
- mensagens do operador;
- estado da conexão.

Essas informações poderão ser utilizadas pela Inteligência Artificial.

---

# Contexto da Liturgia

A integração permitirá identificar automaticamente momentos como:

- abertura;
- avisos;
- louvor;
- oração;
- leitura bíblica;
- pregação;
- Santa Ceia;
- batismo;
- apresentações especiais;
- encerramento.

Esses contextos poderão ser utilizados pela IA para adaptar seu comportamento.

---

# Sincronização de Eventos

Eventos ocorridos no ProPresenter poderão ser registrados pelo Audio Copilot.

Exemplos:

- troca de apresentação;
- mudança de slide;
- início de vídeo;
- término de vídeo;
- alteração de tema;
- início de cronômetros.

Esses registros passarão a integrar o histórico operacional.

---

# Automação

Dependendo das permissões configuradas, o Audio Copilot poderá interagir com o ProPresenter.

Exemplos:

- carregar apresentações;
- iniciar apresentações;
- avançar slides;
- retroceder slides;
- iniciar temporizadores;
- exibir mensagens autorizadas.

Todas as automações deverão ser opcionais e configuráveis.

---

# Inteligência Artificial

A IA poderá utilizar o contexto da liturgia para aprimorar suas decisões.

Exemplos:

- identificar automaticamente o início da pregação;
- reconhecer a transição entre louvor e mensagem;
- adaptar recomendações conforme o momento do culto;
- antecipar mudanças de microfones;
- ajustar o monitoramento de acordo com a programação.

As recomendações deverão considerar simultaneamente áudio, programação e contexto.

---

# Associação com Cenas

Opcionalmente, será possível associar apresentações do ProPresenter às cenas do Audio Copilot.

Exemplo:

Apresentação:

- Louvor Inicial

Cena da Mesa:

- Banda Completa

---

Apresentação:

- Pregação

Cena da Mesa:

- Púlpito

---

Apresentação:

- Avisos

Cena da Mesa:

- Microfone Sem Fio

Essa associação permitirá futuras automações.

---

# Dashboard

O Dashboard poderá apresentar informações provenientes do ProPresenter.

Exemplos:

- apresentação ativa;
- slide atual;
- etapa da liturgia;
- cronômetros;
- vídeos em reprodução;
- estado da conexão.

Esses dados complementarão os indicadores operacionais.

---

# Auditoria

Toda comunicação deverá ser registrada.

Exemplos:

- apresentações iniciadas;
- mudanças de slide;
- comandos enviados;
- comandos recebidos;
- falhas de comunicação;
- sincronizações realizadas.

Esses registros integrarão o histórico operacional.

---

# Segurança

Toda integração deverá respeitar mecanismos de autenticação e autorização.

O administrador poderá definir:

- leitura apenas;
- leitura e escrita;
- comandos permitidos;
- apresentações autorizadas;
- dispositivos autorizados.

Nenhuma ação deverá ser executada sem permissão.

---

# Explicabilidade

Sempre que uma operação não puder ser realizada, o sistema deverá informar claramente o motivo.

Exemplos:

> O ProPresenter não está conectado.

> A apresentação solicitada não foi localizada.

> O comando não é suportado pela versão instalada.

> A autenticação da integração falhou.

As mensagens deverão auxiliar o operador na resolução do problema.

---

# Integração com Outras Sprints

Esta Sprint utiliza:

- O03 — Dashboard Web Inteligente;
- O06 — Controle por Voz;
- O07 — Integração com OBS Studio.

Também integra funcionalidades das fases:

- Inteligência Artificial;
- Plataforma Mobile;
- Gestão e Relatórios;
- Monitoramento em Tempo Real.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- sincronização automática entre liturgia e cenas da mesa;
- integração com múltiplos computadores de projeção;
- suporte a playlists de apresentações;
- sincronização de cronômetros;
- controle de confidence monitor;
- integração com softwares de projeção adicionais;
- automações baseadas na programação litúrgica;
- reconhecimento inteligente de etapas do culto.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá integrar-se nativamente ao ProPresenter, permitindo acompanhar o andamento da programação, sincronizar eventos e compartilhar informações entre os sistemas.

A Inteligência Artificial deverá utilizar o contexto da liturgia para emitir recomendações mais precisas, antecipar necessidades operacionais e adaptar seu comportamento conforme cada momento da programação.

Esta Sprint amplia significativamente a consciência operacional do Audio Copilot, permitindo que a plataforma compreenda não apenas o estado do áudio, mas também o fluxo completo da programação apresentada ao público.
