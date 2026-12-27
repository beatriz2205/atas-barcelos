"""Gera a Figura 1 (arquitetura do pipeline) em SVG/HTML e exporta-a para PDF.

Uso:  python report/figuras/gerar_pipeline.py
Precisa do Google Chrome (ou Chromium) para exportar o PDF.
"""
import shutil
import subprocess
from pathlib import Path

AQUI = Path(__file__).resolve().parent
W, H = 1374, 622

SANS = "Liberation Sans, Arial, Helvetica, sans-serif"
MONO = "Liberation Mono, DejaVu Sans Mono, monospace"

COR = {
    "passo": ("#2563eb", "#eff6ff"),     # etapas do pipeline
    "analise": ("#0d9488", "#f0fdfa"),   # análise
    "entrada": ("#475569", "#f1f5f9"),   # entradas preparadas por nós
    "externo": ("#16a34a", "#f0fdf4"),   # servidor (tracejado)
    "dados": ("#ea580c", "#fff7ed"),     # dados guardados em disco
    "grupo": ("#94a3b8", "#f8fafc"),
}
SETA = "#334155"
TEXTO = "#0f172a"
CINZA = "#334155"

el = []


def texto(x, y, s, tam=14, peso="normal", fonte=SANS, cor=CINZA, ancora="middle"):
    el.append(f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" '
              f'font-weight="{peso}" fill="{cor}" text-anchor="{ancora}">{s}</text>')


def caixa(x, y, w, h, tipo, titulo, linhas=(), mono=None, tracejado=False):
    borda, fundo = COR[tipo]
    dash = ' stroke-dasharray="7 5"' if tracejado else ""
    el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fundo}" '
              f'stroke="{borda}" stroke-width="1.6"{dash}/>')
    n = 1 + (mono is not None) + len(linhas)
    cy = y + h / 2 - (n - 1) * 12 + 7
    texto(x + w / 2, cy, titulo, 21, "bold", cor=TEXTO)
    cy += 26
    if mono:
        texto(x + w / 2, cy, mono, 15.5, fonte=MONO)
        cy += 23
    for l in linhas:
        texto(x + w / 2, cy, l, 16.5)
        cy += 22


def grupo(x, y, w, h, titulo, sub=""):
    borda, fundo = COR["grupo"]
    el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fundo}" '
              f'stroke="{borda}" stroke-width="1.6"/>')
    el.append(f'<text x="{x + 18}" y="{y + 29}" font-family="{SANS}" font-size="17" fill="#475569">'
              f'<tspan font-weight="bold">{titulo}</tspan>'
              + (f'<tspan> · {sub}</tspan>' if sub else "") + '</text>')


def cilindro(cx, y, w, h, titulo, linha):
    borda, fundo = COR["dados"]
    rx, ry = w / 2, 12
    x0, x1 = cx - rx, cx + rx
    el.append(f'<path d="M{x0},{y + ry} L{x0},{y + h - ry} A{rx},{ry} 0 0 0 {x1},{y + h - ry} '
              f'L{x1},{y + ry}" fill="{fundo}" stroke="{borda}" stroke-width="1.6"/>')
    el.append(f'<ellipse cx="{cx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="{fundo}" '
              f'stroke="{borda}" stroke-width="1.6"/>')
    texto(cx, y + h / 2 + 8, titulo, 15.5, fonte=MONO)
    texto(cx, y + h / 2 + 31, linha, 16.5)


def seta(pontos, rotulo=None, pos=None, tracejada=False, ancora="middle"):
    d = "M" + " L".join(f"{x},{y}" for x, y in pontos)
    dash = ' stroke-dasharray="6 5"' if tracejada else ""
    cor = "#64748b" if tracejada else SETA
    marca = "pontaT" if tracejada else "ponta"
    el.append(f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="1.8"{dash} '
              f'marker-end="url(#{marca})"/>')
    if rotulo:
        texto(pos[0], pos[1], rotulo, 15.5, ancora=ancora)


# --- geometria (duas linhas) ----------------------------------------------
BW, BH = 204, 108        # caixa de etapa
G = 74                   # espaço entre caixas (para a legenda da seta)
P = 22                   # margem interior dos grupos


def linha_media(y):
    return y + BH / 2


