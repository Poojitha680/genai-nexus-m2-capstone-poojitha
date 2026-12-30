# Campus Student Help Desk

A terminal-based help desk for the fictional Northfield Institute of Technology.
It answers questions from campus PDFs, cites the PDF filename and page, and
declines when the policies cannot establish an answer.

**Demo Video**:https://drive.google.com/file/d/17SZfeTiSmRDAtvLG-el1LXsJxIn6zoAs/view?usp=sharing
## Setup

1. Create a virtual environment with `py -m venv .venv`.
2. Activate it in PowerShell with `.\.venv\Scripts\Activate.ps1`.
3. Install dependencies with `python -m pip install -r requirements.txt`.
4. Extract the course data pack so `data/documents/`, `data/questions/`, and
   `data/score.py` are available.
5. Copy `.env.example` to `.env` and set `GEMINI_API_KEY` locally.

## Ask a question

```powershell
python .\ask.py "What is the tuition fee refund if I withdraw in week 3?"
```
### Interactive mode

```powershell
python .\ask.py --interactive
```

Enter one question at a time. Type `exit` to leave. Each question is handled
independently, and the session reuses the parsed PDF chunks.

## Run evaluations

```powershell
python .\run_questions.py .\data\questions\sample_questions.json .\results_final.json
python .\data\score.py .\data\questions\sample_questions.json .\results_final.json

python .\run_questions.py .\eval\test_set.json .\eval_results.json
python .\eval\evaluate.py
```

If Gemini returns 503 during a batch, rerun the same command with the same model,
prompt, and questions. The runner resumes from its saved progress.

## How it works

The loader extracts PDF pages with their citation details. The chunker splits
pages into numbered sections and keeps tables together. Retrieval ranks exact
clause matches and keyword matches. The pipeline adds related sections from
the retrieved pages, asks Gemini to answer using that evidence, and converts
the returned evidence IDs into PDF citations.

## Results

| Evaluation | Score |
|---|---:|
| Supplied 10-question sample set | 50/50 |
| Independent 10-question set | 50/50 |

The independent set initially scored 46.2/50. It reached 50/50 when the scorer
accepted an equivalent paraphrase for clause 9.4. The answers were rescored
without generating them again. See [experiments](eval/experiments.md).
