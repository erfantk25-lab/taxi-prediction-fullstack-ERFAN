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
    .block-container {
        max-width: 1440px;
        padding-top: 2rem;
        padding-bottom: 2.5rem;
    }

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 8% 0%, rgba(19, 112, 145, .14), transparent 30%),
            radial-gradient(circle at 100% 12%, rgba(29, 78, 216, .12), transparent 28%);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    h1, h2, h3, p, label {
        letter-spacing: -0.02em;
    }

    .app-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        margin: 0 0 1.5rem 0;
        padding: 1.35rem 1.55rem;
        border: 1px solid rgba(148, 163, 184, .20);
        border-radius: 24px;
        background: linear-gradient(115deg, rgba(10, 25, 45, .96), rgba(13, 49, 72, .92));
        box-shadow: 0 18px 45px rgba(2, 8, 23, .18);
    }

    .brand-lockup {
        display: flex;
        align-items: center;
        gap: 1rem;
        min-width: 0;
    }

    .brand-icon {
        display: grid;
        place-items: center;
        width: 52px;
        height: 52px;
        flex: 0 0 52px;
        border-radius: 17px;
        color: #042b36;
        font-size: 1.65rem;
        background: linear-gradient(145deg, #6ee7d8, #38bdf8);
        box-shadow: 0 8px 22px rgba(56, 189, 248, .22);
    }

    .eyebrow {
        margin: 0 0 .28rem 0;
        color: #77ded8;
        font-size: .69rem;
        font-weight: 800;
        letter-spacing: .16em;
        text-transform: uppercase;
    }

    .app-title {
        margin: 0;
        color: #f8fafc;
        font-size: clamp(1.45rem, 3vw, 2rem);
        font-weight: 800;
        letter-spacing: -.045em;
        line-height: 1.12;
    }

    .app-subtitle {
        margin: .38rem 0 0 0;
        color: #b6c8d8;
        font-size: .92rem;
    }

    .header-pill {
        flex: 0 0 auto;
        padding: .55rem .85rem;
        border: 1px solid rgba(110, 231, 216, .28);
        border-radius: 999px;
        color: #a7f3e8;
        background: rgba(45, 212, 191, .09);
        font-size: .72rem;
        font-weight: 750;
        letter-spacing: .08em;
        text-transform: uppercase;
    }

    .section-heading {
        margin: .3rem 0 .8rem 0;
    }

    .section-title {
        margin: 0;
        color: var(--text-color);
        font-size: 1.13rem;
        font-weight: 780;
        letter-spacing: -.025em;
    }

    .section-caption {
        margin: .28rem 0 0 0;
        color: var(--text-color);
        opacity: .62;
        font-size: .82rem;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid rgba(148, 163, 184, .23) !important;
        border-radius: 22px !important;
        background: rgba(15, 23, 42, .24);
        box-shadow: 0 12px 32px rgba(2, 8, 23, .08);
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input {
        min-height: 2.85rem;
        border-radius: 12px;
    }

    [data-testid="stTextInput"] label,
    [data-testid="stNumberInput"] label {
        font-size: .82rem;
        font-weight: 650;
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] button {
        min-height: 3rem;
        border: 0;
        border-radius: 13px;
        color: #062b38;
        background: linear-gradient(105deg, #6ee7d8, #38bdf8);
        font-weight: 800;
        box-shadow: 0 8px 20px rgba(56, 189, 248, .16);
        transition: transform .15s ease, box-shadow .15s ease;
    }

    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        color: #062b38;
        border: 0;
        transform: translateY(-1px);
        box-shadow: 0 12px 25px rgba(56, 189, 248, .24);
    }

    .route-map-caption {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: .75rem;
        margin: .4rem 0 .65rem 0;
        color: var(--text-color);
        opacity: .68;
        font-size: .76rem;
    }

    .map-status {
        display: inline-flex;
        align-items: center;
        gap: .4rem;
        padding: .32rem .62rem;
        border-radius: 999px;
        background: rgba(45, 212, 191, .10);
        color: #5eead4;
        font-size: .7rem;
        font-weight: 750;
    }

    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: .7rem;
        margin-top: .9rem;
    }

    .metric-card {
        min-width: 0;
        padding: .95rem 1rem .9rem 1rem;
        border: 1px solid rgba(148, 163, 184, .22);
        border-radius: 17px;
        background: rgba(15, 23, 42, .36);
        box-shadow: 0 8px 22px rgba(2, 8, 23, .07);
    }

    .metric-card--fare {
        border-color: rgba(45, 212, 191, .30);
        background: linear-gradient(145deg, rgba(13, 74, 82, .88), rgba(10, 47, 66, .94));
        box-shadow: 0 10px 26px rgba(13, 148, 136, .13);
    }

    .metric-top {
        display: flex;
        align-items: center;
        gap: .42rem;
        margin-bottom: .72rem;
    }

    .metric-icon {
        display: inline-grid;
        place-items: center;
        width: 27px;
        height: 27px;
        border-radius: 9px;
        color: #8be9df;
        background: rgba(45, 212, 191, .12);
        font-size: .9rem;
    }

    .metric-label {
        overflow: hidden;
        color: #a9bdcd;
        font-size: .69rem;
        font-weight: 750;
        letter-spacing: .07em;
        text-overflow: ellipsis;
        text-transform: uppercase;
        white-space: nowrap;
    }

    .metric-value {
        overflow-wrap: anywhere;
        color: #f8fafc;
        font-size: clamp(1.03rem, 2vw, 1.48rem);
        font-weight: 820;
        letter-spacing: -.045em;
        line-height: 1.15;
    }

    .metric-card--fare .metric-value {
        color: #8ff3df;
        font-size: clamp(1.05rem, 2.1vw, 1.55rem);
    }

    .metric-detail {
        margin-top: .38rem;
        color: #91a8ba;
        font-size: .72rem;
        line-height: 1.35;
    }

    .result-note {
        margin: .75rem .1rem 0 .1rem;
        color: var(--text-color);
        opacity: .60;
        font-size: .74rem;
    }

    .empty-state {
        display: flex;
        align-items: center;
        gap: .8rem;
        margin-top: .85rem;
        padding: .85rem 1rem;
        border: 1px dashed rgba(148, 163, 184, .28);
        border-radius: 15px;
        color: var(--text-color);
        opacity: .74;
        font-size: .8rem;
    }

    [data-testid="stIFrame"] {
        border-radius: 17px;
        overflow: hidden;
    }

    @media (max-width: 760px) {
        .block-container {
            padding-top: 1rem;
        }

        .app-header {
            align-items: flex-start;
            padding: 1rem;
        }

        .header-pill {
            display: none;
        }

        .metrics-grid {
            grid-template-columns: 1fr;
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
    # The app can still render without a configured route-service key.
    ors_client = None

api_url = os.getenv("TAXI_API_URL", "http://127.0.0.1:8000/predict")


st.markdown(
    """
    <div class="app-header">
      <div class="brand-lockup">
        <div class="brand-icon">🚕</div>
        <div>
          <p class="eyebrow">Smart mobility · Fare estimator</p>
          <h1 class="app-title">Your ride, made simple.</h1>
          <p class="app-subtitle">Plan your route and get an instant fare estimate.</p>
        </div>
      </div>
      <div class="header-pill">Route-powered estimate</div>
    </div>
    """,
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([0.88, 1.12], gap="large")

with left_col:
    st.markdown(
        """
        <div class="section-heading">
          <p class="section-title">Plan your ride</p>
          <p class="section-caption">Enter your pickup, destination and fare settings.</p>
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
                '<p class="section-caption">Fare preferences</p>',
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
                "🚕  Estimate my fare",
                type="primary",
                use_container_width=True,
            )

        st.caption("Your route is calculated using OpenRouteService.")

    if not ors_client:
        st.info(
            "To calculate routes, add your OpenRouteService key to "
            ".streamlit/secrets.toml as ORS_API_KEY."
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
                    raise ValueError("We couldn't find the pickup location. Check the address and try again.")

                end_geocode = ors_client.pelias_search(
                    text=end_address.strip(),
                    size=1,
                )
                end_features = end_geocode.get("features", [])
                if not end_features:
                    raise ValueError("We couldn't find the destination. Check the address and try again.")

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
                    opacity=0.9,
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
                "error": "Something went wrong while building your estimate. Check the addresses and service configuration, then try again."
            }
            st.session_state.folium_map = None


with right_col:
    st.markdown(
        """
        <div class="section-heading">
          <p class="section-title">Your route</p>
          <p class="section-caption">A clear view of your journey and estimated fare.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    result = st.session_state.prediction_result
    if st.session_state.folium_map is not None:
        st.markdown(
            '<div class="route-map-caption"><span>ROUTE PREVIEW</span>'
            '<span class="map-status">● Route ready</span></div>',
            unsafe_allow_html=True,
        )
        st_folium(
            st.session_state.folium_map,
            width=680,
            height=340,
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
            '<div class="route-map-caption"><span>STOCKHOLM AREA</span>'
            '<span>Map preview</span></div>',
            unsafe_allow_html=True,
        )
        st_folium(
            initial_map,
            width=680,
            height=340,
            key="taxi_route_map_placeholder",
            returned_objects=[],
        )

    if result and "error" in result:
        st.error(result["error"])

    if result and "price" in result:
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
                    "Model-based estimate",
                    "✦",
                    featured=True,
                ),
            ]
        )
        st.markdown(
            f'<div class="metrics-grid">{cards}</div>'
            '<p class="result-note">The fare is an estimate. Actual prices may vary with traffic, waiting time and provider pricing.</p>',
            unsafe_allow_html=True,
        )
    else:
        cards = "".join(
            [
                metric_card("Distance", "—", "Shown after route calculation", "↗"),
                metric_card("Travel time", "—", "Shown after route calculation", "◷"),
                metric_card("Estimated fare", "—", "Ready when you are", "✦", featured=True),
            ]
        )
        st.markdown(
            f'<div class="metrics-grid">{cards}</div>'
            '<div class="empty-state"><span>✦</span><span>Enter your trip details and select <strong>Estimate my fare</strong> to see your journey summary.</span></div>',
            unsafe_allow_html=True,
        )
