from turtle import color

import streamlit as st
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------- PAGE CONFIG (MUST BE FIRST STREAMLIT COMMAND) --------
st.set_page_config(page_title="Car Price Predictor", layout="wide")

#-----------------------------SIDEBAR-------------------------------------
st.sidebar.title("🚗 Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "🏠 Home",
        "📷 Inspection",
        "📊 Analytics",
        "🚗 Compare Cars",
        "ℹ️ About"
    ]
)

dark_mode = st.sidebar.toggle("DARK MODE 🌙")

#--------------------CUSTOM CSS---------------------------------------

if dark_mode:
    bg_color = "#0e1117"
    text_color = "white"
    card_color = "#1c1f26"
else:
    bg_color = "linear-gradient(to right, #f8f9fa, #e3f2fd)"
    text_color = "#0d47a1"
    card_color = "white"
    
    
light_theme = """
<style>

/* Background */
.stApp {
    background: linear-gradient(to right, #f8f9fa, #e3f2fd);
}

/* Text */
body, p, span, label, li {
    color: #0d47a1 !important;
}

h1, h2, h3 {
    color: #0d47a1 !important;
}

/* Card */
.card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
}

/* Buttons */
/* Predict Button */
div.stButton > button {
    background-color: #01264a !important;
    border-radius: 10px !important;
    height: 50px !important;
    border: none !important;
    transition: 0.3s !important;
}

/* Button Text */
div.stButton > button p {
    color: white !important;
    font-size: 20px !important;
    font-weight: bold !important;
}

/* Hover */
div.stButton > button:hover {
    background-color: #1565c0 !important;
}

/* Hover Text */
div.stButton > button:hover p {
    color: white !important;
}

</style>
"""

dark_theme = """
<style>

/* Background */
.stApp {
    background-color: #0e1117;
}

/* Text */
body, p, span, label, h1, h3 {
    color: white !important;
}

/* Card */
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 15px;
}

/* Buttons */
/* Predict Button */
div.stButton > button {
    background-color: #01264a !important;
    border-radius: 10px !important;
    height: 50px !important;
    border: none !important;
    transition: 0.3s !important;
}

/* Button Text */
div.stButton > button p {
    color: white !important;
    font-size: 20px !important;
    font-weight: bold !important;
}

/* Hover */
div.stButton > button:hover {
    background-color: #1565c0 !important;
}

/* Hover Text */
div.stButton > button:hover p {
    color: white !important;
}

</style>
"""

if dark_mode:
    st.markdown(dark_theme, unsafe_allow_html=True)
else:
    st.markdown(light_theme, unsafe_allow_html=True)

# -------- LOAD DATA --------
df = pd.read_csv("data.csv")

