# Brain Stroke Detection System

A modern Streamlit web application for brain stroke classification using deep learning. The app classifies brain CT scans into three categories: **Normal**, **Bleeding (Hemorrhagic)**, or **Ischemic stroke** using a ResNet50 model.

## 🧠 Features

- **Classification**: Predict Normal / Bleeding / Ischemia using ResNet50 deep learning
- **Treatment Tips**: Show initial guideline hints for Bleeding/Ischemia cases
- **Fast Results**: Get instant predictions with confidence scores
- **GPU Support**: Runs on CPU by default; accelerates with CUDA if available
- **Modern UI**: Interactive interface built with Streamlit

## 📁 Project Structure

```
Brain Stroke Streamlit/
├── app.py                          # Main Streamlit application
├── src/
│   ├── custom_resnet.py           # ResNet50 model and prediction logic
│   └── Treatment.py               # Treatment guidance display
├── models/
│   ├── resnet50_Model.pth         # Classification model weights
│   └── resnet_Model.pth           # Alternative model weights
├── assets/
│   └── style.css                  # Custom styling
├── Test image/                    # Sample CT images for testing
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Docker configuration
└── README.md                      # This file
```

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "Brain Stroke Streamlit"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

### Docker Deployment

1. **Build the Docker image**
   ```bash
   docker build -t brain-stroke-detection .
   ```

2. **Run the container**
   ```bash
   docker run --rm -p 8501:8501 \
     -v $(pwd)/models:/app/models \
     brain-stroke-detection
   ```

3. **Access the application**
   Open `http://localhost:8501` in your browser

## 🐳 Docker Hub / GitHub Container Registry

### Build and Push to Docker Hub

```bash
# Build with your Docker Hub username
docker build -t yourusername/brain-stroke-detection:latest .

# Push to Docker Hub
docker push yourusername/brain-stroke-detection:latest
```

### Build and Push to GitHub Container Registry

```bash
# Build with GitHub Container Registry
docker build -t ghcr.io/yourusername/brain-stroke-detection:latest .

# Push to GitHub Container Registry
docker push ghcr.io/yourusername/brain-stroke-detection:latest
```

## 📊 Model Information

- **Architecture**: ResNet50
- **Classes**: 3 (Normal, Bleeding, Ischemia)
- **Input Size**: 384x384 pixels
- **Preprocessing**: ImageNet normalization
- **Device**: Automatic CPU/GPU detection

## 🎯 Usage

1. **Home Page**: View app description and stroke classification types
2. **Upload**: Click "Predict Analysis" to go to the analysis page
3. **Analysis**: Upload a CT scan image (JPG, JPEG, PNG)
4. **Predict**: Click "Predict" to get classification results
5. **Results**: View prediction and treatment guidance
6. **Clear**: Reset the uploaded image and prediction
7. **Home**: Return to the home page

## ⚠️ Important Notes

- **Educational Purpose Only**: This tool is for education and demonstration purposes
- **Not for Clinical Use**: Do not use for actual clinical decision-making
- **Model Limitations**: The model may not be accurate for all cases
- **Medical Disclaimer**: Always consult qualified medical professionals

## 🛠️ Technical Details

### Dependencies

- **Streamlit**: Web application framework
- **PyTorch**: Deep learning framework
- **Torchvision**: Computer vision utilities
- **Pillow**: Image processing
- **NumPy**: Numerical computing

### Model Loading

The app uses a flexible model loading approach that handles different checkpoint formats:
- Supports both direct state_dict and wrapped checkpoints
- Uses non-strict loading to handle architecture variations
- Automatic device detection (CPU/GPU)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- ResNet architecture by Microsoft Research
- Streamlit for the web framework
- PyTorch team for the deep learning framework
- Medical imaging community for inspiration

---
## Author
[Md Ruhul Amin](https://www.linkedin.com/in/ruhul-duet-cse/);  
Email: ruhul.cse.duet@gmail.com

**Disclaimer**: This application is for educational and research purposes only. It should not be used for clinical diagnosis or treatment decisions. Always consult with qualified medical professionals for medical advice.