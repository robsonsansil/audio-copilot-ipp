# Audio Copilot

# Guia Oficial de Ilustrações

Versão: 2.0

---

# Objetivo

Este documento estabelece o padrão oficial para todas as ilustrações utilizadas no Audio Copilot.

Seu objetivo é garantir consistência visual, identidade própria, reutilização dos recursos gráficos e facilidade de manutenção durante todo o ciclo de vida do projeto.

Todas as novas ilustrações deverão seguir obrigatoriamente este guia.

---

# Filosofia

As ilustrações do Audio Copilot devem transmitir imediatamente a sensação de:

- tecnologia;
- organização;
- simplicidade;
- profissionalismo;
- modernidade;
- precisão.

As ilustrações não devem parecer:

- desenhos infantis;
- fotografias;
- cliparts;
- imagens genéricas de bancos de imagens.

Todo recurso visual deve aparentar pertencer ao mesmo produto.

---

# Estilo Visual

O estilo oficial adotado é:

**Flat Premium**

Inspirado em princípios de design utilizados por:

- Microsoft Fluent Design
- GitHub
- Linear
- Figma
- Notion

As referências servem apenas como inspiração de linguagem visual, sem reproduzir elementos gráficos específicos.

---

# Características Gerais

Todas as ilustrações deverão possuir:

- formas simples;
- poucas peças;
- excelente leitura em tamanhos reduzidos;
- aparência moderna;
- aspecto tecnológico;
- cantos arredondados;
- poucos detalhes;
- boa identificação mesmo quando reduzidas.

O objetivo é privilegiar clareza em vez de complexidade.

---

# Canvas Oficial

Tamanho padrão:

```
256 x 256 px
```

Área útil:

```
208 x 208 px
```

Margem de segurança:

```
24 px
```

Nenhum elemento importante deverá ultrapassar essa área útil.

---

# Grid

Todas as ilustrações deverão utilizar o mesmo grid de construção.

Objetivos:

- manter proporções;
- facilitar alinhamentos;
- padronizar escalas;
- simplificar futuras edições.

---

# Linhas

Espessura padrão:

```
4 px
```

Pontas:

```
Round
```

Junções:

```
Round
```

---

# Bordas

Raio padrão:

```
8 px
```

Elementos circulares deverão ser perfeitamente circulares.

Evitar formas irregulares.

---

# Paleta Oficial

## Cor Primária

```
#18D7F5
```

## Cor Secundária

```
#39C7FF
```

## Cor de Destaque

```
#8B5CF6
```

## Cor de Sucesso

```
#6EEB8F
```

## Branco

```
#FFFFFF
```

## Cinza Escuro

```
#1F2937
```

## Fundo Escuro

```
#07111F
```

---

# Gradientes

São permitidos.

Devem ser:

- suaves;
- discretos;
- elegantes.

Nunca utilizar gradientes agressivos ou com excesso de contraste.

---

# Sombras

Permitidas.

Sempre discretas.

Objetivo:

Adicionar leve profundidade.

Evitar sombras pesadas ou exageradas.

---

# Contornos

Os contornos devem ser:

- limpos;
- contínuos;
- simples.

Evitar excesso de detalhes.

---

# Profundidade

As ilustrações devem transmitir leve sensação tridimensional.

Nunca devem parecer:

- fotografias;
- objetos 3D realistas;
- renderizações.

---

# Escalabilidade

Toda ilustração deverá permanecer perfeitamente identificável em:

- 32 px
- 48 px
- 64 px
- 128 px
- 256 px
- 512 px

---

# Formato Oficial

## Arquivo Mestre

Todo recurso gráfico deverá ser produzido inicialmente em:

```
SVG
```

O SVG será sempre considerado a fonte oficial.

---

## Exportações Oficiais

As versões utilizadas pela aplicação serão exportadas em:

```
PNG
```

Tamanhos oficiais:

- 32 px
- 48 px
- 64 px
- 128 px
- 256 px
- 512 px

