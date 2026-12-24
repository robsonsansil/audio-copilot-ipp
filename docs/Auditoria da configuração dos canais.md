# Auditoria da configuração dos canais

## 1. Objetivo e limitações

Esta auditoria compara o nome dos canais com os presets de EQ, dinâmica e gate gravados no ficheiro de configuração da Soundcraft Ui24.

A análise permite verificar se a configuração é **coerente no sentido técnico e semântico** — por exemplo, se um canal chamado `BAIXO` utiliza um preset de baixo e se um canal chamado `MIC VERMELHO` utiliza um preset vocal masculino.

No entanto, o ficheiro não permite confirmar sozinho:

- Se o ganho está adequado ao microfone ou instrumento real;
- Se há microfonia no local;
- Se o EQ soa bem na sala;
- Se os compressores estão a atuar excessivamente;
- Se as colunas, cabos e amplificadores estão corretamente ligados;
- Se determinados valores normalizados correspondem exatamente ao ajuste desejado no equipamento.

Portanto, as conclusões abaixo são uma auditoria da **coerência da configuração**, não uma validação acústica do sistema.

---

## 2. Resumo executivo

### Resultado geral

A configuração está **bem organizada e coerente com os nomes dos canais**. Os canais nomeados têm presets compatíveis com a função indicada:

- Baixo → preset de baixo;
- Teclado → preset de teclado;
- Guitarra → preset de guitarra;
- Violão → preset de violão Martin;
- Vozes femininas → preset de vocal feminino;
- Vozes masculinas → preset de vocal masculino;
- Púlpito → preset de púlpito;
- Microfones sem fio → preset de microfone sem fio;
- MP3 → preset de MP3.

### Pontos positivos

- Os nomes e os presets de processamento estão alinhados em praticamente todos os canais utilizados.
- As fontes físicas estão mapeadas de forma sequencial e compreensível (`hw.0` a `hw.13`).
- Os três canais de voz feminina têm a mesma base de processamento, o que facilita a operação.
- Os dois canais de voz masculina também têm a mesma base de processamento.
- Os dois microfones sem fio utilizam o mesmo preset.
- O auxiliar `a.7` está identificado como `RETORNO` e recebe vários canais musicais e vocais.
- Não há indicação de phantom power ativado nos canais analisados, o que é normalmente adequado para microfones dinâmicos, fontes DI e recetores sem fio.

### Pontos que exigem atenção

1. **Todos os canais físicos `i.0` a `i.13` aparecem com `mute=1`.** Se este for o estado atualmente carregado na mesa, esses canais estarão mutados e não sairão no sistema.
2. **O gate está em bypass (`gate.bypass=1`) em todos os canais físicos analisados.** Os presets de gate existem, mas não estão efetivamente a atuar.
3. **O canal de guitarra está com a dinâmica em bypass (`dyn.bypass=1`).** Pode ser intencional, mas deve ser confirmado.
4. **O segundo violão (`i.13`) tem preset `Violão Yamaha`, mas não tem nome de canal.** Recomenda-se nomeá-lo para evitar erros durante a operação.
5. **O canal de púlpito não apresenta envio para o auxiliar `RETORNO` (`a.7`)**, ao contrário de vários canais vocais e instrumentais. Isto pode ser intencional ou pode significar que o púlpito não é ouvido no monitor.
6. **Todos os ganhos aparecem como `0`.** Isto pode representar ganho inicial/zero dB, mas não é possível concluir se o nível é adequado sem conhecer os equipamentos e observar os medidores durante o uso.

---

## 3. Auditoria canal a canal

### `i.0` — CAJON

- **Fonte:** `hw.0`
- **EQ:** `Cajon`
- **Dinâmica:** `Cajon`
- **Gate:** `Cajon`
- **High-pass filter:** configurado
- **Envio para retorno:** presente, em nível moderado
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. O nome e os três presets correspondem ao instrumento. O gate em bypass pode ser uma escolha válida para evitar cortar transientes do cajón, mas deve ser verificado auditivamente.

### `i.1` — BAIXO

- **Fonte:** `hw.1`
- **EQ:** `Baixo C.L. 200 Bass`
- **Dinâmica:** `Baixo C.L. 200 Bass`
- **Gate:** `Baixo C.L. 200 Bass`
- **High-pass filter:** configurado
- **Envio para retorno:** presente, em nível moderado
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. O preset é claramente destinado a baixo. Deve-se apenas confirmar se o baixo está ligado por DI, microfone ou outro método, pois isso influencia ganho, impedância e eventual necessidade de phantom power.

### `i.2` — TECLADO

- **Fonte:** `hw.2`
- **EQ:** `Teclado`
- **Dinâmica:** `Teclado`
- **Gate:** `Teclado`
- **Envio para retorno:** presente
- **Phantom power:** aparentemente não aplicável/desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. O processamento corresponde ao nome do canal. Se o teclado estiver ligado em estéreo, convém confirmar se os dois canais físicos necessários estão corretamente utilizados; neste ficheiro apenas `hw.2` aparece nomeado como teclado.

