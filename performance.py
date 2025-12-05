import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, accuracy_score

# ------------------------------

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

# ------------------------------

st.title("🐟 Fish Classification Model Performance")
st.write("This page shows the confusion matrix, accuracy, and other metrics for the ResNet50 model.")

# ------------------------------
# Confusion Matrix Data
# ------------------------------
cm = np.array([
    [519, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [7, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 294, 0, 4, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 288, 1, 0, 12, 4, 0, 0, 0],
    [0, 0, 0, 0, 286, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 291, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 0, 271, 0, 0, 0, 0],
    [0, 0, 0, 6, 1, 0, 0, 318, 0, 0, 2],
    [0, 0, 0, 0, 1, 0, 0, 0, 286, 2, 0],
    [0, 0, 0, 0, 3, 6, 0, 1, 2, 281, 0],
    [0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 288]
])

class_names = [
    "Animal Fish",
    "Animal Fish Bass",
    "Black Sea Sprat",
    "Gilt Head Bream",
    "Hourse Mackerel",
    "Red Mullet",
    "Red Sea Bream",
    "Sea Bass",
    "Shrimp",
    "Striped Red Mullet",
    "Trout"
]

# ------------------------------
# Confusion Matrix Heatmap
# ------------------------------
st.subheader("Confusion Matrix")
plt.figure(figsize=(12, 10))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=class_names, yticklabels=class_names)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.title("Confusion Matrix")
st.pyplot(plt.gcf())
plt.clf()

# ------------------------------
# Calculate Metrics
# ------------------------------
# Flatten confusion matrix to generate y_true and y_pred
y_true = []
y_pred = []
for i in range(len(cm)):
    for j in range(len(cm)):
        y_true.extend([i]*cm[i][j])
        y_pred.extend([j]*cm[i][j])

accuracy = accuracy_score(y_true, y_pred)
report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True)
report_df = pd.DataFrame(report).transpose()

st.subheader("Accuracy")
st.write(f"**Overall Accuracy:** {accuracy*100:.2f}%")

st.subheader("Detailed Metrics (Precision, Recall, F1-Score)")
st.dataframe(report_df)

# ------------------------------
# Optional: Top Misclassified Classes
# ------------------------------
st.subheader("Top Misclassified Classes")
misclassified = cm.copy()
np.fill_diagonal(misclassified, 0)  # ignore correct predictions
misclassified_sum = misclassified.sum(axis=1)
misclassified_df = pd.DataFrame({
    "Class": class_names,
    "Misclassified Count": misclassified_sum
}).sort_values(by="Misclassified Count", ascending=False)

plt.figure(figsize=(10,6))
sns.barplot(x="Misclassified Count", y="Class", data=misclassified_df, palette="Reds_r")
plt.title("Top Misclassified Classes")
st.pyplot(plt.gcf())
plt.clf()

page1_footer()