# Linha 1: preparação do corpus
Y1 = 84
X1 = {"ing": 262, "idx": 262 + BW + G}
grupo(X1["ing"] - P, Y1 - 46, 2 * BW + G + 2 * P, BH + 46 + P, "Preparação do corpus")
cilindro(100, Y1 - 6, 160, 120, "data/atas/", "23 atas em PDF")
caixa(X1["ing"], Y1, BW, BH, "passo", "Ingestão", ["OCR, limpeza, excertos"], "ingest.py")
caixa(X1["idx"], Y1, BW, BH, "passo", "Indexação", ["EmbeddingGemma"], "index.py")
ym1 = linha_media(Y1)
seta([(180, ym1), (X1["ing"], ym1)], "PDF", (208, ym1 - 10))
seta([(X1["ing"] + BW, ym1), (X1["idx"], ym1)],
     "excertos", (X1["ing"] + BW + G / 2, ym1 - 10))
xdb = X1["idx"] + BW + P + 150
cilindro(xdb, Y1 - 6, 190, 120, "ChromaDB", "base de dados vetorial")
seta([(X1["idx"] + BW, ym1), (xdb - 95, ym1)], "vetores", (X1["idx"] + BW + (xdb - 95 - X1["idx"] - BW) / 2, ym1 - 10))

# Linha 2: experiência e análise
Y2 = 352
X2 = {"rec": 262, "ger": 262 + BW + G, "ava": 262 + 2 * (BW + G)}
grupo(X2["rec"] - P, Y2 - 46, 3 * BW + 2 * G + 2 * P, BH + 46 + P, "Experiência")
xa = X2["ava"] + BW + P + 60 + P
grupo(xa - P, Y2 - 46, BW + 2 * P, BH + 46 + P, "Análise")
caixa(X2["rec"], Y2, BW, BH, "passo", "Recuperação", ["5 excertos por pergunta"], "rag.py")
caixa(X2["ger"], Y2, BW, BH, "passo", "Geração", ["6 modelos · 9 variantes"], "run.py")
caixa(X2["ava"], Y2, BW, BH, "passo", "Avaliação", ["RAGAS · métricas próprias"], "evaluate.py")
caixa(xa, Y2, BW, BH, "analise", "Análise", ["inferência · erros", "validação do juiz"])
ym2 = linha_media(Y2)
caixa(20, Y2 + 10, 160, BH - 20, "entrada", "Perguntas", ["28, com referência"])
seta([(180, ym2), (X2["rec"], ym2)])
seta([(X2["rec"] + BW, ym2), (X2["ger"], ym2)], "excertos", (X2["rec"] + BW + G / 2, ym2 - 10))
seta([(X2["ger"] + BW, ym2), (X2["ava"], ym2)], "respostas", (X2["ger"] + BW + G / 2, ym2 - 10))
seta([(X2["ava"] + BW, ym2), (xa, ym2)], "métricas", ((X2["ava"] + BW + xa) / 2, ym2 - 10))

# ChromaDB -> Recuperação (cotovelo entre as duas linhas)
yc = Y1 + 114 + 50
crec = X2["rec"] + BW / 2
seta([(xdb, Y1 + 114), (xdb, yc), (crec, yc), (crec, Y2)], "pesquisa por semelhança", ((xdb + crec) / 2 + 40, yc - 10))

# em baixo: servidor e anotação
YB, HB = Y2 + BH + 64, 78
cr, cg, cv = X2["rec"] + BW / 2, X2["ger"] + BW / 2, X2["ava"] + BW / 2
caixa(X2["rec"], YB, X2["ava"] + BW - X2["rec"], HB, "externo", "Servidor Ollama (UMinho)",
      ["embeddings · modelos avaliados · juiz gemma4:26b"], tracejado=True)
seta([(cr, YB), (cr, Y2 + BH)], tracejada=True)
seta([(cg, YB), (cg, Y2 + BH)], tracejada=True)
seta([(cv, YB), (cv, Y2 + BH)], tracejada=True)
caixa(xa, YB, BW, HB, "entrada", "Anotação", ["2 avaliadores"])
seta([(xa + BW / 2, YB), (xa + BW / 2, Y2 + BH)])

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <marker id="ponta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="{SETA}"/></marker>
  <marker id="pontaT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker>
</defs>
<rect width="{W}" height="{H}" fill="#ffffff"/>
{chr(10).join(el)}
</svg>'''

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<style>@page {{ size: {W}px {H}px; margin: 0; }} html, body {{ margin: 0; padding: 0; }}
svg {{ display: block; }}</style></head><body>{svg}</body></html>'''

(AQUI / "pipeline.svg").write_text(svg, encoding="utf-8")
(AQUI / "pipeline.html").write_text(html, encoding="utf-8")

chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
if chrome:
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                    f"--print-to-pdf={AQUI / 'pipeline.pdf'}", str(AQUI / "pipeline.html")],
                   check=True, stderr=subprocess.DEVNULL, timeout=60)
    print("pipeline.pdf gerado")
else:
    print("Chrome não encontrado: só foram gerados o SVG e o HTML")