### `i.3` — MIC AMARELO

- **Fonte:** `hw.3`
- **EQ:** `Vocal Feminino`
- **Dinâmica:** `Vocal Feminino`
- **Gate:** `Vocal Feminino`
- **High-pass filter:** configurado para voz
- **Envio para retorno:** forte
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. O canal está configurado como voz feminina, apesar de o nome visível ser apenas a cor do microfone.

### `i.4` — MIC VERMELHO

- **Fonte:** `hw.4`
- **EQ:** `Vocal Masculino`
- **Dinâmica:** `Vocal Masculino`
- **Gate:** `Vocal Masculino`
- **High-pass filter:** configurado para voz
- **Envio para retorno:** forte
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. A configuração é adequada ao nome funcional do preset e ao uso previsto como voz masculina.

### `i.5` — MIC VERDE

- **Fonte:** `hw.5`
- **EQ:** `Vocal Masculino`
- **Dinâmica:** `Vocal Masculino`
- **Gate:** `Vocal Masculino`
- **High-pass filter:** configurado para voz
- **Envio para retorno:** forte
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. Tem a mesma base de processamento do microfone vermelho, o que é conveniente para duas vozes masculinas.

### `i.6` — PULPITO

- **Fonte:** `hw.6`
- **EQ:** `Pulpito`
- **Dinâmica:** `Pulpito`
- **Gate:** `Pulpito`
- **High-pass filter:** configurado
- **Envio para retorno `a.7`:** não identificado como envio principal
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente quanto ao processamento**. O ponto a confirmar é o roteamento: se a pessoa no púlpito precisa de se ouvir no retorno, deve existir envio para o auxiliar correspondente. Se o retorno for apenas para músicos, a ausência pode ser intencional.

### `i.7` — GUITARRA

- **Fonte:** `hw.7`
- **EQ:** `Guitarra`
- **Dinâmica:** `Guitarra`
- **Gate:** `Guitarra`
- **High-pass filter:** configurado
- **Envio para retorno:** presente
- **Outro envio auxiliar:** também presente
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Dinâmica:** em bypass
- **Gate:** em bypass
- **Avaliação:** **coerente, com ressalva**. O preset é compatível com guitarra, mas a dinâmica está desativada. Isso pode ser correto se a guitarra já tiver processamento próprio, amplificador ou pedaleira. Se for uma guitarra ligada diretamente à mesa, convém confirmar se existe DI, pré-amplificador ou simulação de amplificador externa. O processamento `Digitech` aparece desativado.

### `i.8` — MIC ROXO

- **Fonte:** `hw.8`
- **EQ:** `Vocal Feminino`
- **Dinâmica:** `Vocal Feminino`
- **Gate:** `Vocal Feminino`
- **High-pass filter:** configurado para voz
- **Envio para retorno:** forte
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. É consistente com os outros canais de voz feminina.

### `i.9` — VIOLÃO

- **Fonte:** `hw.9`
- **EQ:** `Violão Martin`
- **Dinâmica:** `Violão Martin`
- **Gate:** `Violão Martin`
- **High-pass filter:** configurado
- **Envios auxiliares:** retorno e outros auxiliares presentes
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. O preset corresponde a um violão Martin. Deve ser confirmado se o instrumento é realmente um Martin ou se o preset foi apenas escolhido por aproximação sonora.

### `i.10` — MIC AZUL

- **Fonte:** `hw.10`
- **EQ:** `Vocal Feminino`
- **Dinâmica:** `Vocal Feminino`
- **Gate:** `Vocal Feminino`
- **High-pass filter:** configurado para voz
- **Envio para retorno:** forte
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. A configuração corresponde a um canal vocal feminino.

### `i.11` — MIC SEM FIO 1

- **Fonte:** `hw.11`
- **EQ:** `Mic Sem Fio`
- **Dinâmica:** `Mic Sem Fio`
- **Gate:** `Mic Sem Fio`
- **High-pass filter:** configurado
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. É a configuração esperada para um canal proveniente de recetor de microfone sem fio.

### `i.12` — MIC SEM FIO 2

- **Fonte:** `hw.12`
- **EQ:** `Mic Sem Fio`
- **Dinâmica:** `Mic Sem Fio`
- **Gate:** `Mic Sem Fio`
- **High-pass filter:** configurado
- **Phantom power:** desligado
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **coerente**. Mantém a mesma configuração do primeiro microfone sem fio.

### `i.13` — segundo violão sem nome

