# Run the taxi app demo

This guide starts the actual Streamlit frontend and FastAPI prediction service locally.

> There is no public hosted demo configured in this repository yet. The images in the screenshots folder are illustrative UI previews, not recordings from a running session.

## 1. Install and prepare

Use Python 3.13 and install the project dependencies:

~~~bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m src.model_development.train_model
~~~

## 2. Configure route lookup

Create the file .streamlit/secrets.toml:

~~~toml
ORS_API_KEY = "YOUR_OPENROUTESERVICE_API_KEY"
~~~

The key is required for address lookup and driving directions. Keep the real secrets file out of Git.

## 3. Start the API

In terminal 1, from the repository root:

~~~bash
uvicorn src.backend.api:app --reload
~~~

Check the service at http://127.0.0.1:8000/health. The prediction API must be running before you calculate a fare.

## 4. Start the frontend

In terminal 2:

~~~bash
streamlit run src/frontend/dashboard.py
~~~

Open http://localhost:8501.

The frontend uses http://127.0.0.1:8000/predict by default. To use a separately hosted API, set TAXI_API_URL to that service's /predict endpoint.

## 5. Try a trip

Enter a pickup and destination, review the fare inputs, and select **Estimate my fare**. The app geocodes both addresses, requests a driving route, sends route features to FastAPI, and displays the model's estimated fare with the route map. The model was trained on synthetic fares in USD and does not provide real-world Stockholm fares.

## Hosting a public demo

A hosted demo requires two reachable services:

1. Deploy src.backend.api:app as a public FastAPI service.
2. Deploy src/frontend/dashboard.py on a Streamlit host.

Set TAXI_API_URL on the Streamlit service to the public FastAPI /predict endpoint, and configure ORS_API_KEY in the host's secret manager. Do not point a public Streamlit deployment at 127.0.0.1; that address refers to the Streamlit container itself, not the separately deployed API.

Before sharing a public URL, verify /health, /predict, address lookup, and a complete route-to-fare request in the deployed environment.
