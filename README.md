# Avaliação de LLMs com RAG sobre as atas da Câmara Municipal de Barcelos

Compara seis LLMs abertos (8–14B) a responder a perguntas sobre as 23 atas de 2025 da
Câmara Municipal de Barcelos, com um *pipeline* RAG comum. A avaliação junta o RAGAS
(juiz `gemma4:26b`) e métricas determinísticas próprias, e a análise usa inferência
emparelhada por pergunta, análise de erros e validação do juiz com dois avaliadores
humanos. O relatório está em [report/report.tex](report/report.tex).

- **RQ1**: com o *pipeline* fixo, que diferenças há entre os modelos?
- **RQ2**: com o modelo fixo, que efeito tem cada decisão do *pipeline* (OCR, *chunking*,
  recuperação, *prompt*)? Os seis modelos correm nos nove *pipelines* (54 configurações),
  sobre 28 perguntas (20 com resposta e 8 sem resposta).

```
PDFs ─► OCRmyPDF ─► ingest.py ─► chunks ─► index.py ─► ChromaDB (embeddinggemma)
                                                          │ top-k
questions.jsonl ─────────────────────────► run.py ◄───────┘
                                              ▼
              outputs/<modelo>/<pipeline>/answers.jsonl ─► evaluate.py ─► avaliacao.csv
                                              │
        inferencia.py · analise_erros.py · validar_juiz.py ─► outputs/inferencia/*.csv
```

## Estrutura

| Pasta / ficheiro | Conteúdo |
|---|---|
| `config.yaml` | Modelos, juiz, servidor e definição dos nove *pipelines* |
| `data/atas/` | PDFs das atas |
| `data/questions.jsonl` | As 28 perguntas, com referência, valores esperados e ata de origem |
| `data/pipelines/<pipeline>/` | PDFs após OCR, *chunks* e índice de cada *pipeline* (gerados, fora do Git) |
| `data/anotacao/` | Validação do juiz: casos, folhas dos dois avaliadores e chave |
| `src/experiencia/` | A experiência: ingestão, indexação, geração das respostas e avaliação |
| `src/analise/` | As análises do relatório: inferência, análise de erros e validação do juiz |
| `src/utils/` | Verificações do servidor e da recuperação |
| `src/common.py` | Configuração, leitura de JSONL e cliente do servidor, partilhados por todos |
| `tests/` | Testes das métricas determinísticas e da extração de datas e metadados |
| `outputs/<modelo>/<pipeline>/` | `answers.jsonl`, `avaliacao.csv`, `meta.json` (parâmetros, data e *commit*) |
| `outputs/*.csv` | Agregados das 54 configurações |
| `outputs/inferencia/` | Inferência, análise de erros e validação do juiz |
| `report/` | Relatório em LaTeX |

| Script | O que faz | Precisa do servidor? |
|---|---|---|
| `src/experiencia/ingest.py` | OCR, limpeza, metadados e *chunking* por "PROPOSTA N.º X" | Não |
| `src/experiencia/index.py` | Embeddings e índice ChromaDB | Sim |
| `src/utils/check_retrieval.py` | *hit@k* da recuperação, sem chamar os geradores | Sim (embeddings) |
| `src/experiencia/run.py` | Gera as respostas (recuperação partilhada por todos os modelos) | Sim |
| `src/experiencia/evaluate.py` | Métricas próprias e RAGAS por execução; agrega os CSV globais | Só com RAGAS |
| `src/analise/inferencia.py` | RQ1, RQ2 (testes globais e por par), ruído entre execuções e decomposição da variância | Não |
| `src/analise/analise_erros.py` | Desfecho de cada resposta e origem das falhas | Não |
| `src/analise/validar_juiz.py` | Amostra para anotação humana e concordância com o juiz | Não |
| `src/reproduzir_analise.sh` | Corre todos os passos de análise acima, por ordem | Não |
| `src/executa_tudo.sh` | Gera e avalia todas as configurações (a experiência completa) | Sim |
| `src/utils/check_ollama.py` | Confirma a chave e o acesso ao servidor | Sim |

## Instalação

```bash
conda create -n atas python=3.11 && conda activate atas
pip install -r requirements.txt
# OCR: sudo apt install tesseract-ocr tesseract-ocr-por ghostscript
cp .env.example .env   # definir OLLAMA_TOKEN (a chave pessoal; o .env não vai para o Git)
```

O RAGAS está fixado na versão 0.2.15 e o LangChain na 0.3.x: o RAGAS 0.2.15 não funciona
com o LangChain 1.x.

## Reproduzir as análises do relatório (sem servidor)

As respostas e as notas do juiz estão guardadas em `outputs/`, por isso todas as tabelas
de análise se refazem sem chamar nenhum modelo:

```bash
bash src/reproduzir_analise.sh
python -m unittest discover -s tests
```