- **Fonte:** `hw.13`
- **EQ:** `Violão Yamaha`
- **Dinâmica:** `Violão Yamaha`
- **Gate:** `Violão Yamaha`
- **High-pass filter:** configurado
- **Nome do canal:** vazio
- **Mute:** ativado no ficheiro
- **Gate:** em bypass
- **Avaliação:** **processamento coerente, identificação incompleta**. O preset indica um segundo violão, aparentemente Yamaha, mas o canal não está nomeado. Recomenda-se atribuir um nome como `VIOLÃO 2` ou `VIOLÃO YAMAHA`.

---

## 4. Canais MP3

### `l.0` e `l.1` — MP3

Os dois canais estão configurados como MP3:

- Fonte: `li.0` e `li.1`;
- EQ: `Mp3`;
- Dinâmica: `Mp3`;
- Gate: `Mp3`;
- Ganho gravado: `0.4`;
- Mute: desativado;
- Gate: em bypass;
- Phantom power: desligado.

### Avaliação

A configuração é **coerente** para entradas de reprodução. O gate em bypass é normalmente uma escolha adequada para música reproduzida, pois evita cortes artificiais no início ou no fim de trechos.

A entrada `l.1` também aparece com gravação multipista ativada (`mtkrec=1`), o que deve ser confirmado caso a intenção seja gravar o MP3 juntamente com os restantes canais.

---

## 5. Análise do retorno e dos auxiliares

O auxiliar `a.7` está identificado como `RETORNO`.

Há envios para esse retorno provenientes de vários canais, incluindo:

- Cajón;
- Baixo;
- Teclado;
- Microfones de vozes;
- Guitarra;
- Violão.

Os canais vocais apresentam envios relativamente elevados para o retorno, o que é coerente se os cantores precisarem de se ouvir.

O canal de púlpito não aparece com um envio equivalente para `a.7`. Isso não é necessariamente um erro: pode ser uma decisão para evitar que a voz do púlpito seja enviada aos músicos. Contudo, deve ser confirmado com o responsável pelo som.

Também existem envios para outros auxiliares nos canais de guitarra e violão. Como esses auxiliares não estão todos nomeados, recomenda-se identificar a finalidade de `a.8`, `a.9` e dos restantes buses utilizados.

---

## 6. Verificações prioritárias na mesa

### Prioridade alta

1. **Confirmar se os canais devem realmente estar mutados.**
   
   Todos os canais físicos `i.0` a `i.13` apresentam `mute=1`. Se a configuração foi guardada durante uma preparação ou desmontagem, isso pode ser intencional. Se for para utilização imediata, é o principal problema encontrado.

2. **Confirmar a necessidade de phantom power.**
   
   O ficheiro tem phantom desligado. Isso é correto para microfones dinâmicos e recetores sem fio, mas não para microfones condensadores ou algumas caixas DI ativas. Não se deve ativar phantom sem confirmar o equipamento ligado.

3. **Confirmar o canal `i.13`.**
   
   Nomear o segundo violão reduz o risco de operar o canal errado.

### Prioridade média

4. **Decidir se o gate deve permanecer em bypass.**
   
   Para vozes, um gate ligeiro pode reduzir ruído, mas um ajuste agressivo pode cortar palavras. Como todos os gates estão em bypass, a decisão parece ter sido conservadora.

5. **Confirmar a dinâmica da guitarra.**
   
   O compressor/dinâmica está em bypass apenas nesse canal. Se a guitarra for ligada através de pedaleira, amplificador ou processador externo, isso pode estar correto. Se estiver ligada diretamente, deve ser testada.

6. **Confirmar se o púlpito precisa de retorno.**
   
   Se o orador não utiliza monitor, a ausência de envio para `RETORNO` pode ser esperada. Se utiliza retorno, o canal deve ser enviado ao auxiliar adequado.

### Prioridade baixa

7. **Nomear todos os auxiliares utilizados.**
   
   Apenas `a.7` está claramente identificado como `RETORNO`. Nomear os restantes auxiliares facilita a operação e reduz erros.

8. **Ajustar os nomes para maior clareza.**
   
   Nomes como `MIC AMARELO` são úteis para identificação física, mas podem ser complementados com a função, por exemplo `MIC AMARELO - VOZ FEM.`.

---

## 7. Veredito final

### Classificação geral: **coerente, mas requer validação operacional**

A relação entre canais e presets está correta na maior parte dos casos. Não foram encontrados erros evidentes como:

- Canal chamado baixo com preset de voz;
- Canal de voz masculina com preset de instrumento;
- Violão configurado com preset de teclado;
- Microfone sem fio configurado como entrada de linha;
- Fonte física incompatível com o canal nomeado.

As principais questões não são de identidade dos canais, mas de **estado operacional e roteamento**:

- canais físicos mutados;
- gates em bypass;
- guitarra sem compressão;
- segundo violão sem nome;
- púlpito sem envio aparente para o retorno;
- auxiliares parcialmente sem identificação.

A configuração pode ser considerada uma boa base para o culto, desde que estes pontos sejam confirmados com a mesa ligada, observando os medidores de entrada e testando cada canal no local.

