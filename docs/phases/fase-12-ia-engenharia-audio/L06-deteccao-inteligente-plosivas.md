# Sprint L06 — Detecção Inteligente de Plosivas (P/B)

**Fase:** 12 — IA de Engenharia de Áudio

**Status:** 💡 Futuro

---

# Objetivo

Desenvolver um sistema de Inteligência Artificial capaz de identificar automaticamente plosivas durante a operação da Soundcraft Ui24R, compreender seu contexto de ocorrência e auxiliar o operador na redução de seus efeitos sobre a qualidade da sonorização.

O objetivo desta Sprint não é apenas detectar sons explosivos produzidos pelas consoantes plosivas (como P e B), mas distinguir essas ocorrências de outros eventos sonoros, avaliar sua gravidade e fornecer informações para que as demais funcionalidades do Audio Copilot possam atuar de forma inteligente.

---

# Visão Geral

As plosivas são produzidas quando o fluxo de ar gerado durante determinadas consoantes atinge diretamente a cápsula do microfone.

Esse fenômeno normalmente produz:

- explosões de baixa frequência;
- aumento repentino da energia sonora;
- distorção momentânea da voz;
- redução da inteligibilidade;
- desconforto para a congregação.

Mesmo operadores experientes nem sempre conseguem agir rapidamente quando esses eventos ocorrem.

O Audio Copilot deverá monitorar continuamente todos os canais de voz para identificar essas ocorrências em tempo real.

---

# Filosofia da Detecção

A IA não deverá considerar qualquer pico de baixa frequência como uma plosiva.

Antes de emitir um diagnóstico, deverá analisar simultaneamente:

- comportamento espectral;
- duração do evento;
- distribuição de energia;
- intensidade do pico;
- contexto da fala;
- histórico recente do canal;
- comportamento do locutor.

A decisão deverá ser baseada no conjunto dessas informações.

---

# Reconhecimento Inteligente

O sistema deverá diferenciar plosivas de outros fenômenos acústicos.

Exemplos:

- batidas no microfone;
- impactos mecânicos;
- manuseio do microfone;
- ruído de vento;
- vibração do pedestal;
- explosões naturais de instrumentos.

A IA deverá reduzir ao máximo a ocorrência de falsos positivos.

---

# Contexto Operacional

Nem toda plosiva possui a mesma causa.

Entre os fatores que poderão contribuir para sua ocorrência estão:

- microfone excessivamente próximo da boca;
- ausência de filtro antipop;
- posicionamento inadequado do microfone;
- aumento excessivo do ganho;
- mudança de locutor;
- diferença entre perfis vocais;
- movimentação do microfone durante a fala.

Essas informações deverão compor a análise contextual realizada pela IA.

---

# Identificação de Tendências

Além da detecção pontual, o sistema deverá acompanhar a frequência de ocorrência das plosivas.

Exemplos:

- ocorrência isolada;
- ocorrência recorrente;
- aumento gradual da frequência;
- concentração em determinado canal;
- concentração em determinado locutor.

Essas tendências poderão indicar necessidade de ajustes permanentes.

---

# Estratégias de Mitigação

Esta Sprint é responsável apenas pela identificação das plosivas.

As ações corretivas poderão ser executadas por outras funcionalidades do Audio Copilot, como:

- Controle Adaptativo de Ganho;
- Equalização Adaptativa;
- Recomendações Inteligentes de Correção.

Dependendo da configuração do sistema, poderão ser sugeridas ou executadas pequenas correções como:

- redução temporária do nível do canal;
- compensação discreta na equalização;
- orientação ao operador sobre posicionamento do microfone;
- recomendação de utilização de filtro antipop.

---

# Aprendizado Contínuo

O Audio Copilot poderá aprender padrões recorrentes de utilização.

Exemplos:

- determinado pregador apresenta plosivas com frequência;
- determinado microfone possui maior sensibilidade;
- determinados canais apresentam maior incidência;
- determinadas posições do púlpito favorecem esse comportamento.

Essas informações poderão ser utilizadas para antecipar futuras recomendações.

---

# Explicabilidade

Toda detecção deverá possuir justificativa técnica.

Exemplos:

> Foi identificado pico transitório de baixa frequência compatível com plosiva.

> O canal CH02 apresentou três ocorrências semelhantes nos últimos cinco minutos.

> O padrão observado indica excesso de proximidade entre o locutor e o microfone.

O operador deverá compreender claramente os fatores que levaram à identificação.

---

# Registro das Ocorrências

Cada evento deverá ser registrado automaticamente.

O histórico poderá armazenar:

- data e horário;
- canal;
- intensidade da plosiva;
- frequência predominante;
- contexto operacional;
- provável causa;
- recomendação emitida;
- nível de confiança.

Esses registros alimentarão o processo de aprendizado contínuo da IA.

---

# Integração com Outras Sprints

Esta Sprint fornece informações para:

- L03 — Controle Adaptativo de Ganho;
- L04 — Equalização Adaptativa;
- L11 — Monitor Inteligente de Saúde da Mesa;
- L12 — Recomendações Inteligentes de Correção.

Também utiliza conhecimentos desenvolvidos em:

- K05 — Identificação de Problemas;
- K06 — Aprendizado Baseado no Histórico;
- K08 — IA Explicável;
- I08 — Equalizador (EQ);
- I15 — RTA e Medidores;
- I19 — Medidores em Tempo Real.

---

# Possibilidades Futuras

Esta funcionalidade poderá evoluir para incluir:

- reconhecimento individual do padrão vocal dos participantes;
- identificação automática da distância entre boca e microfone;
- classificação do tipo de plosiva;
- estimativa da intensidade do fluxo de ar;
- integração com processamento avançado de sinais baseado em Inteligência Artificial;
- adaptação automática conforme o modelo de microfone utilizado.

---

# Resultado Esperado

Ao término desta Sprint, o Audio Copilot deverá ser capaz de identificar automaticamente plosivas em tempo real, compreender seu contexto de ocorrência, reduzir falsos positivos e registrar todas as informações relevantes para utilização pelas demais funcionalidades da Inteligência Artificial.

Esta Sprint representa a evolução da simples detecção de sons explosivos para um sistema inteligente de análise contextual da fala, permitindo que futuras correções sejam realizadas de maneira precisa, gradual e compatível com a filosofia do Audio Copilot de atuar como um verdadeiro Engenheiro de Áudio Virtual.