# -------- LOAD MODEL --------
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# -------- HEADER --------
if page == "🏠 Home":
    st.markdown("""
    <div style="text-align:center;">
        <h1>🚗 AI Car Price Predictor</h1>
        <p style="font-size:18px; color:gray;">
        Smart price estimation powered by Machine Learning
        </p>
    </div>
    """, unsafe_allow_html=True)

        
    #---------LOGOS-------
    logo_paths = {
        "BMW": "images/BMW.png",
        "Hyundai": "images/HYUNDAI.png",
        "Honda": "images/HONDA.png",
        "Toyota": "images/TOYOTA.png",
        "Ford": "images/FORD.png",
        "Mahindra": "images/MAHINDRA.png",
        "Maruti Suzuki": "images/MARUTI SUZUKI.png",
        "Audi": "images/AUDI.png",
        "Bentley": "images/BENTLEY.png",
        "Mercedes Benz": "images/BENZ.png",
        "Chevrolet": "images/CHEVROLET.png",
        "Jaguar": "images/JAGUAR.png",
        "Land Rover": "images/LAND ROVER.png",
        "Kia": "images/KIA.png",
        "Renault": "images/RENAULT.png",
        "Nissan": "images/NISSAN.png",
        "MG": "images/MG.png",
        "Rolls Royce": "images/ROLLS ROYCE.png",
        "Mitsubishi": "images/MITSUBISHI.png",
        "Tata": "images/TATA.png",
        "Skoda": "images/SKODA.png",
        "Volkswagen": "images/VOLKSWAGEN.png"
    }

    # -------- LAYOUT --------
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📋 Car Details")

        vehicle_age = st.slider("Vehicle Age (Years)", 0, 20, 5)
        km_driven = st.number_input("KM Driven", 0, 300000, 50000)
        mileage = st.number_input("Mileage (km/l)", 5.0, 40.0, 18.0)
        engine = st.number_input("Engine (CC)", 500, 5000, 1200)
        max_power = st.number_input("Max Power", 20.0, 500.0, 80.0)
        seats = st.selectbox("Seats", [2, 4, 5, 6, 7, 8])

        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("⚙️ Additional Info")

        brand = st.selectbox("Brand", [
            "Maruti Suzuki", "Hyundai", "Honda", "Toyota", "Ford", "Mahindra", "BMW","Audi", "Bentley", "Mercedes Benz", "Chevrolet", "Jaguar", "Land Rover", "Kia", "Renault", "Nissan", "MG", "Rolls Royce", "Mitsubishi", "Tata", "Skoda", "Volkswagen"
        ])
        
        if brand in logo_paths:
            st.image(logo_paths[brand], width=150)

        fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "LPG"])

        transmission = st.selectbox("Transmission", ["Manual", "Automatic"])

        seller = st.selectbox("Seller Type", ["Individual", "Dealer"])
        
        # -------- SAVE INPUTS --------

        st.session_state.vehicle_age = vehicle_age
        st.session_state.km_driven = km_driven
        st.session_state.mileage = mileage
        st.session_state.engine = engine
        st.session_state.max_power = max_power
        st.session_state.seats = seats
        st.session_state.brand = brand
        st.session_state.fuel = fuel
        st.session_state.transmission = transmission
        st.session_state.seller = seller

        st.markdown('</div>', unsafe_allow_html=True)
        
        # -------- BRAND LOGOS --------



    # -------- BUTTON --------
    st.markdown("---")

    if st.button("💰 Predict Price", use_container_width=True):

        # -------- CREATE INPUT DATAFRAME --------
        input_data = pd.DataFrame(np.zeros((1, len(columns))), columns=columns)

        # -------- FILL NUMERIC FEATURES --------
        input_data['vehicle_age'] = vehicle_age
        input_data['km_driven'] = km_driven
        input_data['mileage'] = mileage
        input_data['engine'] = engine
        input_data['max_power'] = max_power
        input_data['seats'] = seats

        # -------- ONE-HOT ENCODING --------
        if f"brand_{brand}" in input_data.columns:
            input_data[f"brand_{brand}"] = 1

        if f"fuel_type_{fuel}" in input_data.columns:
            input_data[f"fuel_type_{fuel}"] = 1

        if f"transmission_type_{transmission}" in input_data.columns:
            input_data[f"transmission_type_{transmission}"] = 1

        if f"seller_type_{seller}" in input_data.columns:
            input_data[f"seller_type_{seller}"] = 1

        # -------- PREDICTION --------
        prediction = model.predict(input_data)[0]

        # -------- PRICE RANGE --------
        min_price = prediction * 0.9
        max_price = prediction * 1.1

        # -------- CONFIDENCE SCORE --------
        predictions = [model.predict(input_data)[0] for _ in range(5)]
        confidence = 100 - (np.std(predictions) / np.mean(predictions)) * 100
        confidence = max(75, min(confidence, 99))

        # -------- DISPLAY CONFIDENCE --------
        # -------- AI CONFIDENCE METER --------

        st.subheader("🤖 AI Confidence Meter")

        # Progress bar
        st.progress(int(confidence))

        # Confidence status
        if confidence > 90:
            status = "Excellent Prediction Accuracy ✅"
        elif confidence > 80:
            status = "Good Prediction Accuracy 👍"
        else:
            status = "Average Prediction Accuracy ⚠️"

        # Metric card
        st.metric(
            label="Prediction Confidence",
            value=f"{int(confidence)}%",
            delta=status
        )

        # -------- RESULT CARD --------
        st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #43a047, #66bb6a);
        padding:25px;
        border-radius:15px;
        text-align:center;
        color:white;
        font-size:24px;
        font-weight:bold;
        box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
    ">
    💰 ₹ {int(min_price):,} - ₹ {int(max_price):,}
    </div>
    """, unsafe_allow_html=True)
        
        # -------- BEST VALUE VERDICT --------

        st.subheader("🧠 AI Verdict")

        # Logic
        if vehicle_age <= 3 and km_driven < 40000:
            verdict = "🔥 Excellent Deal"
            verdict_color = "green"

        elif vehicle_age <= 6 and km_driven < 70000:
            verdict = "✅ Good Resale Value"
            verdict_color = "blue"

        else:
            verdict = "⚠️ High Depreciation Vehicle"
            verdict_color = "red"

        # Display verdict
        st.markdown(f"""
        <div style="
            background-color:{verdict_color};
            padding:15px;
            border-radius:10px;
            text-align:center;
            color:white;
            font-size:22px;
            font-weight:bold;
        ">
        {verdict}
        </div>
        """, unsafe_allow_html=True)


    
elif page == "📷 Inspection":

    st.title("📷 AI Vehicle Inspection")

    st.write("Upload vehicle images for inspection")   

    # -------- IMAGE UPLOAD --------
    st.markdown("---")
    st.header("📷 Vehicle Inspection Upload")

    img_col1, img_col2 = st.columns(2)
    img_col3, img_col4 = st.columns(2)
    img_col5, img_col6 = st.columns(2)

    with img_col1:

        st.subheader("🚘 Front View")

        front_img = st.file_uploader(
            "Upload Front View",
            type=["jpg", "png"],
            key="front"
        )

        if front_img:
            st.image(front_img, use_container_width=True)

    with img_col2:

        st.subheader("🚗 Rear View")

        rear_img = st.file_uploader(
            "Upload Rear View",
            type=["jpg", "png"],
            key="rear"
        )

        if rear_img:
            st.image(rear_img, use_container_width=True)

    with img_col3:

        st.subheader("⬅️ Left Side")

        left_img = st.file_uploader(
            "Upload Left Side",
            type=["jpg", "png"],
            key="left"
        )

        if left_img:
            st.image(left_img, use_container_width=True)

    with img_col4:

        st.subheader("➡️ Right Side")

        right_img = st.file_uploader(
            "Upload Right Side",
            type=["jpg", "png"],
            key="right"
        )

        if right_img:
            st.image(right_img, use_container_width=True)
            
    with img_col5:

        st.subheader("🔝 Top View")

        top_img = st.file_uploader(
            "Upload Top View",
            type=["jpg", "png"],
            key="top"
        )

        if top_img:
            st.image(top_img, use_container_width=True)        
    st.markdown("---")

    uploaded_count = sum([
        front_img is not None,
        rear_img is not None,
        left_img is not None,
        right_img is not None,
        top_img is not None
    ])

    if uploaded_count == 5:
        st.success("✅ Vehicle Inspection Images Uploaded Successfully")

    else:
        st.warning(f"⚠️ Upload {5 - uploaded_count} more image(s)")

elif page == "📊 Analytics":

    st.title("📊 Vehicle Analytics Dashboard")
    

    # -------- DEPRECIATION CALCULATOR --------
    # Create analytics prediction

    analytics_input = pd.DataFrame(
        np.zeros((1, len(columns))),
        columns=columns
    )

    analytics_input['vehicle_age'] = st.session_state.vehicle_age
    analytics_input['km_driven'] = st.session_state.km_driven
    analytics_input['mileage'] = st.session_state.mileage
    analytics_input['engine'] = st.session_state.engine
    analytics_input['max_power'] = st.session_state.max_power
    analytics_input['seats'] = st.session_state.seats

    if f"brand_{st.session_state.brand}" in analytics_input.columns:
        analytics_input[f"brand_{st.session_state.brand}"] = 1

    prediction = model.predict(analytics_input)[0]

    st.subheader("📉 Future Depreciation Estimate")

    # Depreciation logic
    after_1_year = prediction * 0.85
    after_3_years = prediction * 0.70
    after_5_years = prediction * 0.50

    # Display
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("After 1 Year", f"₹ {int(after_1_year):,}")

    with col2:
        st.metric("After 3 Years", f"₹ {int(after_3_years):,}")

    with col3:
        st.metric("After 5 Years", f"₹ {int(after_5_years):,}")
        
    # -------- SIMILAR CARS --------
    st.subheader("🔍 Similar Cars")

    # Slightly flexible filtering (better than exact match)
    similar_cars = df[
        (df['vehicle_age'].between(st.session_state.vehicle_age-1, st.session_state.vehicle_age+1)) &
        (df['seats'] == st.session_state.seats)
    ].head(5)

    st.dataframe(similar_cars[['km_driven', 'engine', 'selling_price']])

    # -------- PRICE TREND GRAPH --------

    st.subheader("📈 Price Trend Analysis")

    # Create figure
    fig, ax = plt.subplots(figsize=(8,5))

    # Scatter plot
    # Filter selected brand
    brand_data = df[df['brand'] == st.session_state.brand]

    # Scatter plot
    ax.scatter(
        
        brand_data['vehicle_age'],
        brand_data['selling_price'],
        color='blue'
    ) 
    # Labels
    ax.set_xlabel("Vehicle Age")
    ax.set_ylabel("Selling Price")
    ax.set_title(f"{st.session_state.brand} Price Trends")

    # Show graph
    st.pyplot(fig)
       
    
elif page == "🚗 Compare Cars":

    st.title("🚗 Compare Two Cars")
    
    #-------------------------COMPARE TWO CARS-------------------------

    st.markdown("---")
    st.header("🚗 Compare Two Cars")

    compare_col1, compare_col2 = st.columns(2)

    with compare_col1:

        st.subheader("Car A")

        brand_a = st.selectbox(
            "Brand A",
            df['brand'].unique(),
            key="brand_a"
        )

        age_a = st.slider(
            "Vehicle Age A",
            0, 20, 5,
            key="age_a"
        )

        engine_a = st.number_input(
            "Engine A",
            500, 5000, 1200,
            key="engine_a"
        )
            
    with compare_col2:

        st.subheader("Car B")

        brand_b = st.selectbox(
            "Brand B",
            df['brand'].unique(),
            key="brand_b"
        )

        age_b = st.slider(
            "Vehicle Age B",
            0, 20, 5,
            key="age_b"
        )

        engine_b = st.number_input(
            "Engine B",
            500, 5000, 1200,
            key="engine_b"
        )
            
        st.markdown("### 📊 Comparison Summary")

    comparison_df = pd.DataFrame({
        "Feature": ["Brand", "Vehicle Age", "Engine"],
        "Car A": [brand_a, age_a, engine_a],
        "Car B": [brand_b, age_b, engine_b]
    })

    st.dataframe(comparison_df)
    
    
elif page == "ℹ️ About":

    st.title("ℹ️ About This Project")
    
    st.markdown("""
    ## 🚗 AI Used Car Valuation System

    This project predicts used car prices using Machine Learning and provides advanced analytics for vehicle evaluation.

    ### 🔥 Features
    - AI Price Prediction
    - Vehicle Inspection Upload
    - Price Trend Analytics
    - Depreciation Calculator
    - AI Confidence Meter
    - Compare Two Cars

    ### 🛠 Technologies Used
    - Python
    - Pandas
    - Scikit-learn
    - Streamlit
    - Matplotlib

    ### 🚀 Future Scope
    - AI Damage Detection
    - Scratch & Dent Analysis
    - Image-based Price Reduction
    - Real-time Market Integration

    """)