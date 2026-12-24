# Perfil de Canal — Violão Martin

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
> **Instrumento:** Martin Special Grand Performance Cutaway Road Series (Eletroacústico)
>
> **Ligação:** Direct Box → Ui24R
>
> **Uso predominante:** Base harmônica do louvor
>
> **Versão:** 4.0
>
> **Status:** ✅ Validado em campo

---

# Objetivo

Produzir um violão com:

- Timbre natural;
- Excelente definição;
- Graves controlados;
- Médios limpos;
- Boa presença na mix;
- Brilho suave;
- Excelente inteligibilidade dos acordes;
- Fácil integração com vozes, teclado, baixo e cajón;
- Baixo risco de microfonia.

O objetivo deste preset é fazer com que o violão seja percebido pela congregação como um instrumento de sustentação harmônica, presente sem competir com as vozes.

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
| Presence | Centro |
| Notch Filter | OFF |
| Phase | Normal |

A equalização principal deve ser realizada na Ui24R.

---

# Equalizador

## 🔵 HPF

**80 Hz**

Slope:

**12 dB/Oct**

Remove graves que pertencem ao baixo e aos subwoofers, preservando toda a musicalidade do instrumento.

---

## 🟢 Banda 1

**120 Hz**

**-2 dB**

Q ≈ **0,8**

Reduz excesso de graves sem retirar o corpo natural do violão.

---

## 🔴 Banda 2

**300 Hz**

**-3 dB**

Q ≈ **1,2**

Remove a característica de "caixa de madeira", proporcionando maior definição.

---

## 🟣 Banda 3

**2,8 kHz**

**+2 dB**

Q ≈ **1,0**

Melhora a definição das batidas e dos dedilhados, permitindo que o violão apareça na mix sem aumento excessivo de volume.

---

## 🟡 Banda 4

**6 kHz**

**+1 dB**

Q ≈ **0,8**

Adiciona brilho natural e articulação, sem deixar o captador piezo agressivo.

---

## 🟠 LPF

**12 kHz**

Slope:

**12 dB/Oct**

Remove frequências extremamente altas e ruídos característicos do captador piezo, tornando o timbre mais próximo de um violão microfonado.

---

# Gate

**Desligado (OFF)**

### Objetivo

Não utilizar Gate neste canal.

### Justificativa

Durante os testes realizados verificou-se que o Gate pode cortar o sustain natural dos acordes e gerar uma sensação artificial durante dedilhados e passagens mais suaves.

Como o violão é um instrumento de dinâmica ampla, optou-se por manter o canal permanentemente aberto.

---

# Compressor

**Threshold:**

**-20 dB**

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

Controlar diferenças entre dedilhados e batidas, mantendo a dinâmica natural e proporcionando estabilidade ao instrumento durante todo o louvor.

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

**-20 dB**

### Objetivo

Adicionar uma leve ambiência sem comprometer a definição dos acordes e dedilhados.

---

## Delay

**Desligado**

---

# Característica Sonora Esperada

✔ Violão natural

✔ Excelente definição

✔ Graves controlados

✔ Médios limpos

✔ Brilho suave

✔ Boa presença na mix

✔ Excelente inteligibilidade

✔ Integração com vozes

✔ Excelente para batidas e dedilhados

✔ Timbre confortável para a congregação

---

# Observações Operacionais

- Utilizar preferencialmente Direct Box de boa qualidade.
- Ajustar sempre o ganho pelo medidor da Ui24R.
- Manter o pré do violão em posição neutra e realizar a equalização na mesa.
- Se faltar definição, aumentar discretamente a **🟣 Banda 3 (2,8 kHz)**.
- Caso o timbre fique metálico, reduzir primeiro a **🟡 Banda 4 (6 kHz)**.
- Se houver excesso de graves, reduzir a **🟢 Banda 1 (120 Hz)** antes de diminuir o volume geral.

---

# Filosofia deste Perfil

Este preset foi desenvolvido especificamente para a estrutura da **Igreja Presbiteriana de Piracicaba**, considerando:

- Mesa **Soundcraft Ui24R**;
- **2× Dommer Active 12A** (PA Principal);
- **2× LL Audio Slim Line 208A** (Subwoofers);
- **2× Monitores Leacs M15 Passivo**;
- Violão **Martin Special Grand Performance Cutaway Road Series** ligado por Direct Box.

A filosofia adotada é preservar o timbre característico do Martin, realizando apenas pequenas correções para melhorar sua integração com os demais instrumentos e vozes, evitando equalizações exageradas e processamento desnecessário.

---

# Histórico de Revisões

## Versão 4.0

- Documentação padronizada.
- Inclusão da descrição completa do sistema de sonorização.
- Inclusão do modelo exato do violão.
- Gate removido.
- Equalização refinada para preservar o timbre natural do Martin.
- Compressor suavizado.
- Filosofia do preset revisada para máxima naturalidade.

## Versão 3.0

- Revisão completa do preset.
- Otimização para louvor congregacional.
```
