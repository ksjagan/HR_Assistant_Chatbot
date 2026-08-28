# HR Help Assistant

An interview-ready HR decision support assistant that demonstrates:

- ML-based employee satisfaction prediction
- Local SQLite employee data tools
- Small HR policy RAG
- LangChain tool calling without autonomous agents
- Prompt templates and production-style system prompting
- Structured outputs with Pydantic validation
- FastAPI app layer plus separate ML API

## Project Flow

The main learning artifact is `notebooks/01_hr_assistant_end_to_end.ipynb`.

The notebook starts with the ML model and reads prepared data directly from `data/raw/employees.csv`. Data generation is intentionally separate in `src/data/generate_sample_data.py`.

For classroom use, the notebook is self-contained and does not import code from `src/`. The `src/` and `app/` folders contain the backend/API implementation of the same architecture.

## Setup

```bash
pip install -r requirements.txt
copy .env.example .env
```

Add your `OPENAI_API_KEY` to `.env`.

## Run Core Preparation

```bash
python -m src.data.generate_sample_data
python -m src.data.feature_engineering
python -m src.ml.train_model
python -m src.data.setup_database
python -m src.rag.ingest
```

## Run APIs

Start the ML API:

```bash
uvicorn src.ml.model_api:app --port 8001
```

Start the HR assistant API:

```bash
uvicorn app.main:app --port 8000
```

Start the Streamlit chat UI:

```bash
streamlit run streamlit_app.py
```

For satisfaction-risk chat questions, keep both APIs running:

- ML API on port `8001`
- HR assistant API on port `8000`

## Example Requests

```json
{
  "message": "Predict satisfaction risk for employee E10001"
}
```

```json
{
  "message": "What does the policy say about maternity leave?"
}
```

```json
{
  "message": "Show me employees in Engineering with satisfaction risk signals"
}
```
