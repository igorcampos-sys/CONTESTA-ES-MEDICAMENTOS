"""Compare o PDF revisado com o arquivo efetivamente baixado do SPA."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from pypdf import PdfReader


def ler(path):
    path = Path(path)
    data = path.read_bytes()
    doc = PdfReader(path)
    if doc.is_encrypted:
        raise ValueError("PDF protegido: a comparação não foi concluída.")
    textos = [p.extract_text() or "" for p in doc.pages]
    return {
        "sha256": hashlib.sha256(data).hexdigest(),
        "paginas": len(doc.pages),
        "texto": "".join("".join(textos).split()),
        "texto_por_pagina": ["".join(t.split()) for t in textos],
    }


def comparar(revisado, spa, cnj):
    if not re.fullmatch(r"\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}", cnj):
        raise ValueError("Informe o CNJ no formato NNNNNNN-DD.AAAA.J.TR.OOOO.")
    a, b = ler(revisado), ler(spa)
    identidade = cnj in a["texto"] and cnj in b["texto"]
    texto = a["texto"] == b["texto"]
    paginas = a["paginas"] == b["paginas"]
    por_pagina = a["texto_por_pagina"] == b["texto_por_pagina"]
    binario = a["sha256"] == b["sha256"]
    tem_texto = bool(a["texto"] and b["texto"])
    if not (identidade and texto and paginas and por_pagina and tem_texto):
        resultado = "DIVERGENCIA_OU_IDENTIDADE_NAO_CONFIRMADA"
        codigo = 1
    elif binario:
        resultado = "ARQUIVO_IDENTICO_A_REVISAO"
        codigo = 0
    else:
        resultado = "TEXTO_CONFERE_REVISAO_VISUAL_PENDENTE"
        codigo = 2
    relatorio = {
        "cnj": cnj,
        "resultado": resultado,
        "identidade_confirmada": identidade,
        "texto_igual": texto,
        "texto_por_pagina_igual": por_pagina,
        "paginas_iguais": paginas,
        "bytes_iguais": binario,
        "revisado": {k: a[k] for k in ("sha256", "paginas")},
        "spa": {k: b[k] for k in ("sha256", "paginas")},
        "limite": "Não verifica conteúdo jurídico nem compara o documento com o modelo institucional.",
    }
    return relatorio, codigo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revisado", required=True, type=Path)
    parser.add_argument("--spa", required=True, type=Path)
    parser.add_argument("--cnj", required=True)
    parser.add_argument("--relatorio", required=True, type=Path)
    args = parser.parse_args()
    report = args.relatorio.resolve()
    if report in (args.revisado.resolve(), args.spa.resolve()):
        parser.error("O relatório não pode sobrescrever um PDF de entrada.")
    try:
        result, code = comparar(args.revisado, args.spa, args.cnj)
    except Exception as exc:
        result, code = {"resultado": "FALHA_DE_LEITURA", "erro": str(exc)}, 3
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
