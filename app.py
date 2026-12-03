from inspect import CORO_SUSPENDED
import os
import matplotlib.pyplot as plt
import streamlit as st
from location import get_location
import shutil
from classifier import detect_crop
from market import get_market_price
from answer import generate_answer
from history import save_chat, load_chat
from translator import get_languages
from disease import detect_disease
from weather import get_weather
from recommendation import farming_advice
from fertilizer import recommend_fertilizer
from soil import analyze_soil
from yield_prediction import predict_yield
from voice import speech_to_text
from speaker import speak
from report import create_report
from database import init_db, save_record, load_records
from PIL import Image
import tempfile
from schemes import get_schemes 
from pest import pest_solution
from analytics import crop_statistics
from farmer_profile import save_profile, load_profile
from irrigation import irrigation_advice
from price_trend import get_price_history
from admin import check_login
# -------------------------------------------------
# Page Config
# -------------------------------------------------

st.set_page_config(
    page_title="🌾 Farmer AI",
    page_icon="🌾",
    layout="wide"
)

# -------------------------------------------------
# CSS
# -------------------------------------------------

def load_css():

    if os.path.exists("style.css"):

        with open("style.css") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()
# Theme
if "theme" not in st.session_state:
    st.session_state.theme = False
# -------------------------------------------------
# Session State
# -------------------------------------------------

defaults = {

    "answer": "",
    "crop": "--",
    "disease": "--",
    "weather": None

}

for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value
# Initialize Database
init_db()
# -------------------------------------------------
# Sidebar
# -------------------------------------------------

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/farm.png",
        width=80
    )

    st.title("Farmer AI")

    st.success("Offline Advisory Assistant")

    st.markdown("---")

    st.subheader("✨ Features")

    st.write("🌱 Crop Detection")

    st.write("🦠 Disease Detection")

    st.write("🌦 Weather Forecast")

    st.write("🌿 Fertilizer Recommendation")

    st.write("🎤 Voice Input")

    st.write("🔊 Voice Output")

    st.write("📜 Chat History")

    st.write("📄 PDF Report")

    st.markdown("---")

    st.info("🎓 Final Year B.Tech Project")
theme = st.toggle("🌙 Dark Mode")
st.session_state.theme = theme
# -------------------------------------------------
if st.session_state.theme:

    st.markdown("""
    <style>

    .stApp{

        background:#111827;

        color:white;

    }

    </style>

    """,unsafe_allow_html=True)
# Header
# -------------------------------------------------

st.markdown("""
<h1 style='text-align:center;color:#2E8B57;'>
🌾 Offline Farmer Advisory Assistant
</h1>
""", unsafe_allow_html=True)

st.caption("AI Based Smart Agriculture System")

st.divider()
if st.session_state.theme:

    st.success("🌙 Dark Mode Enabled")

else:

    st.info("☀️ Light Mode Enabled")
# -------------------------------------------------
# Live Dashboard
# -------------------------------------------------

st.markdown("## 📊 Live Dashboard")

col1, col2, col3, col4 = st.columns(4)

temperature = "--"
humidity = "--"

if st.session_state.weather:

    temperature = f"{st.session_state.weather['temperature']} °C"
    humidity = f"{st.session_state.weather['humidity']} %"

with col1:
    st.metric(
        label="🌱 Crop",
        value=st.session_state.crop
    )

with col2:
    st.metric(
        label="🦠 Disease",
        value=st.session_state.disease
    )

with col3:
    st.metric(
        label="🌡 Temperature",
        value=temperature
    )

with col4:
    st.metric(
        label="💧 Humidity",
        value=humidity
    )

st.divider()

c1, c2 = st.columns(2)

with c1:

    st.success("""
🌾 Crop Advisory

✔ AI Powered

✔ Offline

✔ Fast Prediction
""")

with c2:

    st.info("""
📊 Features

✔ Weather

✔ Fertilizer

✔ Disease Detection
""")


# -------------------------------------------------
# Language Selection
# -------------------------------------------------

languages = get_languages()

selected_language = st.selectbox(
    "🌐 Select Language",
    [lang["language"] for lang in languages]
)
st.sidebar.markdown("---")
st.sidebar.subheader("📷 Camera")

