#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Audio Copilot - Encoding Repair Tool

Corrige arquivos com mojibake (UTF-8 interpretado como Latin-1/CP1252).

Uso:
    python tools/encoding_repair.py
    python tools/encoding_repair.py --apply
    python tools/encoding_repair.py --apply --backup
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

TEXT_EXTENSIONS={".py",".md",".txt",".json",".yml",".yaml"}
IGNORE_DIRS={".git",".venv","__pycache__", ".pytest_cache",".mypy_cache",".idea",".vscode","build","dist"}
BAD=("Ã","Â","â€","â€™","â€œ","ï»¿","�")

def repair_once(text: str) -> str:
    """
    Corrige uma camada de mojibake.

    Remove o BOM UTF-8 (U+FEFF) antes da conversão.
    Tenta primeiro CP1252 (caso mais comum) e,
    se necessário, Latin-1.
    """

    text = text.lstrip("\ufeff")

    for codec in ("cp1252", "latin1"):
        try:
            return text.encode(codec).decode("utf-8")
        except UnicodeError:
            pass

    return text

def repair_best(t:str)->str:
    best=t
    for _ in range(2):
        try:
            c=repair_once(best)
            if sum(c.count(x) for x in BAD) < sum(best.count(x) for x in BAD):
                best=c
            else:
                break
        except Exception:
            break
    return best

def iter_files(root:Path):
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in IGNORE_DIRS for part in p.parts):
            continue
        if p.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        yield p

def newline_of(text:str)->str:
    if "\r\n" in text:
        return "\r\n"
    return "\n"

def process(path: Path, apply: bool, backup: bool):

    try:
        raw = path.read_bytes()
        has_bom = raw.startswith(b"\xef\xbb\xbf")
        original = raw.decode("utf-8-sig")
    except Exception as e:
        return "fail", str(e)

    if not any(x in original for x in BAD):
        return "skip",""

    try:
        fixed=repair_best(original)
    except Exception as e:
        return "fail",str(e)

    before=sum(original.count(x) for x in BAD)
    after=sum(fixed.count(x) for x in BAD)

    if after>=before or fixed==original:
        return "skip",""

    if apply:
        if backup:
            b=path.with_suffix(path.suffix+".bak")
            shutil.copy2(path,b)
        encoding = "utf-8-sig" if has_bom else "utf-8"

        path.write_text(
            fixed,
            encoding=encoding,
            newline=newline_of(original),
        )
    return "fixed",""

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--apply",action="store_true",help="Grava as alterações.")
    ap.add_argument("--backup",action="store_true",help="Cria .bak antes de alterar.")
    args=ap.parse_args()

    total=fixed=skipped=failed=0
    for f in iter_files(Path.cwd()):
        total+=1
        st,msg=process(f,args.apply,args.backup)
        if st=="fixed":
            fixed+=1
            print(f"[FIX] {f}")
        elif st=="skip":
            skipped+=1
        else:
            failed+=1
            print(f"[FAIL] {f}")
            if msg:
                print(f"       {msg}")

    print("\nResumo")
    print("-"*40)
    print(f"Arquivos analisados : {total}")
    print(f"Corrigíveis         : {fixed}")
    print(f"Ignorados           : {skipped}")
    print(f"Falhas              : {failed}")
    if not args.apply:
        print("\nModo análise. Nenhum arquivo foi alterado.")
        print("Execute:")
        print("    python tools/encoding_repair.py --apply")
        print("ou")
        print("    python tools/encoding_repair.py --apply --backup")

if __name__=="__main__":
    main()
