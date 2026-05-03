# 🧠 Multimodal Fake News Detection

A deep learning system that detects fake news using both **text and images**.

## 🚀 Overview
This project combines:
- **RoBERTa** for text understanding
- **Vision Transformer (ViT)** for image analysis  
to perform **multimodal fake news classification**.

## 📊 Features
- Text + Image fusion model
- Trained on Fakeddit dataset
- Robust handling of missing/broken images
- Evaluation using Accuracy, F1-score, AUC

## 🛠️ Tech Stack
- Python, PyTorch
- HuggingFace Transformers
- NumPy, Pandas
- PIL, OpenCV

## 📂 Project Structure
1_create_subset.py
2_download_images.py
3_model_training_advanced.ipynb


## ⚠️ Note
Dataset and images are not included due to size constraints.

## 📌 Future Improvements
- Improve generalization on real-world data
- Add explainability (Grad-CAM)
- Deploy as a web application