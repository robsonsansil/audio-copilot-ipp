# Official Driver Inventory

**Projeto:** Audio Copilot IPP  
**Módulo:** Official Drivers  
**Versão:** 1.0 (Refatoração 1)  
**Status:** Em elaboração

---

# Objetivo

Este documento define a arquitetura oficial dos **Official Driver Plugins**
do Audio Copilot IPP.

Seu propósito é estabelecer uma estrutura única para todos os fabricantes,
servindo como referência durante toda a Refatoração 1.

Ao final da refatoração, todos os Plugins Oficiais deverão seguir esta
especificação, respeitando as particularidades de cada fabricante.

---

# Objetivos da padronização

A padronização dos Plugins Oficiais possui os seguintes objetivos:

- reduzir duplicação de código;
- facilitar manutenção;
- facilitar evolução do projeto;
- simplificar testes;
- padronizar nomenclaturas;
- permitir reutilização de componentes;
- facilitar a adição de novos fabricantes;
- reduzir inconsistências arquiteturais.

---

# Estrutura Oficial

Cada fabricante deverá possuir um diretório próprio em:

```text
src/official_drivers/<fabricante>/
```

A estrutura recomendada será composta pelos seguintes componentes.

---

# Arquivos principais

| Componente | Obrigatório | Observações |
|------------|-------------|-------------|
| metadata.py | ✔ | Metadados do Plugin |
| plugin.py | ✔ | Classe principal do Plugin |
| __init__.py | ✔ | Inicialização do pacote |
| constants.py | Opcional | Constantes específicas |
| state_synchronization.py | Opcional | Sincronização de estado |

---

# Diretórios principais

## common/

**Obrigatório**

Contém classes base reutilizadas pelas famílias do fabricante.

Exemplos:

- ui_base.py
- x32_base.py
- tf_base.py
- venue_base.py

---

## models/

**Obrigatório**

Modelos de dados utilizados pelo Plugin.

Exemplos:

- console_info.py
- connection_info.py
- discovery_info.py
- capability_info.py
- firmware_info.py
- transport_info.py

---

## registry/

**Recomendado**

Gerenciamento interno do Plugin.

Pode conter:

- plugin_registry.py
- plugin_loader.py
- plugin_validator.py

---

## discovery/

**Opcional**

Implementação da descoberta automática de consoles.

Pode conter:

- scanner.py
- discovery_service.py
- discovery_protocol.py
- broadcast.py
- device_filter.py

---

## connection/

**Opcional**

Gerenciamento das conexões.

Pode conter:

- connection_manager.py
- connection_state.py
- reconnect_policy.py
- session_manager.py

---

## transport/

**Opcional**

Camada responsável pelo transporte dos dados.

Pode conter:

- tcp_transport.py
- udp_transport.py
- websocket_transport.py
- session.py
- client.py

---

## protocol/

**Opcional**

Implementação de protocolos específicos do fabricante.

Exemplos:

- osc_protocol.py
- packet_builder.py
- packet_parser.py

---

## converters/

**Opcional**

Conversão entre parâmetros internos do Audio Copilot e comandos da mesa.

Exemplos:

- gain_converter.py
- eq_converter.py
- mute_converter.py
- pan_converter.py
- aux_converter.py
- parameter_mapper.py
- command_translation.py

---

## capabilities/

**Opcional**

Sistema de capacidades do equipamento.

Exemplos:

- capability.py
- capability_detector.py
- capability_registry.py

---

## health/

**Opcional**

Monitoramento contínuo da saúde da conexão.

Pode conter:

- heartbeat_monitor.py
- latency_monitor.py
- reconnect_monitor.py
- packet_loss_monitor.py
- connection_health.py

---

## events/

**Opcional**

Eventos produzidos pelo Plugin.

Exemplos:

- console_found_event.py
- console_lost_event.py
- parameter_changed_event.py
- reconnect_event.py
- heartbeat_timeout_event.py
- connection_event.py

---

# Famílias de Consoles

Cada fabricante deverá organizar seus modelos por famílias.

Exemplo:

```text
soundcraft/

├── ui/
├── vi/
└── si/
```

Outro exemplo:

```text
yamaha/

├── dm/
├── tf/
├── ql/
├── cl/
└── rivage/
```

Cada família deverá conter:

- implementação da família;
- implementação dos modelos;
- arquivo `__init__.py`.

---

# Classes Base

Sempre que possível, uma família deverá possuir uma classe base.

Exemplo:

```text
common/

ui_base.py
tf_base.py
x32_base.py
venue_base.py
```

As implementações dos modelos deverão herdar dessas classes base,
evitando duplicação de código.

---

# Nomenclatura

Todos os Plugins deverão seguir o mesmo padrão de nomenclatura.

Arquivos:

- snake_case

Classes:

- PascalCase

Pacotes:

- snake_case

Modelos:

- nome do equipamento em snake_case

Exemplos:

```text
ui24r.py
tf_rack.py
series_iii.py
x32_compact.py
```

---

# Estrutura mínima recomendada

Todo Plugin Oficial deverá conter, preferencialmente:

```text
metadata.py
plugin.py
__init__.py

common/
models/
```

Esses componentes formam a base mínima de qualquer Plugin Oficial.

---

# Estrutura completa recomendada

Quando aplicável, um Plugin Oficial poderá possuir:

```text
metadata.py
plugin.py
constants.py
state_synchronization.py

common/
models/
registry/
discovery/
connection/
transport/
protocol/
converters/
capabilities/
health/
events/
```

Nem todos os fabricantes necessitam de todos os módulos.

A existência de um diretório dependerá das características do equipamento
e da arquitetura adotada pelo fabricante.

---

# Critérios de padronização

Durante a Refatoração 1 serão observados os seguintes critérios:

- nomenclatura consistente;
- organização uniforme;
- reutilização máxima de código;
- remoção de duplicações;
- separação clara de responsabilidades;
- simplificação estrutural;
- facilidade de manutenção;
- facilidade de testes.

---

# Critérios para inclusão de novos fabricantes

Todo novo fabricante deverá:

- seguir esta arquitetura;
- reutilizar a infraestrutura existente sempre que possível;
- implementar apenas componentes realmente necessários;
- respeitar os contratos definidos pelo Console Driver Framework.

---

# Resultado esperado

Ao término da Refatoração 1:

- todos os Plugins Oficiais possuirão uma arquitetura consistente;
- diferenças entre fabricantes existirão apenas quando justificadas;
- componentes comuns estarão padronizados;
- a manutenção será significativamente simplificada;
- a arquitetura servirá como base estável para as próximas fases do
  Audio Copilot IPP.

---

# Próxima etapa

Após a aprovação deste inventário será elaborado o documento de
comparação entre fabricantes, identificando:

- componentes presentes;
- componentes ausentes;
- divergências estruturais;
- oportunidades de padronização.

Esse levantamento servirá como base para a execução da Refatoração 1.