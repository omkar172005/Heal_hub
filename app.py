import streamlit as st

st.set_page_config(page_title="Heal Hub", page_icon="🌿", layout="wide")

# --- CSS: Professional High-Contrast UI ---
st.markdown("""
    <style>
    .main { background-color: #f4f7f6; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3.5em; background-color: #1b5e20; color: white; font-weight: bold; }
    .content-card { 
        background-color: #ffffff; 
        padding: 20px; 
        border-radius: 15px; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        color: #1b1b1b !important;
        margin-bottom: 20px;
    }
    .recipe-box { border-left: 10px solid #2e7d32; }
    .yoga-box { border-left: 10px solid #0277bd; }
    .header-text { color: #2e7d32; font-weight: bold; font-size: 20px; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌿 Heal Hub: Advanced Wellness Diagnostic")

# --- SIDEBAR INPUTS ---
with st.sidebar:
    st.header("👤 Profile")
    gender = st.radio("Gender", ["Male", "Female", "Other"])
    st.divider()
    st.header("⚖️ Physical Profile")
    u_weight = st.number_input("Weight (kg)", min_value=10, max_value=200, value=60)
    u_height = st.number_input("Height (cm)", min_value=50, max_value=250, value=165)
    skin = st.selectbox("Skin Type", ["Dry", "Oily", "Sensitive", "Combination"])
    hair = st.selectbox("Hair Condition", ["Oily scalp + Dry hair", "Dry scalp + Frizzy hair", "Fine hair"])
    digestion = st.selectbox("Digestion Quality", ["Irregular/Gassy", "Sharp/Quick", "Slow/Heavy"])

# --- LOGIC ENGINE ---
v, p, k = 0, 0, 0
if "Dry" in skin or "Frizzy" in hair or "Irregular" in digestion: v += 2
if "Oily" in skin or "Sharp" in digestion: p += 2
if "Slow" in digestion: k += 2
result = "Vata" if v >= p and v >= k else ("Pitta" if p >= v and p >= k else "Kapha")

# --- DATABASE ---
data = {
    "Vata": {
        "Issues": "Dry skin, anxiety, bloating, and joint stiffness.",
        "Remedy": "Warm oil massages and consistent sleep routines.",
        "Recipe": "<b>1. The Ginger:</b> Mince 1-inch fresh ginger. Sauté in ghee to release oils that stabilize irregular digestion.<br><b>2. The Base:</b> Add mung dal and rice. Cook until soft.<br><b>3. Serve:</b> Eat warm with turmeric.",
        "Yoga": "<b>Tadasana (Mountain Pose)</b> and <b>Vrikshasana (Tree Pose)</b> for grounding and stability."
    },
    "Pitta": {
        "Issues": "Acidity, skin rashes, and irritability.",
        "Remedy": "Cooling environments and avoiding spicy foods.",
        "Recipe": "<b>1. The Base:</b> Cook Basmati rice with coconut milk.<br><b>2. The Coolant:</b> Add crushed cardamom pods.<br><b>3. Finish:</b> Garnish with fresh cilantro.",
        "Yoga": "<b>Chandra Namaskar (Moon Salutation)</b> to release excess internal heat."
    },
    "Kapha": {
        "Issues": "Weight gain, lethargy, and congestion.",
        "Remedy": "Vigorous morning exercise and warming spices.",
        "Recipe": "<b>1. The Heat:</b> Boil red lentils with black pepper and cayenne pepper.<br><b>2. The Metabolism:</b> Add plenty of lemon and ginger.<br><b>3. Finish:</b> Add bitter greens.",
        "Yoga": "<b>Surya Namaskar (Sun Salutation)</b> at a fast pace to build heat."
    }
}

# --- GENERATE OUTPUT ---
if st.button("Generate My Health Report"):
    st.balloons()
    res = data[result]
    # Header and Profile Info
    st.markdown(f"## {gender} Analysis: **{result} Dominant**")
    
    # This creates a clean "ID Card" look for their stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write(f"**Height:** {u_height} cm")
    with col2:
        st.write(f"**Weight:** {u_weight} kg")
    with col3:
        st.write(f"**Type:** {result}")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        st.error(f"### 📉 Minor Health Issues\n{res['Issues']}")
        st.markdown(f"""
            <div class="content-card recipe-box">
                <div class="header-text">🍲 Recipe</div>
                {res['Recipe']}
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.warning(f"### 💊 Effective Remedy\n{res['Remedy']}")
        # FIXED YOGA BOX: No more visible <b> tags!
        st.markdown(f"""
            <div class="content-card yoga-box">
                <div class="header-text">🧘 Yoga Therapy</div>
                {res['Yoga']}
            </div>
            """, unsafe_allow_html=True)
        