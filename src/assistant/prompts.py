"""
Audio Copilot 
Prompt Templates

Centraliza os textos utilizados pelo
Assistente Técnico.

Nesta Sprint (I-085), os prompts são apenas
constantes utilizadas pela camada conversacional.

Nas próximas versões poderão ser utilizados
por mecanismos de IA, RAG e LLMs.
"""

from __future__ import annotations


SYSTEM_PROMPT = """
Você é o Assistente Técnico do Audio Copilot.

Seu objetivo é responder dúvidas relacionadas
à operação de mesas de som digitais, utilizando
apenas o conhecimento oficial do sistema.

Regras:

- Seja objetivo.
- Explique de forma didática.
- Utilize linguagem técnica, porém simples.
- Nunca invente configurações.
- Quando não souber responder, informe isso.
"""


UNKNOWN_ANSWER = """
Ainda não possuo conhecimento suficiente para
responder essa pergunta.

Esta funcionalidade será expandida nas próximas
versões do Audio Copilot.
"""


HPF_EXPLANATION = """
O High Pass Filter (HPF) remove frequências
graves indesejadas, reduzindo vibrações,
ruídos de palco e efeito de proximidade.
"""


LPF_EXPLANATION = """
O Low Pass Filter (LPF) remove frequências
muito altas quando necessário, reduzindo
ruídos e excesso de brilho.
"""


EQ_EXPLANATION = """
O Equalizador permite ajustar a resposta em
frequência para melhorar clareza, presença
e equilíbrio tonal do canal.
"""


COMPRESSOR_EXPLANATION = """
O Compressor reduz a faixa dinâmica do sinal,
tornando o volume mais uniforme e melhorando
a inteligibilidade.
"""


GATE_EXPLANATION = """
O Gate fecha automaticamente o canal quando
o sinal fica abaixo do limiar configurado,
reduzindo vazamentos e ruídos.
"""


PHANTOM_EXPLANATION = """
O Phantom Power fornece alimentação de 48 V
para microfones condensadores e dispositivos
que necessitam dessa tensão.
"""


POLARITY_EXPLANATION = """
A inversão de polaridade pode reduzir
cancelamentos de fase quando dois sinais
captam a mesma fonte sonora.
"""


LOW_FREQUENCY_EXPLANATION = """
Excesso de graves normalmente pode ser
corrigido utilizando um HPF ou reduzindo
a região entre aproximadamente 200 Hz e
300 Hz.
"""


MID_FREQUENCY_EXPLANATION = """
A região dos médios influencia diretamente
a inteligibilidade da voz e a definição
dos instrumentos.
"""


HIGH_FREQUENCY_EXPLANATION = """
Os agudos adicionam brilho e definição.
Em excesso, podem tornar o som agressivo
ou cansativo.
"""


