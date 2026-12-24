# Sprint L02 — Correção Inteligente de Microfonia

**Fase:** 12 — IA de Engenharia de Áudio

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um mecanismo de Inteligência Artificial capaz de executar ações inteligentes, graduais e controladas para eliminar ou minimizar situações de microfonia durante a operação da Soundcraft Ui24R.

Diferentemente dos tradicionais eliminadores automáticos de feedback, esta Sprint busca implementar um sistema capaz de compreender o contexto operacional, identificar a provável origem da microfonia e atuar exclusivamente sobre o recurso responsável pelo problema, preservando ao máximo a qualidade da sonorização.

Todas as intervenções deverão ser configuráveis, registradas e supervisionadas pelo operador.

---

# Visão Geral

Após a identificação de uma situação de risco pela Sprint **L01 — Detecção Inteligente de Microfonia**, o Audio Copilot deverá decidir se uma intervenção automática é apropriada.

A decisão não deverá considerar apenas a existência da microfonia, mas também:

- nível de confiança da detecção;
- gravidade da ocorrência;
- recurso provavelmente responsável;
- contexto operacional;
- políticas configuradas pelo operador.

Somente quando todos os critérios forem satisfeitos, a IA poderá iniciar um processo de correção inteligente.

---

# Filosofia da Correção

A IA nunca deverá realizar alterações bruscas na operação.

Toda intervenção deverá obedecer aos seguintes princípios:

- atuar apenas quando houver alta confiança na identificação do problema;
- modificar somente o recurso diretamente envolvido;
- realizar pequenas alterações graduais;
- monitorar continuamente os resultados;
- interromper imediatamente a intervenção quando o problema desaparecer;
- registrar todas as ações executadas;
- informar o operador sobre cada intervenção realizada;
- permitir desativação individual de cada mecanismo automático.

O operador continuará sendo a autoridade máxima durante toda a programação.

---

# Correção Baseada em Contexto

A IA deverá compreender que microfonias possuem causas diferentes.

Por isso, antes de qualquer correção, deverá identificar o cenário mais provável.

Exemplos:

- ganho excessivo do canal;
- mudança de locutor;
- aproximação do microfone ao retorno;
- retorno excessivamente elevado;
- alteração recente realizada pelo operador;
- alteração de cena;
- movimentação do microfone durante a programação.

Cada situação poderá exigir uma estratégia diferente.

---

# Identificação do Recurso Responsável

Antes de modificar qualquer parâmetro, a IA deverá estimar qual recurso originou a microfonia.

Sempre que possível, deverá identificar:

- canal responsável;
- microfone envolvido;
- retorno relacionado;
- frequência predominante;
- alteração recente associada ao evento.

A atuação deverá ocorrer exclusivamente sobre esse recurso.

---

# Estratégia de Correção

A correção deverá ocorrer de forma incremental.

Exemplo:

```text
Microfonia detectada

↓

Canal provável:
CH04

↓

Confiança:
98%

↓

Redução do canal em 1 dB

↓

Nova análise

↓

Microfonia persiste?

↓

Redução adicional de 1 dB

↓

Nova análise

↓

Problema resolvido?

↓

Encerrar intervenção
```

Essa abordagem reduz significativamente o impacto perceptível na sonorização.

---

# Mudança de Perfil Vocal

Um dos principais fatores considerados pela IA deverá ser a mudança de perfil vocal.

Exemplo:

Uma pessoa com voz muito baixa utiliza o microfone.

O operador aumenta manualmente o ganho ou o fader.

Logo em seguida, outra pessoa com voz muito mais intensa utiliza o mesmo microfone.

Essa mudança aumenta significativamente o risco de microfonia.

Ao identificar essa alteração de contexto, a IA poderá reduzir preventivamente o nível do canal antes mesmo que o feedback se estabeleça.

---

# Estratégias de Intervenção

Dependendo da situação identificada, diferentes estratégias poderão ser utilizadas.

Exemplos:

- pequena redução do fader do canal;
- pequena redução do ganho digital;
- ajuste temporário do envio para o retorno;
- pequena compensação no equalizador (quando permitido);
- suspensão da intervenção quando a condição desaparecer.

Cada mecanismo poderá ser habilitado ou desabilitado individualmente pelo operador.

---

# Limites de Segurança

Para preservar a qualidade da sonorização, toda intervenção deverá respeitar limites previamente definidos.

Exemplos:

- redução máxima permitida por intervenção;
- número máximo de tentativas consecutivas;
- intervalo mínimo entre alterações;
- tempo máximo de atuação automática;
- limite mínimo de confiança para intervenção.

Esses parâmetros deverão ser totalmente configuráveis.

---

# Restauração Inteligente

Após a eliminação da microfonia, a IA poderá restaurar gradualmente o estado anterior.

Exemplo:

```text
Microfonia eliminada

↓

Estabilidade por 30 segundos

↓

Aumentar 0,5 dB

↓

Monitorar

↓

Tudo estável?

↓

Aumentar mais 0,5 dB

↓

Repetir até atingir o valor anterior
```

Caso o problema retorne, o processo deverá ser interrompido imediatamente.

---

# Explicabilidade

Toda intervenção deverá ser acompanhada de uma justificativa.

Exemplos:

> Foi detectada microfonia em aproximadamente 2,8 kHz.

> O canal CH04 apresentou alta probabilidade de ser a origem do feedback.

> O nível do canal foi reduzido em 2 dB para estabilização do sistema.

Essas informações seguem os princípios definidos na Sprint **K08 — IA Explicável**.

---

# Registro das Intervenções

Cada ação executada deverá ser registrada automaticamente.

O histórico poderá incluir:

- data e horário;
- canal afetado;
- causa provável;
- frequência envolvida;
- ação realizada;
- intensidade da correção;
- duração da intervenção;
- resultado obtido;
- restauração executada.

Esses registros alimentarão o processo de aprendizado contínuo da IA.

---

# Integração com Outras Sprints

Esta Sprint utiliza informações provenientes de:

- L01 — Detecção Inteligente de Microfonia;
- L03 — Controle Adaptativo de Ganho;
- L04 — Equalização Adaptativa;
- L11 — Monitor Inteligente de Saúde da Mesa;
- L12 — Recomendações Inteligentes de Correção.

Também se beneficia dos recursos desenvolvidos anteriormente:

- K06 — Aprendizado Baseado no Histórico;
- K08 — IA Explicável;
- I15 — RTA e Medidores;
- I19 — Medidores em Tempo Real;
- I20 — Alterações Externas.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- identificação automática do microfone responsável;
- reconhecimento do perfil vocal do locutor;
- aprendizado das características acústicas do templo;
- adaptação automática às diferentes configurações de palco;
- integração com sistemas automáticos de supressão de feedback;
- otimização contínua baseada no histórico da igreja.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de atuar de forma preventiva e assistiva diante de situações de microfonia, compreendendo o contexto operacional, identificando o recurso responsável e executando intervenções graduais, limitadas e inteligentes para estabilizar a sonorização.

Todas as ações deverão ser transparentes, configuráveis, registradas e supervisionadas pelo operador, preservando a qualidade do áudio e evitando alterações desnecessárias durante a programação.

Esta Sprint representa a primeira funcionalidade do Audio Copilot capaz de realizar intervenções automáticas em tempo real, inaugurando a fase de atuação assistiva da Inteligência Artificial como um verdadeiro Engenheiro de Áudio Virtual.
