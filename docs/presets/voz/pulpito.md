# Perfil de Canal — Microfone do Púlpito

> **Canal:** CH 7 (Púlpito)
>
> **Mesa Digital:** Soundcraft Ui24R
>
> **PA Principal:** 2 × Donner Clarity 300A
>
> **Subwoofers:** 2 × LL Audio / Donner SB-12A (ativos 12")
>
> **Monitores:** 2 × Monitores ativos de palco
>
> **Aplicação:** Pregação, leitura bíblica, avisos e estudos
>
> **Microfone:** Gooseneck (pescoço de ganso) condensador
>
> **Sistema:** PA estéreo + 2 Subwoofers + 2 Monitores
>
> **Versão:** 3.0
>
> **Status:** ✅ Validado em campo

---

# Sistema de Referência

Este preset foi desenvolvido especificamente para o sistema de sonorização da Igreja Presbiteriana de Piracicaba.

Características consideradas durante a regulagem:

- PA principal com resposta aproximada de **150 Hz a 16 kHz**
- Graves reproduzidos predominantemente pelos subwoofers
- Pregadores com diferentes características vocais
- Operação realizada por voluntários
- Prioridade máxima para inteligibilidade da Palavra

---

# Objetivo

Produzir uma voz:

- Extremamente inteligível
- Natural
- Muito confortável
- Livre de plosivas ("P" e "B")
- Com mínima tendência à microfonia
- Fácil de operar por qualquer integrante da equipe

Neste preset, a prioridade é eliminar os impactos das plosivas, mesmo que isso reduza ligeiramente o corpo da voz.

---

# MIX

## Gain

Ajustar individualmente.

Objetivo:

**Picos entre -12 dBFS e -6 dBFS**

Nunca utilizar o ganho para aumentar o volume.

---

## Fader

Ponto inicial:

**0 dB (Unity)**

Realizar os ajustes de volume apenas pelo fader.

---

# Equalizador

## 🔵 HPF

**200 Hz**

Slope:

**12 dB/Oct**

### Objetivo

Eliminar praticamente toda a energia de baixa frequência responsável por:

- plosivas;
- vibração do púlpito;
- ruídos de piso;
- impacto excessivo nos subwoofers.

---

## 🟢 Banda 1

**220 Hz**

**-3 dB**

Q ≈ **1,2**

### Objetivo

Reduzir o excesso de corpo da voz, diminuindo ainda mais os impactos das letras "P" e "B".

---

## 🔴 Banda 2

**140 Hz**

**-4 dB**

Q ≈ **2,0**

### Objetivo

Atenuar especificamente a região crítica das plosivas.

Este é um dos principais ajustes deste preset.

---

## 🟣 Banda 3

**2,4 kHz**

**+1,5 dB**

Q ≈ **1,0**

### Objetivo

Melhorar a articulação das palavras.

Compensa naturalmente a redução dos graves.

---

## 🟡 Banda 4

**4,5 kHz**

**+1 dB**

Q ≈ **0,9**

### Objetivo

Adicionar definição sem tornar a voz agressiva.

---

## 🟠 LPF

**16 kHz**

Slope:

**12 dB/Oct**

### Objetivo

Eliminar ruídos muito agudos desnecessários.

---

# De-Esser

**Frequência**

6,2 kHz

**Threshold**

Ajustar conforme necessidade.

### Objetivo

Controlar:

- S
- X
- CH

Preservando a naturalidade da voz.

---

# Gate

**Desligado**

### Objetivo

Não utilizar Gate neste canal.

Durante os testes em campo verificou-se que o Gate ocasionava:

- corte do início das palavras;
- fechamento durante falas mais suaves;
- sensação de falhas no áudio.

Como normalmente apenas uma pessoa fala por vez, o benefício do Gate não compensa seus efeitos colaterais.

---

# Compressor

**Threshold**

-18 dB

**Ratio**

2,5:1

**Attack**

25 ms

**Release**

180 ms

**Make-up Gain**

0 dB

**Soft Knee**

Ligado

### Objetivo

Uniformizar pequenas diferenças de intensidade mantendo a voz natural.

A compressão foi propositalmente mantida leve.

---

# Auxiliares (Monitores)

Normalmente:

**Não enviar retorno ao púlpito.**

Caso seja necessário:

Enviar apenas uma pequena quantidade da própria voz.

Sempre reduzir o retorno antes de alterar a equalização.

---

# FX

**Reverb**

Desligado

**Delay**

Desligado

A Palavra deve permanecer completamente inteligível.

---

# Característica Sonora Esperada

✔ Voz extremamente clara

✔ Excelente inteligibilidade

✔ Plosivas praticamente eliminadas

✔ Baixa fadiga auditiva

✔ Pouquíssima energia nos subwoofers

✔ Baixo risco de microfonia

✔ Operação simples

✔ Som consistente para diferentes pregadores

---

# Observações Operacionais

- Este preset prioriza a clareza da Palavra acima do corpo da voz.
- Pequena perda de graves é considerada aceitável para eliminar plosivas.
- Antes de alterar qualquer equalização, verificar sempre o posicionamento do microfone.
- O ideal é que a cápsula permaneça entre **8 e 12 cm abaixo da boca**, apontada levemente para o queixo.
- Evitar que o fluxo de ar atinja diretamente a cápsula.
- Em caso de microfonia, reduzir primeiro o envio aos monitores antes de alterar o EQ.

---

# Filosofia deste Perfil

Este preset foi desenvolvido especificamente para o sistema da Igreja Presbiteriana de Piracicaba.

A prioridade absoluta é garantir que a Palavra seja compreendida por toda a congregação sem distrações causadas por plosivas, excesso de graves ou oscilações provocadas pelo Gate.

A filosofia adotada é simples:

**É preferível uma voz ligeiramente mais leve do que uma voz com impactos de "P" e "B" que desviem a atenção da mensagem.**

---

# Histórico de Revisões

## Versão 3.0

- Revisão completa do preset.
- Sistema de referência documentado.
- Gate removido.
- HPF elevado para **200 Hz**.
- Equalização otimizada para máxima redução das plosivas.
- LPF ajustado para **16 kHz**, compatível com o PA.
- Compressor refinado para maior naturalidade.
