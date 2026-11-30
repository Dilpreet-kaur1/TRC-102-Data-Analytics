from pathlib import Path
import streamlit as st
import pandas as pd

from src.pipeline.Prediction_pipeline import CustomData, PredictPipeline
from src.components.Data_transformation import simplify_transmission

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "used_cars.csv"

st.set_page_config(page_title="Car Price Prediction", page_icon="🚗", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="st-"] {font-family: Inter, sans-serif;}
.stApp {background: linear-gradient(135deg,#0a0a1a 0%,#1a1a3e 45%,#0d1b2a 100%);}
.block-container {max-width: 900px; padding-top: 2rem;}
.hero {text-align:center; padding:1.4rem 0 1.5rem;}
.hero h1 {font-size:2.5rem;font-weight:800;background:linear-gradient(90deg,#f97316,#ef4444,#ec4899);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.hero p {color:#cbd5e1;}
.stSelectbox label,.stNumberInput label {color:#e2e8f0!important;font-weight:600!important;}
.stButton>button,.stFormSubmitButton>button {width:100%;border:0;border-radius:12px;padding:.8rem;background:linear-gradient(135deg,#f97316,#ef4444);color:white;font-weight:700;}
.result {text-align:center;background:rgba(249,115,22,.12);border:1px solid rgba(249,115,22,.35);border-radius:16px;padding:1.5rem;margin-top:1.2rem;}
.price {font-size:2.8rem;font-weight:800;color:#fb923c;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🚗 Car Price Prediction</h1><p>Estimate a used car’s value from its specifications</p></div>', unsafe_allow_html=True)

DEFAULT_BRANDS = [
    "Acura","Audi","BMW","Bentley","Buick","Cadillac","Chevrolet","Chrysler",
    "Dodge","FIAT","Ford","GMC","Genesis","Honda","Hyundai","INFINITI","Jaguar",
    "Jeep","Kia","Land Rover","Lexus","Lincoln","Maserati","Mazda","Mercedes-Benz",
    "MINI","Mitsubishi","Nissan","Porsche","RAM","Rivian","Subaru","Tesla",
    "Toyota","Volkswagen","Volvo"
]

@st.cache_data
def get_brand_options():
    if DATA_PATH.exists():
        try:
            df = pd.read_csv(DATA_PATH)
            if "brand" in df.columns:
                values = sorted(df["brand"].dropna().astype(str).unique().tolist())
                if values:
                    return values
        except (OSError, pd.errors.ParserError, UnicodeDecodeError):
            pass
    return DEFAULT_BRANDS

brands = get_brand_options()

with st.form("prediction_form"):
    st.subheader("🏎️ Vehicle Information")
    left, right = st.columns(2)
    with left:
        brand = st.selectbox("Brand", brands, index=brands.index("Toyota") if "Toyota" in brands else 0)
        model_year = st.number_input("📅 Model Year", min_value=1990, max_value=2026, value=2020, step=1)
        mileage = st.number_input("🛣️ Mileage (miles)", min_value=0, max_value=500000, value=30000, step=1000)
        fuel_type = st.selectbox("⛽ Fuel Type", ["Gasoline", "Diesel", "Hybrid", "E85 Flex Fuel", "Electric", "Unknown"])
    with right:
        hp = st.number_input("🐎 Horsepower (HP)", min_value=40, max_value=1500, value=250, step=10)
        transmission = st.selectbox("⚙️ Transmission", ["Automatic", "Manual", "Other"])
        accident = st.selectbox("💥 Accident History", ["None reported", "At least 1 accident or damage reported"])
        clean_title = st.selectbox("📋 Clean Title", ["Yes", "No"])
    submitted = st.form_submit_button("💰 Predict Car Price")

if submitted:
    try:
        user_data = CustomData(
            brand=brand,
            model_year=int(model_year),
            milage=float(mileage),
            fuel_type=fuel_type,
            hp=float(hp),
            transmission=simplify_transmission(transmission),
            accident=1 if accident.startswith("At least") else 0,
            clean_title=1 if clean_title == "Yes" else 0,
        )
        prediction = float(PredictPipeline().predict(user_data.get_data_as_data_frame())[0])
        if not pd.notna(prediction) or prediction <= 0:
            raise ValueError("The model returned an invalid price.")
        st.markdown(
            f'<div class="result"><div>Estimated Market Price</div>'
            f'<div class="price">${prediction:,.0f}</div>'
            f'<div>Model estimate — actual selling prices may vary.</div></div>',
            unsafe_allow_html=True,
        )
    except FileNotFoundError:
        st.error("The trained model is missing. First run: python -m src.pipeline.Training_pipeline")
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")

st.markdown("---")
st.caption("Built with Streamlit, Python and scikit-learn.")
