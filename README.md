# NAMO: Genesis v2.0 – The Living Ethical Intelligence System

Self-evolving, emotionally coherent, ethically aligned AI framework (FastAPI).

## Local
pip install -r requirements.txt
uvicorn api.server:app --reload

## Deploy (Cloud Run)
PROJECT_ID=<your-project> REGION=asia-southeast1 bash scripts/deploy_cloud_run.sh

## API
POST /namo/interact