camera_image = st.camera_input("Take a Crop Photo")
# -------------------------------------------------
# Voice Input
# -------------------------------------------------

voice_question = ""

if st.button("🎤 Speak"):

    with st.spinner("Listening..."):

        voice_question = speech_to_text()

# -------------------------------------------------
# User Inputs
# -------------------------------------------------
auto_city = get_location()

location = st.text_input(
    "📍 Enter Your City",
    value=auto_city if auto_city else ""
)



captured_file = None

if camera_image is not None:

    os.makedirs("uploads", exist_ok=True)

    saved_path = os.path.join("uploads", "camera_image.jpg")

    with open(saved_path, "wb") as f:
        f.write(camera_image.getbuffer())

    image = Image.open(saved_path)

    st.image(image, caption="Captured Image", use_container_width=True)

    captured_file = saved_path

    st.success("📷 Camera Image Saved")


uploaded_file = st.file_uploader(
    "📂 Upload Crop Image",
    type=["jpg", "jpeg", "png"]
)

image_path = None

if uploaded_file is not None:

    os.makedirs("uploads", exist_ok=True)

    saved_path = os.path.join("uploads", uploaded_file.name)

    with open(saved_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    image = Image.open(saved_path)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    image_path = saved_path

    st.success("✅ Image Uploaded Successfully")

elif captured_file:

    image_path = captured_file

st.divider()
# -------------------------------------------------
# Submit Button
# -------------------------------------------------

question = st.text_input(
    "❓ Ask a farming question",
    placeholder="Example: Which fertilizer is best for this crop?"
)

if st.button("🚀 Analyze Crop", key="analyze_btn"):

    progress = st.progress(0)

    if not image_path:
        st.error("Please upload or capture an image.")
        st.stop()

    crop = detect_crop(image_path)
    st.session_state.crop = crop
    progress.progress(20)

    weather = get_weather(location)
    if weather:
        st.session_state.weather = weather
    progress.progress(40)

    fertilizers = recommend_fertilizer(crop)
    progress.progress(60)

    answer = generate_answer(question)
    st.session_state.answer = answer
    progress.progress(80)

    save_chat(question, answer)
    save_record(question, answer, crop, st.session_state.disease)

    progress.progress(100)
    st.success("✅ Analysis Completed Successfully")
    st.balloons()

    # -----------------------------
    # Fertilizer
    # -----------------------------

  


    progress = st.progress(0)

    if not image_path:
        st.error("Please upload or capture an image.")
        st.stop()

    crop = detect_crop(image_path)
    st.session_state.crop = crop
    st.success(f"🌾 Detected Crop : {crop}")
    progress.progress(20)

    weather = get_weather(location)
    if weather:
        st.session_state.weather = weather
    progress.progress(40)

    fertilizers = recommend_fertilizer(crop)

    st.subheader("🌿 Recommended Fertilizers")
    if fertilizers:
        for fertilizer in fertilizers:
            st.success(fertilizer)
    else:
        st.warning("No fertilizer recommendation found.")

    progress.progress(60)

    with st.spinner("🤖 AI is Thinking..."):
        answer = generate_answer(question)

    st.session_state.answer = answer

    save_chat(question, answer)
    save_record(question, answer, crop, st.session_state.disease)

    progress.progress(100)
    st.success("✅ Analysis Completed Successfully")
    st.balloons()

st.divider()
st.header("🌱 Soil Analysis")

ph = st.slider("Soil pH", 3.0, 9.0, 6.5)
moisture = st.slider("Moisture (%)", 0, 100, 50)

if st.button("Analyze Soil", key="soil_btn"):
    result = analyze_soil(ph, moisture)
    st.success(result)
    

    ph = st.slider("Soil pH", 3.0, 9.0, 6.5)

    moisture = st.slider("Moisture (%)", 0, 100, 50)

    if st.button("Analyze Soil", key="soil_btn"):
        result = analyze_soil(ph, moisture)
        st.success(result)
    # -----------------------------
    # AI Answer
    # -----------------------------

    


# -------------------------------------------------
# AI Result
# -------------------------------------------------

if st.session_state.answer:

    st.divider()

    st.subheader("🤖 AI Recommendation")

    st.success(f"🌾 Detected Crop : {st.session_state.crop}")

    st.info(st.session_state.answer)
    st.warning("🤖 AI Recommendation Generated Successfully")
    # -----------------------------
    # Speak Answer
    # -----------------------------

    if st.button("🔊 Speak Answer"):

        with st.spinner("Generating Voice..."):

            success = speak(st.session_state.answer)

        if success:

            if os.path.exists("output.mp3"):

                with open("output.mp3", "rb") as audio:

                    st.audio(audio.read())

                st.success("Voice Generated Successfully")

            else:

                st.error("Audio File Not Found")

        else:

            st.error("Voice Generation Failed")

# -------------------------------------------------
# Disease Detection
# -------------------------------------------------

# -------------------------------------------------
# Disease Detection
# -------------------------------------------------

if image_path:

    st.divider()

    st.subheader("🦠 Disease Detection")

    st.image(image_path, caption="Crop Image", use_container_width=True)

    disease = detect_disease(image_path)

    st.session_state.disease = disease

    st.success(f"🦠 Detected Disease : {disease}")

    st.info("🦠 Disease Analysis Completed")
# -------------------------------------------------
# Chat History
# -------------------------------------------------

st.divider()

st.subheader("📜 Chat History")

history = load_chat()

if history:

    for item in reversed(history):

        with st.expander(f"❓ {item['question']}"):

            st.markdown("### 🤖 AI Answer")

            st.success(item["answer"])

else:

    st.info("No Chat History Found.") 
st.divider()

st.subheader("🗄 Database History")

records = load_records()

if records:

    for q, a, c, d in records:

        with st.expander(f"🌾 {c} | ❓ {q}"):

            st.write("🦠 Disease:", d)
            st.write("🤖 Answer:")

            st.success(a)

else:

    st.info("Database is empty.")
st.divider()
st.subheader("🌾 Crop Yield Prediction")

crop_name = st.text_input(
    "Crop Name",
    key="yield_crop"
)

area = st.number_input(
    "Land Area (Acres)",
    min_value=0.1,
    step=0.1,
    key="yield_area"
)

if st.button("Predict Yield", key="yield_btn"):

    result = predict_yield(crop_name, area)

    if result is None:
        st.error("Crop not available.")
    else:
        st.success(
            f"Estimated Yield : {result:.2f} Tons"
        )
st.divider()

st.subheader("🏛 Government Scheme Finder")

state = st.selectbox(
    "Select State",
    [
        "West Bengal",
        "Odisha",
        "Bihar",
        "Assam"
    ],
    key="scheme_state"
)

if st.button("Find Schemes", key="scheme_btn"):

    schemes = get_schemes(state)

    st.success("Available Schemes")

    for scheme in schemes:
        st.write("✅", scheme) 
st.divider()

st.subheader("🐛 Pest Treatment Advisor")

pest = st.selectbox(
    "Select Pest",
    [
        "Aphids",
        "Armyworm",
        "Whitefly"
    ],
    key="pest_select"
)

if st.button("Get Treatment", key="pest_btn"):

    result = pest_solution(pest)

    if result:

        st.success("Organic Treatment")
        st.write(result["organic"])

        st.success("Chemical Treatment")
        st.write(result["chemical"])

        st.info("Prevention")
        st.write(result["prevention"])
st.divider()

st.subheader("👨‍🌾 Farmer Profile")

profile = load_profile()

name = st.text_input(
    "Farmer Name",
    value=profile.get("name", ""),
    key="farmer_name"
)

mobile = st.text_input(
    "Mobile Number",
    value=profile.get("mobile", ""),
    key="farmer_mobile"
)

village = st.text_input(
    "Village",
    value=profile.get("village", ""),
    key="farmer_village"
)

district = st.text_input(
    "District",
    value=profile.get("district", ""),
    key="farmer_district"
)

farm_size = st.number_input(
    "Farm Size (Acres)",
    min_value=0.0,
    step=0.5,
    value=float(profile.get("farm_size", 0)),
    key="farm_size"
)

if st.button("💾 Save Profile", key="save_profile"):

    save_profile({
        "name": name,
        "mobile": mobile,
        "village": village,
        "district": district,
        "farm_size": farm_size
    })

    st.success("✅ Profile Saved Successfully") 
st.divider()

st.subheader("💧 Smart Irrigation Advisor")

soil_moisture = st.slider(
    "Soil Moisture (%)",
    0,
    100,
    50,
    key="irrigation_moisture"
)

temperature = st.number_input(
    "Temperature (°C)",
    min_value=0,
    max_value=60,
    value=30,
    key="irrigation_temp"
)

if st.button("Check Irrigation", key="irrigation_btn"):

    advice = irrigation_advice(
        soil_moisture,
        temperature
    )

    st.success(advice)  
st.divider()

st.subheader("📈 Crop Price Trend")

selected_crop = st.selectbox(
    "Select Crop",
    ["Rice", "Wheat", "Maize", "Potato", "Tomato"],
    key="trend_crop"
)

if st.button("Show Price Trend", key="trend_btn"):

    prices = get_price_history(selected_crop)

    if prices:

        fig, ax = plt.subplots(figsize=(7, 4))

        days = [
            "Day 1",
            "Day 2",
            "Day 3",
            "Day 4",
            "Day 5",
            "Day 6",
            "Day 7"
        ]

        ax.plot(days, prices, marker="o")

        ax.set_title(f"{selected_crop} Price Trend")
        ax.set_xlabel("Days")
        ax.set_ylabel("Price (₹/Quintal)")

        st.pyplot(fig)

        highest = max(prices)
        lowest = min(prices)
        latest = prices[-1]

        st.success(f"Latest Price : ₹{latest}")
        st.info(f"Highest Price : ₹{highest}")
        st.warning(f"Lowest Price : ₹{lowest}")

        if latest >= highest:
            st.success("📈 Good time to sell.")

        elif latest <= lowest:
            st.error("📉 Price is low. Consider waiting.")

        else:
            st.info("📊 Market price is stable.")           
# -------------------------------------------------
# PDF Report
st.success("📄 Generate and Download your report anytime.")
# -------------------------------------------------

st.divider()

st.subheader("📄 Farmer Report")

col1, col2 = st.columns(2)

with col1:

    if st.button("📄 Generate PDF Report"):

        pdf = create_report(
            st.session_state.crop,
            st.session_state.disease,
            st.session_state.weather,
            st.session_state.answer
        )

        st.success("✅ PDF Generated Successfully!")

        with open(pdf, "rb") as file:

            st.download_button(
                label="⬇ Download PDF",
                data=file,
                file_name="Farmer_Report.pdf",
                mime="application/pdf"
            )
            st.success("📄 Generate and Download your report anytime.")

with col2:

    st.info("""
📌 Report Includes

✅ Crop

✅ Disease

✅ Weather

✅ AI Recommendation
""")
st.divider()

st.subheader("📊 Crop Analytics Dashboard")

records = load_records()

stats = crop_statistics(records)

if stats:

    labels = list(stats.keys())
    values = list(stats.values())

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(labels, values)

    ax.set_xlabel("Crop")
    ax.set_ylabel("Count")
    ax.set_title("Detected Crops")

    st.pyplot(fig)

else:
    st.info("No analytics data available.")
st.divider()
st.subheader("🔐 Admin Login")

username = st.text_input("Username", key="admin_user")
password = st.text_input("Password", type="password", key="admin_pass")

if st.button("Login", key="admin_login"):
    if check_login(username, password):
        st.success("✅ Admin Login Successful")

        st.write("### Database Records")
        records = load_records()

        if records:
            st.dataframe(
                records,
                use_container_width=True
            )
        else:
            st.info("No records found.")
    else:
        st.error("Invalid Username or Password")
# -------------------------------------------------
# Project Statistics
# -------------------------------------------------

st.divider()

st.subheader("📊 Project Statistics")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Questions Asked", len(load_chat()))

with c2:
    st.metric("Current Crop", st.session_state.crop)

with c3:
    st.metric("Disease", st.session_state.disease)

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.divider()

st.markdown("""
---
<center>

## 🌾 Offline Farmer Advisory Assistant

### Final Year B.Tech Project

Developed Using

🤖 Artificial Intelligence

🌱 Agriculture

🦠 Disease Detection

🌦 Weather Analysis

🎤 Voice Assistant

📄 PDF Reporting

Made with ❤️ using Streamlit

</center>
""", unsafe_allow_html=True)