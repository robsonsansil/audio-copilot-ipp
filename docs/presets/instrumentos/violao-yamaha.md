# Perfil de Canal — Violão Yamaha APX-6A

> **Canal:** CH 5 (ou conforme patch)
>
> **Mesa:** Soundcraft Ui24R
>
> **Sistema de PA:**
>
> • 2 × Dommer Active 12A (PA Principal)
>
> • 2 × LL Audio Slim Line 208A (Subwoofers)
>
> • 2 × Monitores de Palco Leacs M15 Passivo
>
> **Aplicação:** Violão base e dedilhados para louvor congregacional
>
> **Instrumento:** Yamaha APX-6A Eletroacústico (Thinline)
>
> **Ligação:** Direct Box → Ui24R
>
> **Uso predominante:** Base harmônica do louvor
>
> **Versão:** 2.0
>
> **Status:** ✅ Validado em campo

---

# Objetivo

Produzir um violão com:

- Timbre natural;
- Excelente definição;
- Graves equilibrados;
- Médios limpos;
- Brilho suave;
- Redução da característica metálica do captador piezo;
- Excelente integração com os vocais;
- Baixo risco de microfonia.

O Yamaha APX-6A possui corpo fino (Thinline), característica que naturalmente produz menos graves e maior destaque nos médios e agudos. Este preset foi desenvolvido para compensar essas características, mantendo um som encorpado, natural e confortável para a congregação.

---

# MIX

## Gain

Ajustar individualmente.

Objetivo:

**Picos entre -12 dBFS e -6 dBFS.**

Nunca utilizar o ganho para compensar volume.

---

## Fader

Ponto inicial:

**0 dB (Unity)**

O volume deve ser ajustado exclusivamente pelo fader.

---

# Configuração do Violão

Antes de ajustar a mesa, recomenda-se configurar o pré-amplificador do violão da seguinte forma:

| Controle | Ajuste |
|-----------|--------|
| Volume | **100%** |
| Bass | Centro |
| Middle | Centro |
| Treble | Centro |
| Presence | Centro (quando disponível) |
| Notch Filter | OFF |
| Phase | Normal |

A equalização principal deve ser realizada na Ui24R.

---

# Equalizador

## 🔵 HPF

**80 Hz**

Slope:

**12 dB/Oct**

Remove graves desnecessários preservando o corpo do instrumento.

---

## 🟢 Banda 1

**140 Hz**

**+2 dB**

Q ≈ **0,8**

Compensa a menor resposta de graves do corpo fino do APX-6A, proporcionando maior sustentação harmônica.

---

## 🔴 Banda 2

**350 Hz**

**-2 dB**

Q ≈ **1,2**

Reduz a ressonância característica da caixa e melhora a clareza da mix.

---

## 🟣 Banda 3

**2,8 kHz**

**+2 dB**

Q ≈ **1,0**

Realça a definição das batidas e dedilhados, mantendo excelente inteligibilidade.

---

## 🟡 Banda 4

**6 kHz**

**-1 dB**

Q ≈ **0,8**

Suaviza o brilho excessivo típico do captador piezo Yamaha, deixando o timbre mais natural.

---

## 🟠 LPF

**11 kHz**

Slope:

**12 dB/Oct**

Reduz frequências muito altas responsáveis pelo som metálico do captador piezo.

---

# Gate

**Desligado (OFF)**

### Objetivo

Não utilizar Gate neste canal.

### Justificativa

Durante os testes verificou-se que o Gate pode cortar o sustain natural dos acordes e prejudicar dedilhados suaves.

Como o violão possui ampla dinâmica, optou-se por manter o canal permanentemente aberto.

---

# Compressor

**Threshold:**

**-22 dB**

**Ratio:**

**2,5:1**

**Attack:**

20 ms

**Release:**

180 ms

**Make-up Gain:**

0 dB

**Soft Knee:**

Ligado

### Objetivo

Controlar diferenças entre batidas e dedilhados, mantendo a expressividade e a dinâmica natural do músico.

---

# Auxiliares (Monitores)

## PA

Enviar normalmente para o LR.

---

## Monitor

Enviar apenas a quantidade necessária.

Prioridade recomendada:

- Próprio violão;
- Voz principal;
- Teclado;
- Baixo;
- Cajón.

Ajustar conforme a necessidade do músico durante o ensaio.

---

# FX

## Reverb

Tipo:

**Hall**

Tempo:

**1,6 s**

Pré Delay:

**15 ms**

Send:

**-22 dB**

### Objetivo

Adicionar uma leve ambiência preservando a definição das notas e acordes.

---

## Delay

**Desligado**

---

# Característica Sonora Esperada

✔ Violão natural

✔ Graves equilibrados

✔ Médios limpos

✔ Excelente definição

✔ Brilho suave

✔ Redução do efeito metálico do piezo

✔ Excelente integração com os vocais

✔ Boa presença na mix

✔ Timbre confortável para a congregação

---

# Observações Operacionais

- Utilizar preferencialmente Direct Box de boa qualidade.
- Ajustar sempre o ganho pelo medidor da Ui24R.
- Manter o pré do violão em posição neutra.
- Caso o timbre fique metálico, reduzir primeiro a **🟡 Banda 4 (6 kHz)**.
- Caso falte corpo, aumentar discretamente a **🟢 Banda 1 (140 Hz)**.
- Se faltar definição, aumentar levemente a **🟣 Banda 3 (2,8 kHz)**.
- Evitar equalizações exageradas no pré do instrumento.

---

# Filosofia deste Perfil

Este preset foi desenvolvido especificamente para a estrutura da **Igreja Presbiteriana de Piracicaba**, considerando:

- Mesa **Soundcraft Ui24R**;
- **2× Dommer Active 12A** (PA Principal);
- **2× LL Audio Slim Line 208A** (Subwoofers);
- **2× Monitores Leacs M15 Passivo**;
- Violão **Yamaha APX-6A Thinline** ligado por Direct Box.

A filosofia adotada é compensar as características naturais do APX-6A — corpo fino, menor resposta de graves e maior presença nos médios/agudos — preservando seu excelente ataque e definição, mas aproximando seu timbre do comportamento de um violão acústico tradicional.

---

# Histórico de Revisões

## Versão 2.0

- Documentação padronizada.
- Inclusão da descrição completa do sistema de sonorização.
- Gate removido.
- Equalização refinada para compensar o corpo Thinline do APX-6A.
- Compressor suavizado.
- Reverb refinado.
- Filosofia do preset revisada para maior naturalidade.

## Versão 1.0

- Criação do preset específico para o Yamaha APX-6A.
- Otimização para louvor congregacional.
