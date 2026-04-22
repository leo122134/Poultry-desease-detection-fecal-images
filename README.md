# Poultry-desease-detection-fecal-images
# 🐔 Poultry Disease Detection — MobileNetV2 Transfer Learning

> Deep learning model to classify poultry diseases from fecal images using MobileNetV2 transfer learning. Trained on Google Colab with a Kaggle dataset of 6,812 images across 4 disease categories.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/leo122134/Poultry-desease-detection-fecal-images/blob/main/fyp1.ipynb)
[![Kaggle Dataset](https://img.shields.io/badge/Dataset-Kaggle-blue)](https://www.kaggle.com/datasets/gauravduttakiit/poultry-diseases-detection)
[![Model](https://img.shields.io/badge/Model-MobileNetV2-orange)](https://keras.io/api/applications/mobilenet/)
[![Framework](https://img.shields.io/badge/Framework-TensorFlow%2FKeras-red)](https://www.tensorflow.org/)
[![Platform](https://img.shields.io/badge/Platform-Google%20Colab-yellow)](https://colab.research.google.com/)
[![Accuracy](https://img.shields.io/badge/Validation%20Accuracy-94%25-brightgreen)]()
[![License](https://img.shields.io/badge/License-MIT-lightgrey)]()

---

## 📌 Project Overview

Poultry diseases are a major cause of economic loss in the farming industry. This project builds an automated **image classification system** that detects diseases from poultry fecal images using **MobileNetV2 Transfer Learning**. The model achieves **~94% validation accuracy** across 4 categories, making it a reliable tool for early disease detection.

---

## 🦠 Disease Classes

| Label | Disease | Images |
|-------|---------|--------|
| `cocci` | Coccidiosis — parasitic intestinal disease | 2,103 |
| `healthy` | Healthy poultry | 2,057 |
| `ncd` | Newcastle Disease — viral infection | 376 |
| `salmo` | Salmonella — bacterial infection | 2,276 |
| | **Total** | **6,812** |

> ⚠️ Note: NCD class is significantly underrepresented (376 vs 2000+). This affects per-class recall for Newcastle Disease — addressed in Future Work.

---

## 📊 Results

### Training Performance (15 Epochs)

| Metric | Value |
|--------|-------|
| ✅ Final Training Accuracy | **~93%** |
| ✅ Final Validation Accuracy | **~94%** |
| 📉 Final Training Loss | **~0.18** |
| 📉 Final Validation Loss | **~0.17** |

### Accuracy & Loss Curves

- Training accuracy starts at ~80% and steadily climbs to ~93% by epoch 15
- Validation accuracy leads slightly, stabilizing around ~94%
- Both loss curves drop sharply in early epochs and converge near 0.17–0.18
- No significant overfitting observed — model generalizes well

### Confusion Matrix

| | cocci (pred) | healthy (pred) | ncd (pred) | salmo (pred) |
|---|---|---|---|---|
| **cocci** | 121 | 143 | 19 | 137 |
| **healthy** | 138 | 108 | 14 | 151 |
| **ncd** | 24 | 26 | 4 | 21 |
| **salmo** | 144 | 145 | 19 | 147 |

> NCD (Newcastle Disease) shows the lowest recall due to class imbalance — only 376 training samples vs 2000+ for other classes.

---

## 🧠 Model Architecture

```
Input (224 × 224 × 3)
        │
MobileNetV2 — pretrained ImageNet weights (frozen)
        │
GlobalAveragePooling2D
        │
Dropout(0.3)
        │
Dense(4, activation='softmax')
        │
Output — [cocci, healthy, ncd, salmo]
```

| Hyperparameter | Value |
|----------------|-------|
| Input Size | 224 × 224 × 3 |
| Base Model | MobileNetV2 (frozen) |
| Optimizer | Adam |
| Loss Function | Categorical Crossentropy |
| Epochs | 15 |
| Batch Size | 32 |
| Train / Val Split | 80% / 20% |
| Dropout | 0.3 |

---

## 🔄 Data Augmentation

```python
ImageDataGenerator(
    rescale        = 1./255,
    validation_split = 0.2,
    rotation_range = 20,
    zoom_range     = 0.2,
    horizontal_flip = True
)
```

---

## 📁 Repository Structure

```
📦 Poultry-desease-detection-fecal-images/
 ┣ 📓 fyp1.ipynb                              — Full Colab pipeline notebook
 ┣ 📄 mobilenetv2_poultry_disease_model.keras — Trained & saved model
 ┗ 📄 README.md                               — Project documentation
```

---

## 🚀 Getting Started

### ▶️ Option 1 — Run on Google Colab (Recommended)
1. Click the **Open in Colab** badge at the top of this page
2. In Colab go to **File → Save a copy in Drive** to protect your work
3. Run all cells from top to bottom

### 💻 Option 2 — Run Locally
```bash
# 1. Clone the repo
git clone https://github.com/leo122134/Poultry-desease-detection-fecal-images.git
cd Poultry-desease-detection-fecal-images

# 2. Install dependencies
pip install tensorflow kagglehub matplotlib seaborn scikit-learn numpy

# 3. Open the notebook
jupyter notebook fyp1.ipynb
```

### 🔍 Load Model & Run Inference
```python
from tensorflow.keras.models import load_model
import numpy as np
from tensorflow.keras.preprocessing import image

# Load model
model = load_model("mobilenetv2_poultry_disease_model.keras")
print("✅ Model loaded successfully")

# Predict on a single image
img = image.load_img("your_image.jpg", target_size=(224, 224))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

predictions = model.predict(img_array)
class_names = ["cocci", "healthy", "ncd", "salmo"]
print("Predicted Disease :", class_names[np.argmax(predictions)])
print("Confidence        :", f"{np.max(predictions)*100:.1f}%")
```

---

## 📦 Dataset

| Detail | Info |
|--------|------|
| Source | [Kaggle — Poultry Diseases Detection](https://www.kaggle.com/datasets/gauravduttakiit/poultry-diseases-detection) |
| Total Images | 6,812 |
| Classes | 4 |
| Image Type | Fecal sample photographs |

```python
# Download dataset inside Colab
import kagglehub
path = kagglehub.dataset_download("kausthubkannan/poultry-diseases-detection")
```

---

## 🔧 Dependencies

```
tensorflow
kagglehub
matplotlib
seaborn
scikit-learn
numpy
jupyter
```

Install all at once:
```bash
pip install tensorflow kagglehub matplotlib seaborn scikit-learn numpy jupyter
```

---

## 🔮 Future Work

- [ ] Fine-tune MobileNetV2 by unfreezing top layers
- [ ] Fix NCD class imbalance using oversampling or weighted loss
- [ ] Convert to TFLite for mobile / edge deployment
- [ ] Build a Gradio or Streamlit web interface
- [ ] Compare performance with VGG16 and ResNet50
- [ ] Add Grad-CAM visualizations to explain predictions

---

## 🙏 Acknowledgements

- [Kaggle](https://www.kaggle.com/datasets/gauravduttakiit/poultry-diseases-detection) for the dataset
- [Google Colab](https://colab.research.google.com/) for free GPU training
- [TensorFlow / Keras](https://www.tensorflow.org/) for the deep learning framework
- [MobileNetV2](https://arxiv.org/abs/1801.04381) — Howard et al., Google (2018)

