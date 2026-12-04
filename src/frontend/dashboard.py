import html
import math
import os

import folium
import openrouteservice
import requests
import streamlit as st
from streamlit_folium import st_folium


st.set_page_config(
    page_title="Taxi Price Prediction",
    page_icon="🚕",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root {
        --ride-muted: #93a4b8;
        --ride-teal: #5eead4;
        --ride-blue: #38bdf8;
        --ride-border: rgba(148, 163, 184, .19);
    }

    .block-container {
        max-width: 1480px;
        padding: 1.65rem 2rem 2.8rem;
    }

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(ellipse at 2% 0%, rgba(20, 184, 166, .13), transparent 30%),
            radial-gradient(ellipse at 100% 7%, rgba(56, 189, 248, .12), transparent 31%);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    h1, h2, h3, p, label {
        letter-spacing: -.02em;
    }

    .brand-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        margin: 0 0 1.25rem;
        padding: .15rem .15rem .9rem;
        border-bottom: 1px solid var(--ride-border);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: .7rem;
        min-width: 0;
    }

    .brand-mark {
        display: grid;
        width: 40px;
        height: 40px;
        flex: 0 0 40px;
        place-items: center;
        border: 1px solid rgba(94, 234, 212, .24);
        border-radius: 13px;
        color: #042b36;
        background: linear-gradient(145deg, #99f6e4, #38bdf8);
        box-shadow: 0 7px 19px rgba(20, 184, 166, .18);
    }

    .brand-name {
        margin: 0;
        color: var(--text-color);
        font-size: .96rem;
        font-weight: 850;
        letter-spacing: .035em;
    }

    .brand-tagline {
        margin: .12rem 0 0;
        color: var(--text-color);
        opacity: .56;
        font-size: .69rem;
    }

    .brand-meta {
        display: flex;
        align-items: center;
        gap: .55rem;
        color: var(--text-color);
        opacity: .72;
        font-size: .72rem;
        font-weight: 700;
        letter-spacing: .09em;
        text-transform: uppercase;
    }

    .meta-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #2dd4bf;
        box-shadow: 0 0 0 4px rgba(45, 212, 191, .10);
    }

    .hero {
        position: relative;
        overflow: hidden;
        margin-bottom: 1.45rem;
        padding: 1.55rem 1.8rem 1.65rem;
        border: 1px solid rgba(125, 211, 252, .17);
        border-radius: 25px;
        background:
            radial-gradient(circle at 88% 28%, rgba(45, 212, 191, .18), transparent 23%),
            linear-gradient(112deg, #0b1b2d 0%, #10334a 58%, #0c4250 100%);
        box-shadow: 0 18px 42px rgba(2, 8, 23, .17);
    }

    .hero:after {
        position: absolute;
        top: -90px;
        right: 7%;
        width: 250px;
        height: 250px;
        border: 1px solid rgba(125, 211, 252, .13);
        border-radius: 50%;
        box-shadow: 0 0 0 28px rgba(125, 211, 252, .035), 0 0 0 58px rgba(125, 211, 252, .025);
        content: "";
        pointer-events: none;
    }

    .hero-kicker {
        position: relative;
        z-index: 1;
        margin: 0 0 .45rem;
        color: #7de8da;
        font-size: .68rem;
        font-weight: 850;
        letter-spacing: .17em;
        text-transform: uppercase;
    }

    .hero-title {
        position: relative;
        z-index: 1;
        max-width: 740px;
        margin: 0;
        color: #f8fafc;
        font-size: clamp(1.7rem, 3.5vw, 2.6rem);
        font-weight: 850;
        letter-spacing: -.055em;
        line-height: 1.05;
    }

    .hero-copy {
        position: relative;
        z-index: 1;
        max-width: 620px;
        margin: .65rem 0 0;
        color: #c1d3df;
        font-size: .91rem;
        line-height: 1.55;
    }

    .hero-tags {
        position: relative;
        z-index: 1;
        display: flex;
        flex-wrap: wrap;
        gap: .5rem;
        margin-top: 1.05rem;
    }

    .hero-tag {
        padding: .35rem .65rem;
        border: 1px solid rgba(148, 210, 220, .20);
        border-radius: 999px;
        color: #d3f5ef;
        background: rgba(15, 54, 72, .55);
        font-size: .68rem;
        font-weight: 700;
    }

    .panel-heading {
        display: flex;
        align-items: flex-start;
        gap: .7rem;
        margin: .1rem 0 .85rem;
    }

    .step-number {
        display: grid;
        width: 31px;
        height: 31px;
        flex: 0 0 31px;
        place-items: center;
        border: 1px solid rgba(45, 212, 191, .25);
        border-radius: 10px;
        color: #5eead4;
        background: rgba(13, 148, 136, .11);
        font-size: .72rem;
        font-weight: 850;
    }

    .panel-title {
        margin: 0;
        color: var(--text-color);
        font-size: 1.08rem;
        font-weight: 820;
        letter-spacing: -.035em;
    }

    .panel-copy {
        margin: .2rem 0 0;
        color: var(--text-color);
        opacity: .59;
        font-size: .78rem;
        line-height: 1.4;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid var(--ride-border) !important;
        border-radius: 21px !important;
        background: rgba(15, 23, 42, .24);
        box-shadow: 0 12px 30px rgba(2, 8, 23, .07);
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input {
        min-height: 2.8rem;
        border-radius: 11px;
    }

    [data-testid="stTextInput"] label,
    [data-testid="stNumberInput"] label {
        font-size: .78rem;
        font-weight: 700;
    }

    [data-testid="stForm"] {
        border: 0;
    }

    [data-testid="stFormSubmitButton"] button {
        min-height: 3.05rem;
        border: 0;
        border-radius: 12px;
        color: #062b36;
        background: linear-gradient(105deg, #99f6e4, #38bdf8);
        font-size: .88rem;
        font-weight: 850;
        box-shadow: 0 8px 20px rgba(56, 189, 248, .15);
        transition: transform .16s ease, box-shadow .16s ease;
    }

    [data-testid="stFormSubmitButton"] button:hover {
        border: 0;
        color: #062b36;
        transform: translateY(-1px);
        box-shadow: 0 12px 25px rgba(56, 189, 248, .24);
    }

    .form-footnote {
        display: flex;
        align-items: center;
        gap: .45rem;
        margin: .2rem .1rem 0;
        color: var(--text-color);
        opacity: .55;
        font-size: .71rem;
    }

    .confidence-note {
        display: flex;
        align-items: flex-start;
        gap: .65rem;
        margin-top: .8rem;
        padding: .8rem .9rem;
        border: 1px solid rgba(56, 189, 248, .15);
        border-radius: 15px;
        background: rgba(14, 116, 144, .07);
        color: var(--text-color);
        font-size: .75rem;
        line-height: 1.5;
    }

    .confidence-icon {
        color: #5eead4;
        font-size: 1rem;
        line-height: 1.2;
    }

    .map-toolbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: .7rem;
        margin: .05rem 0 .65rem;
    }

    .map-label {
        color: var(--text-color);
        opacity: .55;
        font-size: .67rem;
        font-weight: 850;
        letter-spacing: .13em;
    }

    .map-chip {
        display: inline-flex;
        align-items: center;
        gap: .4rem;
        padding: .32rem .62rem;
        border: 1px solid rgba(45, 212, 191, .20);
        border-radius: 999px;
        color: #5eead4;
        background: rgba(13, 148, 136, .09);
        font-size: .67rem;
        font-weight: 800;
    }

    .map-chip-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: currentColor;
    }

    [data-testid="stIFrame"] {
        overflow: hidden;
        border: 1px solid rgba(148, 163, 184, .16);
        border-radius: 16px;
        box-shadow: 0 9px 24px rgba(2, 8, 23, .10);
    }

    .route-endpoints {
        display: flex;
        align-items: center;
        gap: .55rem;
        margin: .75rem 0 .1rem;
        padding: .62rem .75rem;
        border: 1px solid var(--ride-border);
        border-radius: 12px;
        background: rgba(15, 23, 42, .22);
    }

    .endpoint {
        min-width: 0;
        flex: 1;
    }

    .endpoint-label {
        margin: 0 0 .16rem;
        color: var(--text-color);
        opacity: .48;
        font-size: .62rem;
        font-weight: 850;
        letter-spacing: .10em;
        text-transform: uppercase;
    }

    .endpoint-value {
        overflow: hidden;
        margin: 0;
        color: var(--text-color);
        font-size: .76rem;
        font-weight: 700;
        text-overflow: ellipsis;
        white-space: nowrap;
    }

    .endpoint-arrow {
        color: #5eead4;
        font-size: 1.05rem;
    }

    .summary-label {
        margin: 1rem 0 .55rem;
        color: var(--text-color);
        opacity: .58;
        font-size: .67rem;
        font-weight: 850;
        letter-spacing: .13em;
        text-transform: uppercase;
    }

    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: .65rem;
    }

    .metric-card {
        min-width: 0;
        padding: .85rem .85rem .8rem;
        border: 1px solid var(--ride-border);
        border-radius: 16px;
        background: rgba(15, 23, 42, .31);
        box-shadow: 0 7px 18px rgba(2, 8, 23, .055);
    }

    .metric-card--fare {
        border-color: rgba(45, 212, 191, .31);
        background:
            radial-gradient(circle at 100% 0%, rgba(45, 212, 191, .16), transparent 45%),
            linear-gradient(145deg, rgba(10, 70, 76, .92), rgba(8, 43, 61, .96));
        box-shadow: 0 10px 24px rgba(13, 148, 136, .12);
    }

    .metric-top {
        display: flex;
        align-items: center;
        gap: .42rem;
        margin-bottom: .65rem;
    }

    .metric-icon {
        display: inline-grid;
        width: 25px;
        height: 25px;
        flex: 0 0 25px;
        place-items: center;
        border-radius: 8px;
        color: #8be9df;
        background: rgba(45, 212, 191, .12);
        font-size: .84rem;
    }

    .metric-label {
        overflow: hidden;
        color: #9fb3c4;
        font-size: .62rem;
        font-weight: 850;
        letter-spacing: .075em;
        text-overflow: ellipsis;
        text-transform: uppercase;
        white-space: nowrap;
    }

    .metric-value {
        overflow-wrap: anywhere;
        color: var(--text-color);
        font-size: clamp(1.05rem, 1.8vw, 1.42rem);
        font-weight: 850;
        letter-spacing: -.055em;
        line-height: 1.15;
    }

    .metric-card--fare .metric-value {
        color: #91f2df;
        font-size: clamp(1.03rem, 1.8vw, 1.35rem);
    }

    .metric-detail {
        margin-top: .34rem;
        color: #91a8ba;
        font-size: .67rem;
        line-height: 1.35;
    }

    .estimate-disclaimer {
        margin: .65rem .1rem 0;
        color: var(--text-color);
        opacity: .52;
        font-size: .69rem;
        line-height: 1.45;
    }

    .empty-state {
        display: flex;
        align-items: flex-start;
        gap: .7rem;
        margin-top: .8rem;
        padding: .82rem .9rem;
        border: 1px dashed rgba(148, 163, 184, .25);
        border-radius: 14px;
        color: var(--text-color);
        opacity: .72;
        font-size: .76rem;
        line-height: 1.45;
    }

    .empty-state-icon {
        color: #5eead4;
        font-size: 1rem;
    }

    @media (max-width: 900px) {
        .block-container {
            padding-right: 1.1rem;
            padding-left: 1.1rem;
        }

        .metrics-grid {
            grid-template-columns: 1fr;
        }
    }

    @media (max-width: 640px) {
        .block-container {
            padding-top: 1rem;
        }

        .hero {
            padding: 1.2rem 1.1rem 1.3rem;
            border-radius: 20px;
        }

        .hero:after {
            right: -100px;
        }

        .brand-meta {
            font-size: .6rem;
        }

        .route-endpoints {
            align-items: flex-start;
        }

        .endpoint-value {
            font-size: .69rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def format_sek(value: float) -> str:
    """Format a monetary value using Swedish number formatting."""
    formatted = f"{value:,.2f}".replace(",", " ").replace(".", ",")
    return f"{formatted} SEK"


def metric_card(
    label: str,
    value: str,
    detail: str,
    icon: str,
    featured: bool = False,
) -> str:
    """Return one compact HTML metric card."""
    card_class = "metric-card metric-card--fare" if featured else "metric-card"
    return (
        f'<div class="{card_class}">'
        f'<div class="metric-top">'
        f'<span class="metric-icon">{icon}</span>'
        f'<span class="metric-label">{html.escape(label)}</span>'
        f"</div>"
        f'<div class="metric-value">{html.escape(value)}</div>'
        f'<div class="metric-detail">{html.escape(detail)}</div>'
        f"</div>"
    )


def route_endpoints(pickup: str, destination: str) -> str:
    """Render the selected route endpoints safely."""
    return (
        '<div class="route-endpoints">'
        '<div class="endpoint"><p class="endpoint-label">Pickup</p>'
        f'<p class="endpoint-value">{html.escape(pickup)}</p></div>'
        '<span class="endpoint-arrow">→</span>'
        '<div class="endpoint"><p class="endpoint-label">Destination</p>'
        f'<p class="endpoint-value">{html.escape(destination)}</p></div>'
        "</div>"
    )


if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None
if "folium_map" not in st.session_state:
    st.session_state.folium_map = None

ors_client = None
try:
    api_key = st.secrets["ORS_API_KEY"]
    if api_key:
        ors_client = openrouteservice.Client(key=api_key)
except Exception:
    # Render the dashboard even when the optional route key is not configured.
    ors_client = None

api_url = os.getenv("TAXI_API_URL", "http://127.0.0.1:8000/predict")


st.markdown(
    """
    <div class="brand-bar">
      <div class="brand">
        <div class="brand-mark">
          <svg width="23" height="23" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <path d="M5 11.5 6.7 7.7A2 2 0 0 1 8.5 6.5h7a2 2 0 0 1 1.8 1.2l1.7 3.8"
                  stroke="#073847" stroke-width="1.8" stroke-linecap="round"/>
            <path d="M4.5 11.5h15a1.5 1.5 0 0 1 1.5 1.5v4a1 1 0 0 1-1 1h-1v1h-2v-1H7v1H5v-1H4a1 1 0 0 1-1-1v-4a1.5 1.5 0 0 1 1.5-1.5Z"
                  stroke="#073847" stroke-width="1.8" stroke-linejoin="round"/>
            <path d="M7 14.5h.01M17 14.5h.01M9 6.5l.8-2h4.4l.8 2"
                  stroke="#073847" stroke-width="1.8" stroke-linecap="round"/>
          </svg>
        </div>
        <div>
          <p class="brand-name">TAXI PRICE PREDICTION</p>
          <p class="brand-tagline">A smarter way to estimate your ride</p>
        </div>
      </div>
      <div class="brand-meta"><span class="meta-dot"></span> Stockholm · Sweden</div>
    </div>

    <div class="hero">
      <p class="hero-kicker">Smart mobility / Fare estimator</p>
      <h1 class="hero-title">Know your route.<br>Know your fare.</h1>
      <p class="hero-copy">Plan your journey with real driving routes and an instant machine-learning fare estimate — all in one place.</p>
      <div class="hero-tags">
        <span class="hero-tag">⌁ Route-aware</span>
        <span class="hero-tag">◷ Journey time</span>
        <span class="hero-tag">✦ ML estimate</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([0.88, 1.12], gap="large")

with left_col:
    st.markdown(
        """
        <div class="panel-heading">
          <span class="step-number">01</span>
          <div>
            <p class="panel-title">Plan your ride</p>
            <p class="panel-copy">Choose where your journey starts and ends.</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        with st.form("trip_details_form"):
            start_address = st.text_input(
                "Pickup location",
                value="Stockholm Central Station",
                placeholder="Where should we pick you up?",
            )
            end_address = st.text_input(
                "Destination",
                value="Avicii Arena, Stockholm",
                placeholder="Where are you going?",
            )

            st.markdown(
                '<p class="panel-copy" style="margin:.85rem 0 .45rem">FARE PREFERENCES</p>',
                unsafe_allow_html=True,
            )

            passenger_col, base_fare_col = st.columns(2)
            with passenger_col:
                passenger_count = st.number_input(
                    "Passengers",
                    min_value=1,
                    max_value=8,
                    value=1,
                    step=1,
                )
            with base_fare_col:
                base_fare = st.number_input(
                    "Base fare (SEK)",
                    min_value=0.0,
                    value=50.0,
                    step=1.0,
                    format="%.2f",
                )

            km_col, minute_col = st.columns(2)
            with km_col:
                per_km_rate = st.number_input(
                    "Price per km (SEK)",
                    min_value=0.0,
                    value=18.0,
                    step=0.1,
                    format="%.2f",
                )
            with minute_col:
                per_minute_rate = st.number_input(
                    "Price per minute (SEK)",
                    min_value=0.0,
                    value=7.0,
                    step=0.1,
                    format="%.2f",
                )

            submitted = st.form_submit_button(
                "Estimate my fare  →",
                type="primary",
                use_container_width=True,
            )

        st.markdown(
            '<p class="form-footnote"><span>⌖</span> Route calculated with OpenRouteService</p>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="confidence-note"><span class="confidence-icon">✦</span>'
        '<span><strong>One clear estimate.</strong><br>See your route, travel time and predicted fare before you go.</span></div>',
        unsafe_allow_html=True,
    )

    if not ors_client:
        st.info(
            "Route lookup is not configured yet. Add your OpenRouteService key "
            "to .streamlit/secrets.toml as ORS_API_KEY."
        )


if submitted:
    if not start_address.strip() or not end_address.strip():
        st.session_state.prediction_result = {
            "error": "Enter both a pickup location and a destination."
        }
        st.session_state.folium_map = None
    elif not ors_client:
        st.session_state.prediction_result = {
            "error": "Route service is not configured. Add your OpenRouteService API key and try again."
        }
        st.session_state.folium_map = None
    else:
        try:
            with st.spinner("Finding your route and estimating the fare..."):
                start_geocode = ors_client.pelias_search(
                    text=start_address.strip(),
                    size=1,
                )
                start_features = start_geocode.get("features", [])
                if not start_features:
                    raise ValueError(
                        "We couldn't find the pickup location. Check the address and try again."
                    )

                end_geocode = ors_client.pelias_search(
                    text=end_address.strip(),
                    size=1,
                )
                end_features = end_geocode.get("features", [])
                if not end_features:
                    raise ValueError(
                        "We couldn't find the destination. Check the address and try again."
                    )

                start_coords = start_features[0]["geometry"]["coordinates"]
                end_coords = end_features[0]["geometry"]["coordinates"]
                route = ors_client.directions(
                    coordinates=[start_coords, end_coords],
                    profile="driving-car",
                    format="geojson",
                )

                route_features = route.get("features", [])
                if not route_features:
                    raise ValueError("No driving route was found between these locations.")

                route_feature = route_features[0]
                summary = route_feature["properties"]["summary"]
                distance_km = float(summary["distance"]) / 1000
                duration_min = float(summary["duration"]) / 60

                payload = {
                    "Trip_Distance_km": distance_km,
                    "Passenger_Count": int(passenger_count),
                    "Base_Fare": float(base_fare),
                    "Per_Km_Rate": float(per_km_rate),
                    "Per_Minute_Rate": float(per_minute_rate),
                    "Trip_Duration_Minutes": duration_min,
                }

                response = requests.post(api_url, json=payload, timeout=30)
                response.raise_for_status()
                prediction = response.json()
                predicted_price = float(prediction["predicted_price"])

                if not math.isfinite(predicted_price) or predicted_price < 0:
                    raise ValueError("The prediction service returned an invalid fare.")

                route_coordinates = route_feature["geometry"]["coordinates"]
                route_points = [(coord[1], coord[0]) for coord in route_coordinates]
                if len(route_points) < 2:
                    raise ValueError("The route service returned incomplete map data.")

                midpoint = (
                    (route_points[0][0] + route_points[-1][0]) / 2,
                    (route_points[0][1] + route_points[-1][1]) / 2,
                )
                route_map = folium.Map(
                    location=midpoint,
                    zoom_start=12,
                    tiles="CartoDB positron",
                    control_scale=True,
                )
                folium.PolyLine(
                    route_points,
                    color="#0D9488",
                    weight=5,
                    opacity=0.92,
                    smooth_factor=1.5,
                ).add_to(route_map)
                folium.Marker(
                    route_points[0],
                    tooltip="Pickup",
                    popup=folium.Popup(html.escape(start_address.strip()), max_width=260),
                    icon=folium.Icon(color="green", icon="play", prefix="fa"),
                ).add_to(route_map)
                folium.Marker(
                    route_points[-1],
                    tooltip="Destination",
                    popup=folium.Popup(html.escape(end_address.strip()), max_width=260),
                    icon=folium.Icon(color="red", icon="flag", prefix="fa"),
                ).add_to(route_map)
                route_map.fit_bounds(route_points, padding=(22, 22))

                st.session_state.prediction_result = {
                    "distance": distance_km,
                    "duration": duration_min,
                    "price": predicted_price,
                    "pickup": start_address.strip(),
                    "destination": end_address.strip(),
                }
                st.session_state.folium_map = route_map

        except ValueError as exc:
            st.session_state.prediction_result = {"error": str(exc)}
            st.session_state.folium_map = None
        except requests.RequestException:
            st.session_state.prediction_result = {
                "error": "The prediction API could not be reached. Check that the FastAPI service is running."
            }
            st.session_state.folium_map = None
        except Exception:
            st.session_state.prediction_result = {
                "error": (
                    "Something went wrong while building your estimate. "
                    "Check the addresses and service configuration, then try again."
                )
            }
            st.session_state.folium_map = None


with right_col:
    st.markdown(
        """
        <div class="panel-heading">
          <span class="step-number">02</span>
          <div>
            <p class="panel-title">Your journey</p>
            <p class="panel-copy">Preview the route and review your fare estimate.</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    result = st.session_state.prediction_result
    with st.container(border=True):
        if st.session_state.folium_map is not None:
            st.markdown(
                '<div class="map-toolbar"><span class="map-label">ROUTE PREVIEW</span>'
                '<span class="map-chip"><span class="map-chip-dot"></span> Route ready</span></div>',
                unsafe_allow_html=True,
            )
            st_folium(
                st.session_state.folium_map,
                width=700,
                height=315,
                key="taxi_route_map",
                returned_objects=[],
            )
        else:
            initial_map = folium.Map(
                location=[59.33, 18.06],
                zoom_start=11,
                tiles="CartoDB positron",
                control_scale=True,
            )
            st.markdown(
                '<div class="map-toolbar"><span class="map-label">STOCKHOLM AREA</span>'
                '<span class="map-chip"><span class="map-chip-dot"></span> Map preview</span></div>',
                unsafe_allow_html=True,
            )
            st_folium(
                initial_map,
                width=700,
                height=315,
                key="taxi_route_map_placeholder",
                returned_objects=[],
            )

        if result and "error" in result:
            st.error(result["error"])

        if result and "price" in result:
            st.markdown(
                route_endpoints(result["pickup"], result["destination"]),
                unsafe_allow_html=True,
            )
            cards = "".join(
                [
                    metric_card(
                        "Distance",
                        f'{result["distance"]:.1f} km',
                        "Driving distance",
                        "↗",
                    ),
                    metric_card(
                        "Travel time",
                        f'{result["duration"]:.0f} min',
                        "Estimated journey time",
                        "◷",
                    ),
                    metric_card(
                        "Estimated fare",
                        format_sek(result["price"]),
                        "Machine-learning estimate",
                        "✦",
                        featured=True,
                    ),
                ]
            )
            st.markdown(
                '<p class="summary-label">YOUR TRIP SUMMARY</p>'
                f'<div class="metrics-grid">{cards}</div>'
                '<p class="estimate-disclaimer">Indicative estimate only. Actual fares may vary depending on traffic, waiting time and provider pricing.</p>',
                unsafe_allow_html=True,
            )
        else:
            cards = "".join(
                [
                    metric_card("Distance", "—", "Driving distance", "↗"),
                    metric_card("Travel time", "—", "Journey duration", "◷"),
                    metric_card("Estimated fare", "—", "Your estimate", "✦", featured=True),
                ]
            )
            st.markdown(
                '<p class="summary-label">YOUR TRIP SUMMARY</p>'
                f'<div class="metrics-grid">{cards}</div>'
                '<div class="empty-state"><span class="empty-state-icon">✦</span>'
                '<span>Your journey details will appear here. Add your locations and calculate an estimate to get started.</span></div>',
                unsafe_allow_html=True,
            )


st.markdown(
    '<div style="margin-top:1.6rem;padding-top:.85rem;border-top:1px solid rgba(148,163,184,.16);'
    'color:var(--text-color);opacity:.45;font-size:.68rem;display:flex;justify-content:space-between;gap:.6rem;flex-wrap:wrap">'
    '<span>TAXI PRICE PREDICTION · SMART MOBILITY DEMO</span>'
    '<span>Built with Streamlit · FastAPI · scikit-learn</span></div>',
    unsafe_allow_html=True,
)