---

# Organização dos Arquivos

A estrutura oficial será:

```text
resources/

├── source/
│   └── illustrations/
│       ├── instruments/
│       ├── microphones/
│       ├── equipments/
│       └── cables/
│
└── illustrations/
    ├── instruments/
    ├── microphones/
    ├── equipments/
    └── cables/
```

### source/

Contém exclusivamente os arquivos mestres (SVG).

Nunca será utilizada diretamente pela aplicação.

### illustrations/

Contém apenas os PNG exportados para uso pelo software.

---

# Nomenclatura dos Arquivos

Todos os arquivos deverão utilizar:

- letras minúsculas;
- sem acentos;
- sem espaços;
- palavras separadas por "_".

Exemplos:

```
violao.svg
guitarra.svg
baixo.svg

mesa_digital.svg

stage_box.svg

microfone_dinamico.svg

cabo_xlr.svg

cabo_p10.svg
```

Nunca utilizar:

```
Violão.svg

Meu Violão.svg

violao FINAL.svg
```

---

# Biblioteca Oficial

## Instrumentos

- violao
- guitarra
- baixo
- piano
- teclado
- cajon
- bateria
- percussao
- violino
- saxofone
- trompete
- violoncelo
- flauta
- playback
- coral

---

## Microfones

- dinamico
- condensador
- headset
- lapela
- gooseneck
- wireless
- pulpito

---

## Equipamentos

- mesa_digital
- stage_box
- interface
- amplificador
- rack
- monitor
- caixa_pa
- subwoofer
- di_box
- compressor
- equalizador
- notebook
- tablet

---

## Cabos

- cabo_xlr
- cabo_p10
- cabo_p2
- cabo_speakon
- cabo_hdmi
- cabo_usb
- cabo_rede
- cabo_energia

---

# Backgrounds

Os fundos oficiais deverão seguir a identidade visual do Audio Copilot.

Características:

- discretos;
- tecnológicos;
- modernos;
- baixa distração visual;
- poucos elementos;
- leves gradientes;
- boa legibilidade para widgets e textos.

Nunca competir visualmente com a interface.

---

# Compatibilidade com os Ícones

As ilustrações deverão compartilhar a mesma linguagem visual dos ícones oficiais.

Porém:

- não devem substituir ícones;
- não devem competir visualmente com eles;
- devem servir como complemento visual.

---

# Animações

Quando utilizadas:

Priorizar:

- Fade
- Scale
- Slide
- Pulse

Evitar:

- rotações exageradas;
- movimentos excessivos;
- animações chamativas.

---

# Princípio Fundamental

Toda nova ilustração deve parecer ter sido criada pela mesma equipe responsável pela identidade visual do Audio Copilot.

Ao visualizar qualquer recurso gráfico, o usuário deve reconhecer imediatamente que ele pertence ao ecossistema visual do software.

Consistência visual é mais importante do que criatividade individual.

---

# Referências de Design

A identidade visual do Audio Copilot inspira-se em princípios utilizados por produtos reconhecidos internacionalmente pela clareza e consistência de design, incluindo:

- Microsoft Fluent Design
- GitHub
- Figma
- Linear
- Notion

Essas referências servem apenas como inspiração para linguagem visual, organização e princípios de design, sem reproduzir elementos gráficos, ilustrações ou ícones específicos.

---

# Controle de Qualidade

Antes de uma nova ilustração ser considerada concluída, ela deverá atender aos seguintes critérios:

- aparência consistente com a identidade visual do Audio Copilot;
- utilização correta da paleta oficial;
- proporções padronizadas;
- leitura clara em 32 px;
- arquivo SVG válido como fonte oficial;
- exportação PNG gerada corretamente;
- nomenclatura conforme o padrão estabelecido;
- armazenamento na pasta correta do projeto.

Somente após atender a todos esses requisitos a ilustração poderá integrar oficialmente a biblioteca do Audio Copilot.
