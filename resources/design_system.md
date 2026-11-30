# Audio Copilot IPP

# Design System

Versão: 1.0

---

# Objetivo

O Design System define todas as regras visuais utilizadas pelo Audio Copilot IPP.

Seu objetivo é garantir consistência, reutilização, organização e facilidade de manutenção durante toda a evolução do projeto.

Todas as telas, componentes, ícones, imagens e temas devem seguir este documento.

---

# Filosofia do Projeto

O Audio Copilot IPP deve transmitir:

- simplicidade;
- organização;
- confiabilidade;
- inteligência;
- rapidez;
- profissionalismo.

A interface deve auxiliar o operador de áudio sem gerar distrações.

---

# Inspirações

O design do sistema é inspirado em softwares profissionais de áudio, como:

- Soundcraft Ui24R
- Allen & Heath CQ
- Waves
- Studio One
- Yamaha DM7

O objetivo não é copiar essas interfaces, mas utilizar seus princípios de organização, clareza e eficiência.

---

# Identidade Visual

## Estilo

A interface deve possuir aparência:

- moderna;
- limpa;
- minimalista;
- profissional;
- consistente.

Não utilizar elementos visuais exagerados.

---

# Paleta Oficial

| Nome | Cor |
|------|------|
| Primary | #2563EB |
| Primary Light | #60A5FA |
| Success | #22C55E |
| Warning | #F59E0B |
| Danger | #EF4444 |
| Background Dark | #1E1E1E |
| Background Light | #F8F9FA |
| Surface | #2D2D2D |
| Border | #D1D5DB |

---

# Tipografia

Fonte principal:

- Segoe UI (Windows)

Alternativas:

- Noto Sans
- SF Pro

A interface deverá manter hierarquia clara entre:

- títulos;
- subtítulos;
- conteúdo;
- informações auxiliares.

---

# Ícones

Todos os ícones deverão seguir o mesmo padrão.

Características:

- SVG
- Outline
- Cantos arredondados
- Traço uniforme
- Fundo transparente

Não misturar estilos diferentes.

---

# Ilustrações

As imagens do sistema deverão ser:

- vetoriais;
- flat;
- fundo transparente;
- mesma paleta de cores;
- mesmo nível de detalhamento;
- perspectiva levemente isométrica ou frontal.

Nunca utilizar fotografias misturadas com ilustrações.

---

# Logos

Todos os módulos deverão possuir identidade visual compatível com o logo principal.

Exemplos:

- Audio Copilot IPP
- Projetos
- Eventos
- Equipamentos
- Presets
- Biblioteca
- Mixer
- Monitor

---

# Estrutura dos Recursos

resources/

icons/
    actions/
    sidebar/
    toolbar/
    status/

images/
    instruments/
    microphones/
    equipments/
    cables/
    logos/
    backgrounds/

themes/
    dark/
    light/

---

# Convenção de Nomes

Todos os arquivos deverão utilizar:

- letras minúsculas;
- sem espaços;
- separados por underline.

Exemplos:

violao.png

mesa_digital.png

favorite_fill.svg

stage_box.png

---

# ResourceLibrary

Todo acesso aos recursos deverá ocorrer através da classe:

ResourceLibrary

Nunca utilizar caminhos absolutos na interface.

---

# ResourceManager

Toda carga de:

- ícones;
- imagens;
- pixmaps;

deverá ocorrer exclusivamente pelo ResourceManager.

---

# Componentes

Todos os componentes da interface devem reutilizar:

- ícones oficiais;
- imagens oficiais;
- cores oficiais;
- tipografia oficial.

---

# Temas

O sistema deverá possuir suporte nativo para:

- Light
- Dark

Novos temas poderão ser adicionados futuramente sem alteração da interface.

---

# Evolução

Este documento será atualizado conforme novas funcionalidades forem incorporadas ao Audio Copilot IPP.

Toda alteração visual deverá ser refletida neste documento.