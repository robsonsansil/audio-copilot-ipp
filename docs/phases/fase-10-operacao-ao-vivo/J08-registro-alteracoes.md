# Sprint J08 — Registro das Alterações

**Fase:** 10 — Operação ao Vivo

**Status:** ⏳ Planejada

---

# Objetivo

Desenvolver um sistema completo de auditoria operacional capaz de registrar todas as alterações realizadas durante uma programação ao vivo, permitindo reconstruir integralmente o histórico de operação da Soundcraft Ui24R.

O objetivo desta Sprint não é apenas criar um log técnico, mas produzir um registro cronológico inteligente das ações executadas pelos operadores, pelas automações do Audio Copilot e por outros clientes conectados à mesa.

Esse histórico servirá tanto para auditoria quanto para aprendizado do sistema, permitindo compreender como uma configuração foi construída ao longo do evento.

---

# Visão Geral

Durante uma programação ao vivo são realizadas centenas ou até milhares de alterações.

Entre elas:

- movimentação de faders;
- alterações de ganho;
- mute e unmute;
- mudanças de panorama;
- ajustes de equalização;
- alterações de compressor;
- alterações de gate;
- modificações nos Aux Sends;
- carregamento de cenas;
- aplicação de presets;
- mudanças de configuração;
- alterações realizadas por outros navegadores.

Após o encerramento do evento normalmente não existe um histórico organizado dessas modificações.

O Audio Copilot deverá registrar automaticamente toda a evolução da operação.

---

# Filosofia do Registro

O sistema deverá funcionar como uma "caixa-preta" da operação.

Toda alteração relevante deverá ser registrada de forma cronológica, preservando:

- momento da alteração;
- origem da alteração;
- parâmetro modificado;
- valor anterior;
- valor novo;
- contexto operacional.

O objetivo não é apenas armazenar dados, mas permitir compreender posteriormente por que determinada decisão foi tomada.

---

# O que deverá ser registrado

O sistema poderá registrar automaticamente:

## Alterações de canais

- ganho;
- fader;
- mute;
- panorama;
- phantom power;
- polaridade;
- HPF;
- equalizador;
- compressor;
- gate;
- delay;
- auxiliares;
- efeitos.

---

## Alterações globais

- carregamento de cenas;
- aplicação de presets;
- alteração de configurações gerais;
- mudanças de roteamento;
- alterações do Master;
- alterações dos DCA.

---

## Alterações operacionais

- mudança de cena;
- troca de operador;
- início da gravação;
- encerramento da programação;
- conexão de novos clientes;
- desconexão de navegadores.

---

## Alterações externas

Sempre que uma alteração for detectada sem ter sido iniciada pelo Audio Copilot, ela também deverá ser registrada.

Exemplos:

- outro navegador alterou um fader;
- outro operador carregou uma cena;
- alteração realizada diretamente pela interface Web;
- modificação efetuada na própria Ui24.

---

# Informações Registradas

Cada evento poderá armazenar informações como:

| Campo | Descrição |
|--------|-----------|
| Data | Data do evento |
| Hora | Horário exato |
| Timestamp | Tempo relativo da operação |
| Operador | Usuário responsável |
| Origem | Audio Copilot, Navegador, Ui24 ou outro cliente |
| Canal | Canal afetado |
| Categoria | Tipo da alteração |
| Valor anterior | Estado anterior |
| Novo valor | Estado após alteração |
| Cena ativa | Cena vigente no momento |
| Observações | Informações adicionais |

Esses registros formarão um histórico completo da operação.

---

# Organização Cronológica

Todos os eventos deverão ser armazenados em ordem temporal.

Exemplo:

```
09:58:12
Sistema iniciado

09:58:35
Cena "Culto Domingo" carregada

10:00:18
CH01 Fader
-12 dB → -8 dB

10:01:42
CH05
Mute OFF

10:03:11
Preset "Violão Martin" aplicado

10:18:44
Cena "Pregação" carregada

10:35:12
Alteração externa detectada
CH02 Gain +3 dB
```

Essa sequência permitirá reconstruir completamente a operação.

---

# Agrupamento Inteligente

Nem toda alteração deverá ser apresentada individualmente.

Movimentos contínuos de um mesmo controle poderão ser agrupados.

Exemplo:

Durante um movimento de fader:

```
-20
-19
-18
-17
-16
-15
```

O histórico poderá registrar apenas:

```
CH04
Fader
-20 dB → -15 dB
```

reduzindo significativamente o volume de informações sem perder o significado operacional.

---

# Pesquisa no Histórico

O operador poderá pesquisar eventos utilizando diversos filtros, como:

- período;
- canal;
- operador;
- cena;
- tipo de alteração;
- categoria;
- origem da alteração.

Isso facilitará auditorias posteriores.

---

# Comparação entre Estados

O histórico também poderá permitir comparar diferentes momentos da programação.

Exemplos:

- configuração antes e depois da pregação;
- diferenças entre duas cenas;
- alterações realizadas durante um ensaio;
- parâmetros modificados após determinado horário.

Essa funcionalidade facilitará análises posteriores.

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
- J09 — Histórico em Tempo Real;
- J10 — Assumir Controle Manual.

As informações registradas nesta Sprint servirão como base para praticamente todas as funcionalidades analíticas do Audio Copilot.

---

# Possibilidades Futuras

O histórico poderá ser utilizado posteriormente para:

- reconstrução completa de eventos;
- geração automática de relatórios;
- treinamento dos modelos de IA;
- identificação de padrões operacionais;
- análise estatística de utilização;
- sugestões automáticas de configuração;
- detecção de erros recorrentes;
- aprendizado do comportamento dos operadores.

Dessa forma, cada programação contribuirá para tornar o sistema mais inteligente.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de registrar automaticamente todas as alterações relevantes realizadas durante uma programação ao vivo, preservando um histórico cronológico completo da operação.

Esse registro permitirá auditoria, rastreabilidade, aprendizado contínuo e geração de conhecimento operacional, servindo como uma verdadeira "caixa-preta" da Soundcraft Ui24R e constituindo uma das principais bases de inteligência do Audio Copilot IPP.