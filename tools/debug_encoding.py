from pathlib import Path

t = Path(
    "src/knowledge_engine/validators/consistency_validator.py"
).read_text(encoding="utf-8-sig")

for i, c in enumerate(t):
    try:
        c.encode("latin1")
    except UnicodeEncodeError:
        print("Posição :", i)
        print("Código  :", hex(ord(c)))
        print("Caractere:", repr(c))
        print()
        print(repr(t[max(0, i-50):i+50]))
        break
else:
    print("Todos os caracteres podem ser codificados em latin1.")