| Tabela do relatório | Ficheiro | Script |
|---|---|---|
| Resultados de cada modelo nos nove *pipelines* | `outputs/resumo_por_modelo.csv` | `evaluate.py --so-agregar` |
| `tab:ruido` Variabilidade entre execuções | `inferencia/ruido_ocr_deskew*.csv`, `respostas_iguais_ocr_deskew.csv` | `inferencia.py` |
| `tab:validacao` Validação do juiz | `inferencia/validacao_juiz.csv` | `validar_juiz.py analisar` |
| `tab:medias-modelo` Média de cada modelo | `outputs/resumo_por_modelo.csv` | `evaluate.py --so-agregar` |
| `tab:global` Teste global (modelo e pipeline) | `inferencia/teste_global.csv` | `inferencia.py` |
| `tab:rq1` Diferenças entre modelos | `inferencia/comparacao_modelos.csv` | `inferencia.py` |
| `tab:efeitos` Efeito de cada variante | `inferencia/efeitos_pipeline.csv` (ganhos e perdas: `erros_casos.csv`) | `inferencia.py`, `analise_erros.py` |
| `tab:origem` Origem das falhas | `inferencia/erros_origem_por_modelo.csv`, `erros_origem_por_pipeline.csv` | `analise_erros.py` |
| `tab:perfis` Taxas de erro condicionais | `inferencia/erros_desfecho_por_modelo.csv` | `analise_erros.py` |
| `tab:variancia` Decomposição da variância | `inferencia/variancia.csv` | `inferencia.py` |

Os ficheiros `*_sem_truncadas.csv` repetem a inferência sem as respostas vazias ou
truncadas (análise de sensibilidade).

## Correr a experiência (com servidor)

O cliente usa o servidor Ollama autenticado `afonsinho.di.uminho.pt:4590`; a chave é lida
de `OLLAMA_TOKEN` (ou do `.env`). Para um *pipeline*:

```bash
python src/utils/check_ollama.py
python src/experiencia/ingest.py --pipeline baseline
python src/experiencia/index.py --pipeline baseline
python src/experiencia/run.py --pipeline baseline --limit 3      # teste rápido
python src/experiencia/run.py --pipeline baseline                # todos os modelos
python src/experiencia/evaluate.py --pipelines baseline          # métricas próprias + RAGAS (lento)
python src/experiencia/evaluate.py --sem-ragas                   # só métricas próprias, mantém o RAGAS já calculado
```

Para tudo, `bash src/executa_tudo.sh`. Cada pasta de execução guarda em `meta.json` os
parâmetros efetivos, a data e o *commit*, para se saber exatamente o que foi corrido.

### Pipelines

O `baseline` usa OCR com `--skip-text` e rotação (só as páginas sem texto passam por OCR), *chunks*
de 1500 caracteres com sobreposição de 200, divididos por proposta, top-5 por embeddings
e o *prompt* com citação das fontes. Cada variante muda uma só decisão:

| Pipeline | Muda |
|---|---|
| `ocr_deskew` | OCR com correção de inclinação (num corpus digital, repete o contexto do `baseline`; serve de medida do ruído) |
| `chunks_2500` | *Chunks* de 2500 caracteres (sobreposição de 300) |
| `top_k_10` | 10 excertos em vez de 5 |
| `hybrid_baseline` | Pesquisa híbrida BM25 + embeddings (RRF) |
| `hybrid_weighted` | Pesquisa híbrida com soma ponderada dos scores (0,7 semântica, 0,3 BM25) |
| `rerank` | Reordenação dos 20 primeiros excertos por um *cross-encoder* multilingue |
| `filtro_data` | Quando a pergunta indica a data de uma reunião, pesquisa só nessa ata |
| `prompt_sem_fontes` | *Prompt* sem a obrigação de citar a fonte |
| `baseline_replica` | Igual ao `baseline`; preparado para medir o ruído, ainda por correr |

## Perguntas e métricas

Cada pergunta tem `tipo`, `pergunta`, `resposta_referencia`, `valores_esperados` (números e
nomes que a resposta tem de conter) e `ata_fonte` (data AAAA-MM-DD, porque os números das
atas se repetem entre mandatos). Os tipos cobrem extração factual, votações, valores,
entidades, raciocínio temporal, várias atas, síntese, perguntas sem resposta e testes de
robustez (premissa falsa, contradição temporal, instruções e informação injetadas).

| Métrica | Origem | Mede |
|---|---|---|
| `faithfulness` | RAGAS | A resposta é suportada pelos excertos? |
| `answer_relevancy` | RAGAS | A resposta responde à pergunta? |
| `factual_correctness` | RAGAS | Afirmações da resposta face à referência (F1) |
| `llm_context_precision_with_reference`, `context_recall` | RAGAS | Qualidade dos excertos recuperados |
| `valores_corretos` | Própria | % dos valores esperados presentes na resposta |
| `abstencao_correta`, `alucinacao`, `falsa_recusa` | Própria | Responder quando há resposta e recusar quando não há |
| `retrieval_hit@k` | Própria | Alguma das atas certas está nos excertos? |

A validação humana confirmou `valores_corretos` (ρ = 0,67 com a nota humana), mas não a
`faithfulness` do juiz (ρ = 0,24), por isso as conclusões principais assentam nas métricas
determinísticas.
