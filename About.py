import streamlit as st

# -----------------------------
# Page Title
# -----------------------------
st.title("🐟 About This Project")

# -----------------------------
# Background + Text Styling
# -----------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1500375592092-40eb2168fd21?w=1600");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-position: center;
        color: black !important;
    }

    h1, h2, h3, h4, h5, h6, p, li {
        color: black !important;
        text-shadow: 1px 1px 2px white;
        font-weight: 600;
    }

    .content-box {
        background: rgba(255, 255, 255, 0.75);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Content Box
# -----------------------------
st.markdown("""
<div class="content-box">

### 🎯 Project Overview  
The **Fish Species Classification System** is an intelligent deep-learning application designed to identify different fish species from images.  
It helps users quickly classify fish and provides scientific details such as habitat, size, diet, and more.

This project is particularly useful for:
- Marine researchers  
- Fisheries departments  
- Chefs, seafood industries  
- Machine learning learners  
- Anyone exploring computer vision applications  

---

### 🧠 Key Features  
- **Image Classification (ResNet50):**  
  Uses a fine-tuned ResNet-50 model trained on 11 fish species.

- **Top-3 Predictions:**  
  Displays the top three most probable fish species with confidence scores.

- **Scientific Information:**  
  Shows detailed metadata — scientific name, habitat, diet, and size.

- **Interactive UI:**  
  Built using Streamlit with a modern, ocean-themed interface.

- **Multi-Page Navigation:**  
  Includes Prediction Page and Model Performance Page (Confusion Matrix, Accuracy, etc.)

---

### 🧬 Technology Stack  

**Deep Learning:**  
- PyTorch  
- ResNet50 (pretrained on ImageNet)

**Frontend & Deployment:**  
- Streamlit  

**Data Processing:**  
- Pandas  
- NumPy  

**Visualization:**  
- Matplotlib  
- Seaborn  

**Supporting Components:**  
- Custom CSV dataset for fish metadata  
- Custom CSS for UI styling  

---

### ⚙️ How It Works  
1. Users upload a fish image.  
2. The model preprocesses the image (resize → tensor → normalization).  
3. The ResNet50 network predicts the class probabilities.  
4. The top predicted species is matched with your metadata CSV.  
5. Final result includes both **prediction + scientific description**.  

---

</div>
""", unsafe_allow_html=True)
