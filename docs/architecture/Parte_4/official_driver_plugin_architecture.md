# Parte 4-A — Official Driver Plugin Architecture Specification

## Status

🚧 Em elaboração

---

# Objetivo

Esta especificação define a arquitetura oficial dos **Official Driver Plugins**
do Audio Copilot IPP.

Todos os fabricantes suportados pelo projeto deverão seguir integralmente
esta arquitetura.

O objetivo é garantir:

- Padronização entre fabricantes
- Baixo acoplamento
- Alta coesão
- Reutilização de código
- Facilidade de manutenção
- Facilidade de expansão
- Testabilidade
- Escalabilidade
- Consistência entre implementações

Esta arquitetura servirá como referência para todos os Plugins Oficiais
existentes e futuros.

---

# Escopo

Esta especificação aplica-se a todos os fabricantes suportados pelo
Console Driver Framework.

Inclui:

- Soundcraft
- Behringer
- Midas
- Allen & Heath
- Yamaha
- Roland
- Duonn
- DiGiCo
- Avid
- SSL
- Waves
- PreSonus
- Mackie

Novos fabricantes deverão seguir esta mesma arquitetura.

---

# Objetivos Arquiteturais

A arquitetura dos Plugins Oficiais foi projetada para atender aos seguintes
princípios.

## Padronização

Todos os fabricantes devem possuir a mesma organização lógica.

O desenvolvedor deve ser capaz de navegar por qualquer Plugin sem precisar
aprender uma estrutura diferente para cada fabricante.

---

## Reutilização

Todo comportamento comum deve ser reutilizado.

Código duplicado deve ser evitado.

Sempre que possível, famílias diferentes compartilharão uma infraestrutura
comum.

---

## Separação de Responsabilidades

Cada módulo deverá possuir apenas uma responsabilidade.

Nenhum componente deverá acumular múltiplas funções.

---

## Extensibilidade

Novas famílias e novos modelos deverão ser adicionados sem necessidade
de modificar a infraestrutura existente.

---

## Baixo Acoplamento

As dependências entre componentes deverão ser mínimas.

Mudanças em um módulo não deverão provocar alterações em módulos
não relacionados.

---

## Testabilidade

Todos os componentes deverão ser facilmente testáveis de forma isolada.

A arquitetura deverá favorecer Unit Tests, Integration Tests e Mock Tests.

---

## Independência do Fabricante

O Console Driver Framework nunca deverá conhecer detalhes internos de um
fabricante.

Toda comunicação ocorrerá através dos contratos definidos pelo Framework.

---

# Estrutura Física

Todo Plugin Oficial deverá seguir a estrutura abaixo.

```text
official_driver/

│
├── metadata.py
├── plugin.py
├── constants.py
├── exceptions.py
├── __init__.py
│
├── common/
├── discovery/
├── connection/
├── transport/
├── registry/
├── capabilities/
├── converters/
├── synchronization/
├── health/
├── events/
├── models/
│
└── families/
    ├── family_a/
    ├── family_b/
    └── family_c/
```

Esta estrutura representa a organização oficial dos Plugins.

Todos os fabricantes deverão segui-la.

---

# Organização em Camadas

A arquitetura dos Plugins é dividida em camadas.

```text
Plugin

    │

    ▼

Discovery

    │

    ▼

Connection

    │

    ▼

Transport

    │

    ▼

Command Translation

    │

    ▼

Console
```

As camadas superiores nunca deverão acessar diretamente componentes das
camadas inferiores sem passar pelos contratos estabelecidos.

---

# Ciclo de Vida do Plugin

Todo Plugin Oficial deverá seguir o seguinte ciclo de vida.

```text
Inicialização

↓

Registro

↓

Descoberta

↓

Identificação

↓

Conexão

↓

Sincronização

↓

Operação

↓

Monitoramento

↓

Desconexão

↓

Finalização
```

Todas as implementações deverão respeitar esse fluxo.

---

# Componentes Obrigatórios

Todo Plugin Oficial deverá conter os seguintes componentes.

| Componente | Obrigatório |
|------------|-------------|
| metadata.py | ✅ |
| plugin.py | ✅ |
| constants.py | ✅ |
| common | ✅ |
| discovery | ✅ |
| connection | ✅ |
| transport | ✅ |
| registry | ✅ |
| converters | ✅ |
| capabilities | ✅ |
| events | ✅ |
| synchronization | ✅ |
| health | ✅ |
| models | ✅ |

