param(
    [ValidateSet("ml", "api", "streamlit")]
    [string]$Service = "api"
)

$ErrorActionPreference = "Stop"

if ($Service -eq "ml") {
    python -m uvicorn src.ml.model_api:app --port 8001
}
elseif ($Service -eq "api") {
    python -m uvicorn app.main:app --port 8000
}
elseif ($Service -eq "streamlit") {
    python -m streamlit run streamlit_app.py
}
