import streamlit as st
import time
import logging
logging.basicConfig(level=logging.INFO)
import warnings
warnings.filterwarnings('ignore')

import torch
from torchvision import transforms
from PIL import Image

from src.custom_resnet import prediction_img
from src.Treatment import treatment

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

CLASS_NAMES = ['Normal','Bleeding','Ischemia']

st.set_page_config(page_title="Brain Stroke Detection System", layout="wide")
with open("assets/style.css", "r", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
if 'page' not in st.session_state:
    st.session_state['page'] = 'home'
if 'uploader_key' not in st.session_state:
    st.session_state['uploader_key'] = 0
if 'pred_label' not in st.session_state:
    st.session_state['pred_label'] = None
app_mode = st.session_state['page']



if(app_mode == "home"):
    st.markdown('<h1 style="text-align:center; margin: 0.5rem 0;">Brain Stroke Detection System</h1>', unsafe_allow_html=True)
    st.markdown('<style>[data-testid="stSidebar"]{display:none;}</style>', unsafe_allow_html=True)
    colA, colB = st.columns([1.2, 1])
    with colA:
        st.markdown(
            """
            <div class="hero">
              <div>
                <p class="hero-t">Our app classifies brain CT scans into three categories: Normal, Hemorrhagic (bleeding), or Ischemic stroke. 🧠
                    It uses a ResNet50 deep learning model trained on medical images for accurate predictions.
                    Users can upload a CT scan and instantly see the classification result with confidence scores.
                    The app provides a modern, interactive interface built with Streamlit for easy use by doctors, researchers, or students.
                    This tool aims to assist in early stroke detection and better decision-making in clinical practice.
                </p>
                <div class="cta"></div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        with st.expander("What do we classify?", expanded=True):
            st.markdown(
                "- **Normal**: no acute stroke findings.\n"
                "- **Bleeding (Hemorrhagic)**: intracranial hemorrhage patterns.\n"
                "- **Ischemia**: hypodense regions or loss of gray–white differentiation suggestive of infarct.\n"
                "\nThis is a demo for education only and not for clinical use."
            )

        start = st.button("Predict Analysis", type="primary")
        if start:
            st.session_state['page'] = 'analysis'
            # reset uploader by bumping key and clear prediction
            st.session_state['uploader_key'] += 1
            st.session_state['pred_label'] = None
            st.rerun()
        st.markdown(
            """
            <div class="card-grid">
              <div class="card"><h3>Classification</h3><p>Predict Normal / Bleeding / Ischemia using ResNet50 deep learning.</p></div>
              <div class="card"><h3>Treatment Tips</h3><p>Show initial guideline hints for Bleeding/Ischemia.</p></div>
              <div class="card"><h3>On CPU/GPU</h3><p>Runs on CPU by default; accelerates with CUDA if available.</p></div>
              <div class="card"><h3>Fast Results</h3><p>Get instant predictions with confidence scores.</p></div>
            </div>
            <div class="footer">For education/demo only. Not for clinical use.</div>
            """,
            unsafe_allow_html=True,
        )
    with colB:
        st.image("Test image/bleeding_1.png", caption="Example CT", width='stretch')

elif(app_mode=="analysis"):
    # Top navigation
    nav_cols = st.columns([0.2, 0.6, 0.2])
    with nav_cols[0]:
        if st.button("Home"):
            st.session_state['page'] = 'home'
            st.session_state['uploader_key'] += 1
            st.session_state['pred_label'] = None
            st.rerun()
    with nav_cols[1]:
        st.markdown('<div id="stroke-analysis"></div>', unsafe_allow_html=True)
    with nav_cols[2]:
        pass

    st.markdown('<div id="stroke-analysis"></div>', unsafe_allow_html=True)
    st.header("Stroke Analysis")
    uploaded = st.file_uploader(
        "Upload CT image",
        type=["jpg", "jpeg", "png"],
        key=f"uploader_{st.session_state['uploader_key']}"
    )

    if uploaded is None:
        st.info("Please upload a CT image to proceed.")
    else:
        image = Image.open(uploaded).convert('RGB')
        display_image = image.resize((300,300))
        col1, col2 = st.columns([1, 1])
        with col1:
            st.image(display_image, caption="Uploaded Image", width=300)
            c1, c2 = st.columns(2)
            with c1:
                predict_clicked = st.button("Predict", type="primary")
            with c2:
                clear_clicked = st.button("Clear")

        if clear_clicked:
            st.session_state['uploader_key'] += 1
            st.session_state['pred_label'] = None
            st.rerun()

        if predict_clicked:
            # Classification preprocessing
            transform = transforms.Compose([
                transforms.Resize((384,384)),
                transforms.ToTensor(),  # Convert images to PyTorch tensors
                transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])  # Normalize the data to [-1, 1]
            ])
            
            def to_device(data, device):
                if isinstance(data, (list,tuple)):
                    return [to_device(x, device) for x in data]
                return data.to(device, non_blocking=True)

            x = transform(image).unsqueeze(0)
            x = to_device(x, device)

            with st.spinner("Running prediction..."):
                start = time.time()
                Pred_indx = prediction_img(x)
                pred_label = CLASS_NAMES[Pred_indx[0].item()]
                st.session_state['pred_label'] = pred_label
                end = time.time()
                logging.info(f"Prediction Response Time: {end - start:.4f} sec")

            with col2:
                if st.session_state['pred_label']:
                    st.image(display_image, caption=f"Prediction: {st.session_state['pred_label']}", width=300)
                else:
                    st.image(display_image, caption="Prediction: -", width=300)

            # Treatment guidance
            treatment(st.session_state['pred_label'])







