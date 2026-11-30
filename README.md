# Car Price Prediction — Full Project

## Project structure
```text
Car_Price_Prediction_Full_Code/
├── app.py
├── requirements.txt
├── setup.py
├── data/
├── Artifacts/
└── src/
    ├── components/
    │   ├── Data_ingestion.py
    │   ├── Data_transformation.py
    │   └── Model_trainer.py
    └── pipeline/
        ├── Training_pipeline.py
        └── Prediction_pipeline.py
```

## Run on Windows in VS Code
Open this folder in VS Code, then run these commands in its terminal:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m src.pipeline.Training_pipeline
python -m streamlit run app.py
```

If PowerShell blocks environment activation:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Open the local URL printed by Streamlit, usually http://localhost:8501.

## Dataset format
Place your actual CSV at `data/used_cars.csv`. It must include:
`brand, model_year, milage, fuel_type, hp, transmission, accident, clean_title, price`

The code also accepts `mileage` instead of `milage`, and `horsepower` instead of `hp`.
`accident` and `clean_title` should be encoded as 0/1.

If no CSV exists, the training script creates a synthetic dataset to demonstrate that the full application runs. Predictions from synthetic data are not real market estimates. Replace it with your real dataset for meaningful results.

## Retrain
After replacing the CSV, rerun:
`python -m src.pipeline.Training_pipeline`

The best-performing model is saved in `Artifacts/best_model.joblib`. A model comparison report is saved as `Artifacts/model_comparison.csv`.
