<div align="center">

# Taxi Price Prediction
### Full-Stack Machine Learning · Interactive Route-Based Fare Estimation

<img src="assets/taxi-price-prediction-banner.svg?v=395a86" alt="Taxi Price Prediction — full-stack machine learning banner" width="100%"/>

[![CI](https://github.com/erfantk25-lab/taxi-prediction-fullstack-ERFAN/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/erfantk25-lab/taxi-prediction-fullstack-ERFAN/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.13-395A86?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI-395A86?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-395A86?logo=streamlit&logoColor=white)
![scikit--learn](https://img.shields.io/badge/ML-scikit--learn-395A86?logo=scikitlearn&logoColor=white)
![Portfolio project](https://img.shields.io/badge/Project-Portfolio-395A86)

**[Watch the recorded demo](#watch-the-app-estimate-a-fare)** · [See the architecture](#architecture) · [Run locally](docs/DEMO.md)

</div>

A full-stack machine-learning application that estimates taxi fares from trip details and real driving routes. Users enter a pickup and destination address, the frontend retrieves route information, and a trained regression pipeline predicts the fare through a FastAPI service.

## Watch the app estimate a fare

<p align="center">
  <img src="assets/taxi-model-demo-mobile.gif" width="640" alt="Recorded Streamlit demo: an example trip to Avicii Arena returns 21.15 USD from the model">
</p>

[Watch the full dashboard recording](assets/taxi-model-demo.gif)

The recording uses the real Streamlit app, FastAPI endpoint and trained scikit-learn model. The Stockholm route inputs are fixed for the recording; no live OpenRouteService lookup is performed. The model returned **21.15 USD** for this example. The model was trained on [synthetic taxi fares documented in USD](https://astamm.github.io/data-science-with-r/Evaluations/2024_2025/03_Final_Exam/FinalExam_20250116.html#a-data-set-on-taxi-prices); it was not trained on Stockholm taxi prices. The Stockholm locations are an example of the interface, not a local fare quote.

[Run the app locally](docs/DEMO.md) · [See the API example](#verify-the-backend)

---

## Quick navigation

[Project overview](#project-overview) · [Architecture](#architecture) · [Product preview](#product-preview) · [Model](#model-training-and-evaluation) · [Setup](#setup) · [Run](#run-the-application) · [API](#api-reference) · [Demo guide](docs/DEMO.md)

## Project overview

<blockquote>
<strong>From two addresses to an estimated fare.</strong><br/>
The application combines geocoding, route calculation, model inference, and an interactive map in one workflow.
</blockquote>

| Layer | Technology | Responsibility |
|---|---|---|
| **Frontend** | Streamlit | Trip input and user experience |
| **Routing** | OpenRouteService | Geocoding and driving-route data |
| **API** | FastAPI | Prediction endpoint and service health |
| **Machine learning** | scikit-learn | Fare regression pipeline |
| **Map** | Folium | Interactive route visualization |
| **Artifacts** | Joblib / JSON | Model persistence and training metadata |

## Architecture

<div align="center">
<img src="assets/taxi-architecture.svg?v=395a86" width="100%" alt="Architecture diagram showing Streamlit, OpenRouteService, FastAPI, scikit-learn and predicted taxi fare"/>
<sub><em>End-to-end flow: address input → route features → API inference → predicted fare.</em></sub>
</div>

The frontend obtains route information and sends trip features to the API. FastAPI performs inference with the saved scikit-learn pipeline and returns the predicted price to Streamlit, where Folium displays the route.

The frontend and API run as separate processes. The frontend sends calculated trip features to the backend; the backend is responsible for model inference.

## Model training and evaluation

The training script is the reproducible source of truth:

```bash
python -m src.model_development.train_model
```

It reads `data/taxi_trip_clean.csv`, uses an 80/20 train/test split with `random_state=42`, evaluates Linear Regression, Decision Tree, and Random Forest models, and compares them using RMSE. Each candidate is wrapped in a pipeline containing a mean-value `SimpleImputer`. The best candidate is then retrained on the complete dataset.

**Generated artifacts**

| Artifact | Purpose |
|---|---|
| `taxi_price_model.pkl` | Fitted preprocessing and regression pipeline loaded by the API |
| `model_metadata.json` | Selected model, feature names, candidate RMSE scores, training row count, and scikit-learn version |

The notebook `testing_models.ipynb` documents the original experiments. Its previously recorded test RMSE values were:

| Model | Historical RMSE |
|---|---:|
| Random Forest | **11.3966** |
| Linear Regression | 16.9534 |
| Decision Tree | 19.1344 |

These are historical notebook results, not a claim that the current training script has been executed in every environment. Run the training script to generate fresh scores and metadata.

## Verified outcomes

- **Historical model comparison:** Random Forest recorded the lowest RMSE in the original experiment notebook.
- **Automated verification:** GitHub Actions trains the model and runs the API test suite with `pytest`.
- **Recorded successful run:** [Workflow run #22 — 17 November 2026](https://github.com/erfantk25-lab/taxi-prediction-fullstack-ERFAN/actions/runs/44066430795).

## Tech stack

<div align="center">

[![Python](https://img.shields.io/badge/Python-395A86?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-395A86?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-395A86?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-395A86?style=flat&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-395A86?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-395A86?style=flat&logo=numpy&logoColor=white)](https://numpy.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-395A86?style=flat&logo=githubactions&logoColor=white)](https://github.com/features/actions)

</div>

- Python 3.13, FastAPI, Uvicorn, Streamlit
- Pandas, NumPy, scikit-learn, Joblib
- Folium, Streamlit-Folium
- OpenRouteService, Requests

## Setup

Python 3.13 is recommended to match the notebook environment.

```bash
git clone https://github.com/erfantk25-lab/taxi-prediction-fullstack-ERFAN.git
cd taxi-prediction-fullstack-ERFAN

python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and train/export the model:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m src.model_development.train_model
```

### OpenRouteService API key

Create `.streamlit/secrets.toml`:

```toml
ORS_API_KEY = "YOUR_OPENROUTESERVICE_API_KEY"
```

Get an API key from [OpenRouteService](https://openrouteservice.org/). The real `secrets.toml` file is excluded by `.gitignore`; never commit API keys.

## Run the application

Start the backend in terminal 1:

```bash
uvicorn src.backend.api:app --reload
```

Start the frontend in terminal 2:

```bash
streamlit run src/frontend/dashboard.py
```

Open the Streamlit URL printed in the terminal (normally [http://localhost:8501](http://localhost:8501)).

### Verify the backend

With the backend running, check that both the model and dataset loaded:

```bash
curl http://127.0.0.1:8000/health
```

A ready service returns `"status": "ok"`, `"model_loaded": true`, and `"dataset_loaded": true`. If the model is unavailable, the API reports a degraded state; run the training command from Setup and restart the backend.

Send a test prediction:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Trip_Distance_km": 10.5,
    "Passenger_Count": 1,
    "Base_Fare": 50.0,
    "Per_Km_Rate": 18.0,
    "Per_Minute_Rate": 7.0,
    "Trip_Duration_Minutes": 15.0
  }'
```

The response contains a `predicted_price` value. The exact result depends on the model artifact generated from the training data.

Interactive API documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) · Health: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

## API reference

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | API welcome message |
| `GET` | `/health` | Model and dataset readiness |
| `GET` | `/data/head?n=10` | First rows of the cleaned dataset |
| `GET` | `/data/trip/{trip_id}` | Retrieve a row by DataFrame index |
| `POST` | `/predict` | Predict a trip price |

**Example prediction payload**

```json
{
  "Trip_Distance_km": 10.5,
  "Passenger_Count": 1,
  "Base_Fare": 50.0,
  "Per_Km_Rate": 18.0,
  "Per_Minute_Rate": 7.0,
  "Trip_Duration_Minutes": 15.0
}
```

The response contains a `predicted_price` value in USD. The result depends on the trained model artifact.

## Automated checks

GitHub Actions runs model training and API smoke tests on pushes and pull requests. Run the same checks locally:

```bash
python -m pip install -r requirements.txt
python -m src.model_development.train_model
python -m pytest -q
```

The frontend API address can be overridden with the `TAXI_API_URL` environment variable. The default is `http://127.0.0.1:8000/predict`.

## Product preview

> **Visual previews, not live-session screenshots.** These refreshed illustrations communicate the intended dashboard layout and user journey. Capture real screenshots from a running app before presenting them as production evidence.

<div align="center">
  <img src="screenshots/dashboard-preview.svg" width="100%" alt="Illustrative preview of the refreshed Taxi Price Prediction dashboard"/>
  <br/>
  <strong>Dashboard preview · Trip form, route map and summary</strong>
</div>

<div align="center">
  <img src="screenshots/product-walkthrough.svg" width="100%" alt="Three-step illustrative walkthrough of the taxi fare estimation flow"/>
  <br/>
  <strong>Product walkthrough · Enter trip, preview route, review estimate</strong>
</div>

For a recording of the running app, see [Watch the app estimate a fare](#watch-the-app-estimate-a-fare). For setup instructions, see the [demo guide](docs/DEMO.md).

<details>
<summary><strong>Repository structure</strong></summary>

```text
.
├── data/
│   └── taxi_trip_clean.csv
├── src/
│   ├── backend/
│   │   └── api.py
│   ├── frontend/
│   │   └── dashboard.py
│   └── model_development/
│       ├── testing_models.ipynb
│       ├── train_model.py
│       ├── taxi_price_model.pkl
│       └── model_metadata.json
├── screenshots/
├── .streamlit/
│   └── secrets.toml.example
├── requirements.txt
└── README.md
```

Model files are generated by the training script. If they are not present in a fresh clone, run the training step before starting the API.

</details>

## Engineering notes

- Training and inference use the same ordered feature list.
- Preprocessing is packaged with the estimator in one scikit-learn pipeline.
- The API checks the model's feature names and turns model-load failures into a clear degraded health state.
- The training script writes model metadata so the artifact can be traced to its training configuration.
- Joblib model files are pickle-based. Only load model artifacts from a trusted source, and keep training and serving dependency versions aligned.

---

<div align="center">

**Individual portfolio project** · Designed and implemented as a full-stack machine-learning application.

[GitHub repository](https://github.com/erfantk25-lab/taxi-prediction-fullstack-ERFAN) · [Portfolio](https://erfantk25-lab.github.io/) · [GitHub profile](https://github.com/erfantk25-lab)

</div>
