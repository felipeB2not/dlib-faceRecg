# gen_requirements.py
from __future__ import annotations
import sys
import importlib
from importlib.metadata import version, PackageNotFoundError

# 1) Imports que você usa no código
USED_IMPORTS = ["cv2", "numpy", "face_recognition"]

# 2) Mapeamento import -> possíveis pacotes (em ordem de preferência)
CANDIDATES = {
    "cv2": [
        "opencv-python",
        "opencv-contrib-python",
        "opencv-python-headless",
        "opencv-contrib-python-headless",
    ],
    "numpy": ["numpy"],
    "face_recognition": ["face-recognition"],
    # Dependências comuns (opcional, só serão pinadas se instaladas)
    "_optional": ["dlib", "face-recognition-models"],
}

def first_installed(pkgs: list[str]) -> tuple[str, str] | None:
    """Retorna (name, version) do primeiro pacote instalado da lista."""
    for name in pkgs:
        try:
            v = version(name)
            return name, v
        except PackageNotFoundError:
            continue
    return None

def ensure_importable(mod: str) -> bool:
    try:
        importlib.import_module(mod)
        return True
    except Exception:
        return False

def main() -> int:
    lines: list[str] = []

    # Garante que os imports principais existem (para evitar pacotes errados)
    available_imports = [m for m in USED_IMPORTS if ensure_importable(m)]
    if not available_imports:
        print("Nenhum dos módulos foi importado com sucesso. "
              "Ative seu ambiente virtual e instale/valide os pacotes.", file=sys.stderr)
        return 1

    # Resolve pacote -> versão para cada import usado
    for mod in USED_IMPORTS:
        pkgs = CANDIDATES.get(mod, [])
        if not pkgs:
            continue

        found = first_installed(pkgs)
        if found:
            name, v = found
            lines.append(f"{name}=={v}")
        else:
            # Se não localizar, ainda assim registra o nome “principal”
            # (útil para guiar a instalação futura)
            lines.append(pkgs[0])

    # Tenta incluir dependências comuns se presentes
    for opt in CANDIDATES.get("_optional", []):
        try:
            v = version(opt)
            lines.append(f"{opt}=={v}")
        except PackageNotFoundError:
            pass

    # Remove duplicatas preservando a ordem
    seen = set()
    uniq = []
    for l in lines:
        if l.lower() not in seen:
            seen.add(l.lower())
            uniq.append(l)

    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(uniq) + "\n")

    print("requirements.txt gerado com sucesso:")
    for l in uniq:
        print("  -", l)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())