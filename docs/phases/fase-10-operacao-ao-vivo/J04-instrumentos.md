# Sprint J04 — Controle Inteligente dos Instrumentos

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver o módulo responsável pelo gerenciamento inteligente dos instrumentos musicais utilizados durante toda a programação do evento.

Esta Sprint tem como objetivo auxiliar o operador na preparação da mesa de som para cada etapa da programação, verificando continuamente quais instrumentos deverão estar ativos, quais permanecem sem utilização e quais apresentam comportamento incompatível com o contexto operacional do momento.

O Audio Copilot deverá compreender a relação entre músicos, instrumentos, canais da Soundcraft Ui24R e cenas previamente configuradas, fornecendo recomendações em tempo real para reduzir erros operacionais e agilizar a preparação do sistema de áudio.

Assim como ocorre com os microfones, o sistema atuará como um assistente inteligente, mantendo o operador como responsável pela decisão final.

---

# Motivação

Durante um culto ou evento é comum ocorrerem alterações na formação da equipe musical.

Entre elas:

- entrada ou saída de músicos;
- troca de instrumentos durante a programação;
- utilização de playback;
- utilização de instrumentos convidados;
- substituição de músicos;
- alteração da formação da banda.

Essas mudanças normalmente exigem diversas alterações na mesa de som.

O Audio Copilot deverá acompanhar essas alterações automaticamente, auxiliando o operador durante toda a programação.

---

# Filosofia da Sprint

O objetivo desta Sprint não é automatizar completamente a operação dos canais de instrumentos.

O sistema deverá compreender o contexto operacional e fornecer recomendações inteligentes sempre que identificar diferenças entre a configuração prevista e a configuração atualmente utilizada.

Sempre que possível o Audio Copilot deverá:

- identificar quais instrumentos serão utilizados;
- acompanhar o estado operacional de cada canal;
- sugerir alterações quando necessário;
- registrar todas as modificações realizadas.

---

# Conceito de Instrumento

Cada instrumento representa uma fonte sonora utilizada durante o evento.

Um instrumento poderá estar associado a:

- um músico;
- um ou mais canais da Ui24R;
- uma DI;
- um sistema sem fio;
- um processador externo;
- uma pedaleira;
- um playback.

Exemplos:

| Instrumento | Canal |
|-------------|-------|
| Violão Martin | CH05 |
| Violão Yamaha | CH06 |
| Teclado | CH07 |
| Baixo | CH08 |
| Cajón | CH09 |
| Playback | ST1 |
| Notebook | ST2 |

---

# Estados Operacionais dos Instrumentos

Cada instrumento poderá assumir diferentes estados durante a programação.

Exemplo:

- Não previsto;
- Previsto;
- Preparado;
- Em uso;
- Em espera;
- Finalizado;
- Desconectado;
- Sem sinal;
- Clipping detectado.

Esses estados serão continuamente atualizados durante a operação.

---

# Modelo Conceitual

```text
Etapa Atual
        │
        ▼
Instrumentos Previstos
        │
        ▼
Estado Atual da Ui24R
        │
        ▼
Comparação
        │
        ▼
Sugestões Operacionais
```

---

# Funcionalidades Previstas

O módulo deverá ser capaz de:

- identificar os instrumentos previstos para cada etapa;
- verificar quais canais estão ativos;
- detectar instrumentos ausentes;
- identificar instrumentos ativos fora do contexto;
- sugerir abertura ou fechamento de canais;
- monitorar clipping;
- monitorar presença de sinal;
- acompanhar alterações realizadas pelo operador.

---

# Sugestões Inteligentes

Exemplos:

```text
Próxima etapa

Louvor

Instrumentos previstos

✓ Violão Martin
✓ Teclado
✓ Baixo
✓ Cajón

Instrumentos ativos

✓ Violão Martin
✓ Teclado

Sugestão

Preparar:

• Baixo
• Cajón
```

Outro exemplo:

```text
Aviso

Instrumento

Violão Yamaha

Permanece ativo, porém não está previsto para esta etapa.

Deseja desativá-lo?
```

---

# Detecção de Situações Operacionais

O sistema deverá reconhecer automaticamente situações como:

- instrumento previsto sem sinal;
- instrumento ativo fora da etapa atual;
- clipping recorrente;
- ausência de entrada de áudio;
- canal desconectado;
- nível muito baixo;
- nível excessivo;
- canal mutado inesperadamente.

Essas situações poderão gerar recomendações ou alertas para o operador.

---

# Modos de Operação

## Manual

O sistema apenas monitora os instrumentos.

Nenhuma recomendação é apresentada.

---

## Assistido

O Audio Copilot apresenta sugestões durante toda a operação.

Exemplo:

```text
Sugestão

Preparar

✓ Baixo
✓ Cajón

Aplicar

Ignorar
```

---

## Automático

Quando autorizado pelo operador, o sistema poderá:

- ativar instrumentos previstos;
- desativar instrumentos não utilizados;
- restaurar estados operacionais definidos pela etapa atual.

Toda alteração deverá ser registrada no histórico operacional.

---

# Fluxo Operacional

```text
Mudança de Etapa
        │
        ▼
Consultar Instrumentos Previstos
        │
        ▼
Consultar Estado Atual
        │
        ▼
Comparar Configuração
        │
        ▼
Gerar Recomendações
        │
        ▼
Operador Decide
```

---

# Interface Esperada

```text
Instrumentos

🟢 Violão Martin

Em uso

🟢 Teclado

Em uso

🟡 Baixo

Previsto

🔴 Violão Yamaha

Ativo fora da etapa

⚠ Cajón

Clipping detectado
```

---

# Integração com a Ui24R

O módulo utilizará a API documentada na Fase 9 para acompanhar continuamente:

- níveis dos canais;
- estado dos medidores;
- mute;
- faders;
- clipping;
- sincronização entre clientes;
- alterações externas.

Toda recomendação deverá considerar o estado real da mesa.

---

# Integração com as Próximas Sprints

Esta Sprint fornecerá informações para:

- J05 — Controle dos Retornos;
- J06 — Sugestão de Mudança de Cena;
- J07 — Alertas Operacionais;
- J08 — Registro das Alterações;
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

---

# Impacto para a Arquitetura do Audio Copilot

Esta Sprint amplia o conceito de contexto operacional iniciado nas Sprints anteriores.

O sistema deixa de conhecer apenas os canais físicos da Ui24R e passa a compreender também quais instrumentos estão efetivamente participando da programação.

Essa camada permitirá que futuras funcionalidades sejam baseadas no evento em execução e não apenas na configuração técnica da mesa.

Além disso, a associação entre músicos, instrumentos e canais permitirá que recomendações sejam produzidas considerando toda a estrutura operacional da equipe.

---

# Critérios de Conclusão

Esta Sprint será considerada concluída quando:

- existir associação entre instrumentos e canais da Ui24R;
- o sistema identificar automaticamente os instrumentos previstos para cada etapa;
- recomendações puderem ser produzidas em tempo real;
- houver suporte aos modos Manual, Assistido e Automático;
- todas as alterações forem registradas no histórico.

---

# Pendências para Próximas Sprints

As próximas Sprints deverão ampliar este módulo através de:

- integração com os retornos individuais;
- identificação automática de instrumentos ativos;
- monitoramento contínuo dos níveis de áudio;
- geração de alertas operacionais;
- recomendações baseadas em inteligência artificial;
- aprendizado do comportamento da equipe de louvor;
- integração completa com o histórico operacional do evento.