Nenhum Plugin Oficial poderá ser considerado completo sem estes
componentes.

---

# Organização por Famílias

Cada fabricante possuirá um único Plugin Oficial.

Dentro do Plugin existirão implementações específicas para cada família
de consoles.

Exemplo:

```text
Soundcraft

Ui Series

Vi Series

Si Series
```

Cada família poderá compartilhar código através da pasta **common**.

---

# Organização por Modelos

Cada família conterá seus respectivos modelos.

Exemplo:

```text
Ui

Ui12

Ui16

Ui24

Ui24R
```

Os modelos deverão implementar apenas o comportamento específico de cada
console.

Toda infraestrutura comum deverá permanecer na camada compartilhada.

---

# Responsabilidades dos Diretórios

## common

Contém toda infraestrutura reutilizável entre famílias.

Não deverá conter lógica específica de modelos.

---

## discovery

Responsável pela descoberta de consoles.

Responsabilidades:

- localizar consoles
- identificar dispositivos
- validar respostas
- produzir informações de descoberta

Não deverá manter conexões permanentes.

---

## connection

Responsável pelo gerenciamento das conexões.

Responsabilidades:

- conectar
- desconectar
- reconectar
- manter sessão
- gerenciar estados

---

## transport

Responsável pelo transporte de dados.

Exemplos:

- TCP
- UDP
- OSC
- HTTP
- WebSocket

Não deverá conter regras de negócio.

---

## converters

Responsável pela tradução entre o modelo interno do Audio Copilot e o
protocolo do fabricante.

Inclui:

- parâmetros
- comandos
- valores
- enums
- mensagens

---

## capabilities

Responsável por descrever os recursos suportados pelo fabricante.

Exemplos:

- número de canais
- número de AUX
- efeitos
- DCAs
- Matrix
- Mute Groups

---

## registry

Responsável pelo registro do Plugin junto ao Console Driver Framework.

---

## synchronization

Responsável pela sincronização entre o estado da mesa e o estado interno
do Audio Copilot.

---

## health

Responsável pelo monitoramento da saúde da comunicação.

Exemplos:

- heartbeat
- latência
- perda de pacotes
- reconexões

---

## events

Responsável pela definição dos eventos emitidos pelo Plugin.

Exemplos:

- console encontrada
- console perdida
- conexão estabelecida
- desconexão
- alteração de parâmetros

---

## models

Contém exclusivamente modelos de dados.

Preferencialmente implementados através de dataclasses.

Não deverá conter regras de negócio.

---

# Regras Gerais

Os Plugins Oficiais deverão obedecer às seguintes regras.

- Não duplicar código entre famílias.
- Não duplicar código entre modelos.
- Toda comunicação deverá passar pela camada de transporte.
- Todo acesso ao equipamento deverá ocorrer através do Plugin.
- Nenhuma camada deverá conhecer detalhes internos de outra camada.
- Toda funcionalidade deverá ser testável de forma isolada.

---

# Testes Obrigatórios

Cada Plugin Oficial deverá possuir:

- Unit Tests
- Integration Tests
- Mock Console Tests
- Regression Tests
- Plugin Validation Tests

Todos os testes deverão ser automatizados.

---

# Certificação

Um Plugin Oficial somente poderá ser considerado concluído quando:

- toda a arquitetura estiver implementada;
- todos os testes passarem;
- o Plugin estiver registrado no Framework;
- todas as famílias previstas estiverem suportadas;
- todos os modelos previstos estiverem implementados;
- a documentação estiver atualizada.

---

# Evolução

Esta especificação deverá evoluir juntamente com o Console Driver
Framework.

Novas funcionalidades deverão ser incorporadas mantendo compatibilidade
com a arquitetura oficial sempre que possível.

Mudanças estruturais deverão ser documentadas antes da implementação.

---

# Próximas Etapas

Após a aprovação desta especificação serão executadas as seguintes fases:

1. Comparação entre todos os Plugins existentes.
2. Identificação das divergências arquiteturais.
3. Definição da arquitetura-alvo.
4. Refatoração dos Plugins Oficiais.
5. Geração da baseline arquitetural.
6. Continuação da implementação das próximas fases do Audio Copilot IPP.