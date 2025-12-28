import subprocess
import shutil
import uuid
from pathlib import Path
import random
import string

# Pasta pai REAL do script
BASE_DIR = Path(__file__).resolve().parent
LATEX_ROOT = BASE_DIR / "latex_build"
PDF_DIR = LATEX_ROOT / "pdfs"

def palavra():
    return ''.join(random.choices(string.ascii_lowercase, k=random.randint(3, 9)))

def gerar_tex(nome):
    texto = "\n\n".join(
        " ".join(palavra() for _ in range(50))
        for _ in range(22)
    )

    return rf"""
\documentclass[12pt,a4paper]{{article}}
\usepackage[margin=2.5cm]{{geometry}}
\setlength{{\parskip}}{{1em}}
\begin{{document}}
{texto}
\end{{document}}
"""

def garantir_pastas():
    LATEX_ROOT.mkdir(exist_ok=True)
    PDF_DIR.mkdir(exist_ok=True)

def criar_e_compilar_documento():
    nome = f"doc_{uuid.uuid4().hex[:6]}"
    pasta_doc = LATEX_ROOT / nome
    pasta_doc.mkdir()

    tex_path = pasta_doc / f"{nome}.tex"
    tex_path.write_text(gerar_tex(nome), encoding="utf-8")

    # latexmk = backend padrão do TeX Workshop
    subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", tex_path.name],
        cwd=pasta_doc,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True
    )

    pdf_gerado = pasta_doc / f"{nome}.pdf"
    shutil.copy(pdf_gerado, PDF_DIR / pdf_gerado.name)

def main(qtd=3):
    garantir_pastas()
    for _ in range(qtd):
        criar_e_compilar_documento()

if __name__ == "__main__":
    main()
