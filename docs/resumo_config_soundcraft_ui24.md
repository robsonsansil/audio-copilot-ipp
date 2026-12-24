# Resumo da configuração da mesa de mistura

## Identificação do documento

O ficheiro analisado é uma configuração em formato JSON de uma mesa de mistura digital **Soundcraft Ui24**, aparentemente preparada para sonorização de um culto religioso, conforme indica o nome `CULTO_MESA_CONFIG`.

---

## Resumo para leigo

Este documento não é uma gravação de áudio, uma música ou um texto sobre o culto. É uma espécie de **“memória de configuração” da mesa de som**.

Ele guarda informações como:

- Que instrumentos e microfones estão ligados a cada entrada;
- Os nomes atribuídos a cada canal;
- Como o som deve ser equalizado;
- Como controlar o volume e a dinâmica de cada fonte;
- Para onde cada sinal deve ser enviado;
- Quais saídas alimentam o som principal, os retornos, os auscultadores e o computador.

A configuração identifica os seguintes canais principais:

- Cajón;
- Baixo;
- Teclado;
- Guitarra;
- Violão;
- Microfones para vozes femininas e masculinas;
- Microfone do púlpito;
- Dois microfones sem fio;
- Duas entradas para MP3.

Também existe uma saída chamada **“RETORNO”**, provavelmente destinada a uma coluna de retorno ou monitor no palco, para que os músicos e/ou participantes possam ouvir o som.

Em termos simples, este ficheiro permite que a mesa seja configurada rapidamente para um culto, sem que seja necessário ajustar tudo manualmente de cada vez.

---

## Resumo técnico

O ficheiro é um objeto JSON com **6.489 parâmetros**, contendo o estado e a configuração de uma mesa identificada pelos seguintes metadados:

- **Modelo:** `ui24`, correspondente à Soundcraft Ui24;
- **Firmware:** `3.4.8318-ui24`;
- **Tipo declarado:** `8ch`;
- **Schema:** versão `6`;
- **Flavour:** `1`.

### 1. Entradas físicas

As entradas físicas `hw.0` a `hw.19` estão mapeadas para os canais da mesa. Os canais utilizados e nomeados são:

| Canal | Nome | Fonte | Preset de processamento |
|---|---|---|---|
| `i.0` | CAJON | `hw.0` | Cajón |
| `i.1` | BAIXO | `hw.1` | Baixo C.L. 200 Bass |
| `i.2` | TECLADO | `hw.2` | Teclado |
| `i.3` | MIC AMARELO | `hw.3` | Vocal Feminino |
| `i.4` | MIC VERMELHO | `hw.4` | Vocal Masculino |
| `i.5` | MIC VERDE | `hw.5` | Vocal Masculino |
| `i.6` | PULPITO | `hw.6` | Púlpito |
| `i.7` | GUITARRA | `hw.7` | Guitarra |
| `i.8` | MIC ROXO | `hw.8` | Vocal Feminino |
| `i.9` | VIOLÃO | `hw.9` | Violão Martin |
| `i.10` | MIC AZUL | `hw.10` | Vocal Feminino |
| `i.11` | MIC SEM FIO 1 | `hw.11` | Mic Sem Fio |
| `i.12` | MIC SEM FIO 2 | `hw.12` | Mic Sem Fio |
| `i.13` | Sem nome | `hw.13` | Violão Yamaha |

Os canais `i.14` a `i.19` estão disponíveis, mas sem nome e sem preset específico configurado.

### 2. Entradas de linha e MP3

Existem duas entradas de linha:

- `l.0` — MP3;
- `l.1` — MP3.

Ambas estão associadas aos sinais `li.0` e `li.1`. Além disso, os canais `i.20` e `i.21` também fazem referência a processamento de MP3.

A entrada `l.1` apresenta alguns parâmetros diferentes dos canais comuns, incluindo:

- Ganho configurado;
- EQ ativo;
- Compressor/dinâmica;
- Gravação multipista (`mtkrec`) ativada;
- Roteamento para saídas auxiliares.

### 3. Processamento de áudio

A configuração inclui parâmetros para:

