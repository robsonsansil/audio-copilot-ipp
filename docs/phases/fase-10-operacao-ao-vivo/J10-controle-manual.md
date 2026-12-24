# Sprint J10 — Assumir Controle Manual

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver um mecanismo que permita ao operador assumir imediatamente o controle total da operação, suspendendo temporariamente todas as ações assistidas pelo Audio Copilot, sempre que julgar necessário.

O objetivo desta Sprint não é desativar permanentemente o sistema, mas oferecer uma forma rápida, segura e previsível de interromper qualquer auxílio inteligente durante situações que exijam intervenção exclusivamente humana.

O recurso deverá garantir que o operador mantenha autoridade absoluta sobre a mesa de som em qualquer circunstância.

---

# Visão Geral

Embora o Audio Copilot seja projetado para atuar como um copiloto inteligente, existem situações em que o operador pode desejar conduzir toda a operação manualmente.

Exemplos:

- eventos não planejados;
- mudanças repentinas na programação;
- apresentações especiais;
- testes de equipamentos;
- treinamento de novos operadores;
- manutenção da mesa;
- investigação de problemas técnicos;
- preferência operacional do técnico de áudio.

Nesses casos, o operador deverá poder suspender imediatamente qualquer assistência automática do sistema.

---

# Filosofia de Funcionamento

O Audio Copilot nunca deverá competir pelo controle da Soundcraft Ui24R.

Em qualquer momento da operação, a decisão do operador deverá prevalecer.

Ao assumir o controle manual:

- nenhuma alteração será aplicada automaticamente;
- nenhuma sugestão interromperá a operação;
- nenhum ajuste será enviado à mesa sem autorização explícita.

O sistema continuará monitorando a operação, mas deixará de interferir no fluxo de trabalho.

---

# Modos de Operação

O sistema poderá operar em diferentes modos.

| Modo | Descrição |
|-------|-----------|
| Assistido | Audio Copilot acompanha a operação e apresenta sugestões. |
| Manual | O operador assume completamente a operação. |
| Observação | O sistema apenas monitora e registra eventos, sem emitir recomendações. |
| Diagnóstico | Monitoramento ampliado para análise técnica e depuração. |

A troca entre os modos deverá ocorrer instantaneamente.

---

# Funcionamento do Controle Manual

Ao ativar o modo manual, o Audio Copilot deverá:

- cancelar sugestões pendentes;
- interromper recomendações automáticas;
- suspender mudanças de cena sugeridas;
- interromper possíveis automações futuras;
- continuar registrando todas as alterações realizadas;
- manter o monitoramento da comunicação com a Ui24R.

Nenhuma informação deverá ser perdida durante esse período.

---

# Monitoramento Durante o Controle Manual

Mesmo com o controle manual ativo, o sistema continuará acompanhando:

- movimentação dos faders;
- alterações de ganho;
- mute e unmute;
- mudanças de cena;
- alterações externas;
- atividade dos medidores;
- clipping;
- comunicação WebSocket;
- estabilidade da conexão.

Esses dados continuarão alimentando o histórico operacional.

---

# Retorno ao Modo Assistido

Quando o operador decidir retornar ao modo assistido, o Audio Copilot deverá:

1. verificar o estado atual da mesa;
2. sincronizar completamente sua base de dados;
3. identificar alterações realizadas durante o período manual;
4. reconstruir o contexto operacional;
5. retomar gradualmente as sugestões.

O sistema nunca deverá assumir que seu estado interno permaneceu inalterado durante o período de operação manual.

---

# Sincronização após o Retorno

Antes de voltar ao funcionamento normal, o Audio Copilot deverá:

- ler novamente os parâmetros atuais da Ui24R;
- atualizar seu modelo interno;
- identificar diferenças entre o estado anterior e o estado atual;
- registrar todas as alterações detectadas.

Somente após essa sincronização completa o sistema poderá voltar a emitir recomendações.

---

# Interface do Operador

A interface deverá indicar claramente o modo operacional atual.

Exemplos:

🟢 Assistido

🟡 Observação

🔵 Diagnóstico

🔴 Controle Manual

Durante o modo manual deverá existir uma indicação permanente informando que nenhuma automação está ativa.

---

# Ativação Rápida

O operador deverá conseguir assumir o controle manual de forma imediata.

Algumas possibilidades incluem:

- botão dedicado na interface;
- atalho de teclado;
- comando de voz (em versões futuras);
- painel principal do Audio Copilot.

A ativação deverá exigir o menor número possível de ações.

---

# Registro da Operação

Toda mudança de modo deverá ser registrada.

Exemplo:

```text
10:18:42
Modo Assistido → Controle Manual

Motivo:
Operador assumiu controle da mesa

-----------------------------------

10:36:18
Controle Manual → Assistido

Sincronização concluída
Estado reconstruído com sucesso
```

Esse histórico permitirá compreender posteriormente como ocorreu a operação.

---

# Situações Especiais

O sistema deverá tratar corretamente situações como:

- operador esquecendo o modo manual ativo;
- múltiplos operadores conectados;
- alterações externas durante o modo manual;
- perda de comunicação com a mesa;
- reconexão durante operação manual;
- retorno ao modo assistido após longo período.

Em todos esses casos, a prioridade deverá ser preservar a consistência entre o estado interno do Audio Copilot e o estado real da Ui24R.

---

# Segurança Operacional

O modo manual deverá impedir que qualquer automação interfira na operação.

Mesmo que o sistema identifique:

- clipping;
- feedback;
- cena inadequada;
- microfone aberto;
- configuração inconsistente;

ele deverá apenas registrar essas informações, sem executar ações automáticas enquanto o controle manual permanecer ativo.

Essa característica garante previsibilidade durante eventos críticos.

---

# Integração com Outras Sprints

Esta Sprint possui integração direta com:

- J01 — Navegação pela Liturgia;
- J02 — Aplicação Automática de Cenas;
- J03 — Controle Inteligente dos Microfones;
- J04 — Controle Inteligente dos Instrumentos;
- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real.

O modo de operação definido nesta Sprint deverá influenciar o comportamento de todas as funcionalidades inteligentes do Audio Copilot.

---

# Possibilidades Futuras

O mecanismo de controle manual poderá evoluir para incluir funcionalidades como:

- perfis personalizados de operação;
- níveis graduais de assistência;
- bloqueio seletivo de automações;
- controle por permissões de usuário;
- retomada assistida após eventos críticos;
- integração com autenticação de operadores.

Esses recursos permitirão adaptar o Audio Copilot a diferentes estilos de operação e níveis de experiência.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá oferecer um mecanismo robusto e seguro para que o operador possa assumir integralmente o controle da Soundcraft Ui24R sempre que desejar.

O sistema continuará monitorando e registrando toda a operação, preservando a rastreabilidade e a sincronização com a mesa, mas sem interferir nas decisões do operador até que o modo assistido seja reativado.

Dessa forma, o Audio Copilot atuará como um verdadeiro copiloto: sempre disponível para auxiliar, mas jamais substituindo a autoridade e a responsabilidade do operador humano.
