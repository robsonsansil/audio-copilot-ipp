# Sprint O09 — Integração com Sistemas de Iluminação

**Fase:** 15 — Expansão

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver mecanismos de integração entre o Audio Copilot e sistemas profissionais de iluminação, permitindo compartilhamento de informações, sincronização de eventos e automações autorizadas entre áudio e iluminação.

A integração deverá ampliar a percepção operacional da Inteligência Artificial, permitindo considerar também o estado da iluminação ao emitir recomendações e executar funcionalidades automatizadas.

---

# Visão Geral

Os sistemas de iluminação desempenham papel fundamental na experiência visual de cultos, eventos e apresentações.

Ao integrar essas plataformas ao Audio Copilot, será possível compartilhar informações sobre o andamento da programação, cenas ativas e eventos operacionais, criando uma visão unificada da produção.

Essa integração não substituirá o operador de iluminação, mas permitirá colaboração entre os diferentes sistemas envolvidos na operação.

---

# Filosofia

Cada sistema deverá permanecer responsável por sua área de atuação.

O Audio Copilot não deverá assumir o papel de console de iluminação.

Seu objetivo será compreender o contexto visual da programação, compartilhar informações relevantes e colaborar com os demais sistemas da produção.

Toda automação deverá ser opcional, configurável e supervisionada pelo operador.

---

# Compatibilidade

A arquitetura deverá permitir integração com diferentes fabricantes e plataformas de iluminação.

Exemplos:

- GrandMA;
- ChamSys MagicQ;
- Avolites;
- ETC EOS;
- Onyx;
- Hog;
- QLC+;
- outras plataformas compatíveis.

Novos sistemas poderão ser incorporados futuramente por meio de adaptadores específicos.

---

# Comunicação

Sempre que possível, deverão ser utilizados protocolos oficiais e padronizados.

Exemplos:

- APIs oficiais;
- WebSocket;
- TCP/IP;
- OSC (Open Sound Control);
- MIDI;
- Art-Net;
- sACN (Streaming ACN);
- protocolos disponibilizados pelos fabricantes.

Toda comunicação deverá ocorrer de forma autenticada e segura.

---

# Monitoramento

O Audio Copilot poderá acompanhar informações como:

- console conectada;
- show ativo;
- cue atual;
- cena ativa;
- estado da conexão;
- execução de sequências;
- alterações de programação.

Essas informações poderão ser utilizadas pela Inteligência Artificial.

---

# Sincronização de Eventos

Eventos provenientes da iluminação poderão ser registrados pelo Audio Copilot.

Exemplos:

- mudança de cue;
- carregamento de cena;
- início de sequência;
- término de sequência;
- alterações de programação.

Esses eventos integrarão o histórico operacional.

---

# Associação com Cenas

Opcionalmente, será possível associar cenas do Audio Copilot às cenas da iluminação.

Exemplo:

Cena do Audio Copilot:

- Louvor

Cena da Iluminação:

- Banda

---

Cena do Audio Copilot:

- Pregação

Cena da Iluminação:

- Púlpito

---

Cena do Audio Copilot:

- Avisos

Cena da Iluminação:

- Geral

Essa associação facilitará sincronizações futuras.

---

# Inteligência Artificial

A IA poderá utilizar informações da iluminação para compreender melhor o contexto da programação.

Exemplos:

- identificar automaticamente mudanças entre momentos da liturgia;
- antecipar alterações de cena;
- reduzir recomendações desnecessárias durante transições rápidas;
- sincronizar sugestões com o estado visual da programação.

A iluminação passará a representar mais uma fonte de contexto para a tomada de decisões.

---

# Automações

Dependendo das permissões configuradas, o Audio Copilot poderá solicitar ações ao sistema de iluminação.

Exemplos:

- carregar uma cue;
- iniciar uma sequência;
- executar uma cena;
- ativar um efeito previamente autorizado.

Todas as automações deverão ser opcionais e configuráveis.

---

# Dashboard

O Dashboard poderá apresentar informações provenientes da iluminação.

Exemplos:

- sistema conectado;
- cena atual;
- cue ativa;
- estado da comunicação;
- alertas da integração.

Esses indicadores complementarão a visão operacional do evento.

---

# Segurança

Toda integração deverá respeitar mecanismos de autenticação e autorização.

O administrador poderá definir:

- acesso somente leitura;
- leitura e controle;
- comandos permitidos;
- dispositivos autorizados;
- horários permitidos para automações.

Nenhuma operação deverá ser executada sem autorização.

---

# Auditoria

Toda comunicação deverá ser registrada.

Exemplos:

- conexão estabelecida;
- comandos enviados;
- comandos recebidos;
- mudanças de cena;
- falhas de comunicação;
- sincronizações realizadas.

Esses registros integrarão o histórico operacional.

---

# Explicabilidade

Sempre que uma operação não puder ser realizada, o sistema deverá informar claramente o motivo.

Exemplos:

> O sistema de iluminação não está conectado.

> A cue solicitada não existe.

> O protocolo configurado não suporta esta operação.

> O operador de iluminação desabilitou comandos remotos.

As mensagens deverão auxiliar na identificação do problema.

---

# Integração com Outras Sprints

Esta Sprint utiliza:

- O02 — Suporte a Múltiplas Mesas de Som;
- O03 — Dashboard Web Inteligente;
- O07 — Integração com OBS Studio;
- O08 — Integração com ProPresenter.

Também amplia as funcionalidades desenvolvidas nas fases de Inteligência Artificial, Plataforma Mobile e Gestão Operacional.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- sincronização automática entre áudio e iluminação;
- integração com múltiplas mesas de iluminação;
- automações baseadas em eventos da IA;
- controle de equipamentos DMX inteligentes;
- integração com sistemas de automação predial;
- suporte a efeitos sincronizados com música;
- integração com softwares de programação visual;
- sincronização com equipamentos de vídeo e LED Wall.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá integrar-se aos principais sistemas de iluminação utilizados em ambientes profissionais, permitindo monitoramento, sincronização de eventos e automações autorizadas.

A plataforma deverá ampliar sua consciência operacional ao considerar também o contexto visual da programação, fornecendo uma visão integrada da produção e permitindo que áudio, vídeo, projeção e iluminação compartilhem informações de forma segura, sincronizada e inteligente.

Esta Sprint consolida o Audio Copilot como uma plataforma capaz de compreender o ecossistema completo de uma produção ao vivo, fortalecendo a colaboração entre diferentes áreas técnicas sem substituir a autonomia de cada sistema especializado.
