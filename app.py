import streamlit as st
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
import torch.nn.functional as F
from HTML_CSS import page1_home,page1_footer

# -----------------------------
# Page configuration
# -----------------------------

if "page" not in st.session_state:
    st.session_state.page = "Fish Prediction"

if "page" in st.query_params:
    st.session_state.page = st.query_params["page"]

page1_home()


if st.session_state.page == "Fish Prediction":
    # -----------------------------
    st.set_page_config(
        page_title="🐟 Fish Classification (ResNet)",
        layout="centered"
    )

    # -----------------------------
    # Working background & text styling
    # -----------------------------
    st.markdown(
        """
        <style>
        /* Page background */
        .stApp {
            color: #000000;
        }
        /* Buttons */
        .stButton>button {
            background-color: #006064;
            color: white;
            font-weight: bold;
            height: 3em;
            width: 100%;
            border-radius: 10px;
        }
        /* File uploader box */
        .stFileUploader>div>div {
            background-color: #b2ebf2;
            padding: 1em;
            border-radius: 10px;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #004d40;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    # -----------------------------

    st.title("🐟 Fish Classification Using ResNet")
    st.write("Upload a fish image, and the model will predict the species.")

    # -----------------------------
    # Model Loading (cached)
    # -----------------------------
    @st.cache_resource
    def load_model():
        num_classes = 11
        model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V2)
        model.fc = nn.Linear(model.fc.in_features, num_classes)
        state_dict = torch.load("resnet50_model.pkl", map_location="cpu")
        model.load_state_dict(state_dict)
        model.eval()
        return model

    model = load_model()

    # -----------------------------
    # Class Names
    # -----------------------------
    CLASS_NAMES = [
        "Animal Fish",
        "Animal Fish Bass",
        "Fish Sea Food Black Sea Sprat",
        "Fish Sea Food Gilt Head Bream",
        "Fish Sea Food Hourse Mackerel",
        "Fish Sea Food Red Mullet",
        "Fish Sea Food Red Sea Bream",
        "Fish Sea Food Sea Bass",
        "Fish Sea Food Shrimp",
        "Fish Sea Food Striped Red Mullet",
        "Fish Sea Food Trout"
    ]

    # -----------------------------
    # Transform & prediction
    # -----------------------------
    test_tf = transforms.Compose([
        transforms.Resize((224,224)),
        transforms.ToTensor()
    ])

    def predict_topk(img, k=3):
        img_tensor = test_tf(img).unsqueeze(0)
        with torch.no_grad():
            outputs = model(img_tensor)
            probs = F.softmax(outputs, dim=1)
            top_probs, top_idxs = torch.topk(probs, k)
        top_probs = top_probs.squeeze().tolist()
        top_idxs = top_idxs.squeeze().tolist()
        if k == 1:
            return [(CLASS_NAMES[top_idxs], top_probs)]
        else:
            return [(CLASS_NAMES[idx], prob) for idx, prob in zip(top_idxs, top_probs)]

    # -----------------------------
    # Streamlit UI
    # -----------------------------
    uploaded_file = st.file_uploader("", type=["jpg","jpeg","png"])
    import pandas as pd
    df = pd.read_csv("fish_info.csv")

    if uploaded_file:
        img = Image.open(uploaded_file).convert("RGB")
        st.image(img, caption="Uploaded Image", width=300)

        if st.button("Predict"):
            with st.spinner("Predicting..."):
                top_preds = predict_topk(img, k=3)

            st.markdown("### 🎯 Top Predictions:")
            for name, prob in top_preds:
                st.write(f"**{name}** — {prob*100:.2f}% confidence")

            name, prob = top_preds[0]
            scientific_name=df["Scientific Name"][df["Fish Name"]==f"{name}"].item()
            habit=df["Habitat & Distribution"][df["Fish Name"]==f"{name}"].item()
            s_w=df["Average Size & Weight"][df["Fish Name"]==f"{name}"].item()
            d_b=df["Diet & Behavior"][df["Fish Name"]==f"{name}"].item()

            description = (
            f"**{name}** is scientifically known as **{scientific_name}**. "
            f"It is commonly found in **{habit}**. "
            f"The average size and weight is **{s_w}**, and it is **{d_b}**. "
            f"The model predicts this with **{prob*100:.2f}% confidence**."
        )
            st.markdown("### 🐟 About Fish:")
            st.write(description)

# -----------------------------

if st.session_state.page == "Model Performance":
    exec(open("performance.py").read())

if st.session_state.page == "About":
    exec(open("About.py").read())

# -----------------------------

page1_footer()