- **EQ:** filtros passa-altas, passa-baixas e várias bandas paramétricas;
- **Gate:** redução ou corte de ruído quando o sinal está abaixo de determinado nível;
- **Dinâmica/compressor:** controlo da variação de volume;
- **De-esser:** disponível, embora aparentemente desativado na maioria dos canais;
- **Delay:** configurado por canal;
- **Phantom power:** parâmetro disponível, mas sem indicação de estar ativado nos canais analisados;
- **Panorama:** normalmente centrado, com valor `0.5`;
- **Mute e solo:** estados individuais de cada canal;
- **Auxiliares e efeitos:** envios independentes por canal.

Muitos parâmetros apresentam valores padrão ou neutros. Por exemplo, vários canais têm as bandas de EQ com ganho em torno de `0.5`, panorama central e envios auxiliares em `0`. Isto sugere que a configuração contém uma estrutura pronta, mas nem todos os canais foram profundamente personalizados.

### 4. Barramentos auxiliares

Estão definidos vários barramentos auxiliares `a.0` a `a.9`.

O auxiliar `a.7` está nomeado como:

> **RETORNO**

As saídas auxiliares estão encaminhadas da seguinte forma:

- `hwoutaux.0` → `a.0`;
- `hwoutaux.1` → `a.1`;
- `hwoutaux.2` → `a.2`;
- `hwoutaux.3` → `a.3`;
- `hwoutaux.4` → `a.4`;
- `hwoutaux.5` → `a.5`;
- `hwoutaux.6` → `a.6`;
- `hwoutaux.7` → `a.7`;
- `hwoutaux.8` e `hwoutaux.9` → sem fonte atribuída.

Portanto, existem oito saídas auxiliares com fonte definida, sendo a sétima identificada especificamente como retorno.

### 5. Saídas principais

O barramento principal `m` está nomeado como **MASTER** e é encaminhado para:

- `hwoutm.0` → `m.0`;
- `hwoutm.1` → `m.1`.

Isto corresponde, em termos práticos, à saída estéreo principal da mesa.

Há também quatro saídas para auscultadores:

- `hp.0` a `hp.3`;

E quatro saídas DSP para auscultadores:

- `hpdsp.0` a `hpdsp.3`.

### 6. Integração com computador/DAW

O ficheiro contém 32 canais USB/DAW, através das entradas `usbdaw.0` a `usbdaw.31`.

O mapeamento inclui:

- `usbdaw.0` e `usbdaw.1` → saída Master;
- `usbdaw.2` a `usbdaw.9` → auxiliares `a.0` a `a.7`;
- `usbdaw.10` a `usbdaw.29` → entradas físicas `hw.0` a `hw.19`;
- `usbdaw.30` e `usbdaw.31` → entradas MP3 `li.0` e `li.1`.

Isto permite enviar os canais individuais e os mixes para um computador, por exemplo para gravação multipista, transmissão ou processamento numa DAW.

### 7. Efeitos

Existem quatro espaços de efeitos identificados por `f.0` a `f.3`. Os parâmetros incluem:

- Tipo de efeito;
- Mistura entre sinal original e processado;
- BPM;
- Parâmetros específicos;
- Estado de bypass;
- Envio para auxiliares.

No entanto, os efeitos não estão identificados por nomes legíveis. Por isso, não é possível afirmar apenas a partir deste ficheiro se correspondem, por exemplo, a reverb, delay, chorus ou outro efeito específico.

---

## Conclusão

Este ficheiro é uma **pré-configuração operacional de uma Soundcraft Ui24 para um culto**, com canais de instrumentos, vozes, púlpito, MP3, saídas de retorno, sistema principal e integração USB com computador.

Ele define principalmente:

1. **O que está ligado à mesa;**
2. **Como cada canal deve ser tratado;**
3. **Como os sinais são distribuídos;**
4. **Quais saídas alimentam o sistema principal e os retornos;**
5. **Como os sinais podem ser enviados para gravação ou transmissão.**

> **Nota:** o documento não permite avaliar a qualidade real do som nem confirmar se todos os ajustes estão adequados ao espaço físico. Para isso seria necessário conhecer a aparelhagem ligada, a disposição das colunas, o local e, idealmente, ouvir ou medir o sistema em funcionamento.

