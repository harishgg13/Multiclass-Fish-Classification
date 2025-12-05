# 🐟 Multiclass Fish Classification

A deep learning project focused on classifying fish images into multiple categories using convolutional neural networks (CNNs) and transfer learning models.

---

## 📌 Project Overview  

This project builds an image classification model capable of identifying different fish species from images. It uses deep learning workflows including data preprocessing, augmentation, model training, evaluation, and deployment through a simple prediction app.

---

## 🚀 Features  

✔️ Image preprocessing and augmentation  
✔️ Custom CNN and pretrained models (ResNet-50 tested)  
✔️ High model accuracy with better performance on imbalanced data  
✔️ Visualization of accuracy, loss, and confusion matrices  
✔️ Prediction interface using `app.py`

---

## 📂 Repository Structure  


├── app.py # Prediction app

├── HTML_CSS.py # UI styling script (if applicable)

├── performance.py # Model evaluation and metrics visualization

├── About.py # Project information script

├── resnet.ipynb # Model training notebook using ResNet


## 📦 Installation & Requirements  

### 1️⃣ Clone Repository  
```bash
git clone https://github.com/harishgg13/Multiclass-Fish-Classification.git
cd Multiclass-Fish-Classification

pip install -r requirements.txt

Required Libraries:
- PyTorch / TensorFlow  
- NumPy  
- Pandas  
- Matplotlib  
- Pillow / OpenCV  

---

## 🧠 Model Training

Run the training notebook:

jupyter notebook resnet.ipynb

Adjustable Parameters:
- Learning Rate  
- Optimizer  
- Epochs  
- Batch Size  
- Data Augmentation  

---

## 📊 Evaluation

Use `performance.py` to generate:
- Accuracy and Loss Curves  
- Confusion Matrix  
- Class-wise Metrics  

---

## 🔍 Prediction

After training, run:

python app.py

Upload an image to receive model predictions.

---

## 📁 Dataset Format

data/  
   ├── Class_1/  
   ├── Class_2/  
   ├── Class_3/  
   └── ...

Each folder must contain images belonging to that class.

---

## 👤 Author

Name : GG Harish  
GitHub: https://github.com/harishgg13
Gmail: harishgg03@gmail.com
