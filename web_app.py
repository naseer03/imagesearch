"""
Web Application for Image Similarity Search
Upload an image and find visually similar images from your collection!
"""

import streamlit as st
import os
import time
from pathlib import Path
from PIL import Image
import numpy as np
from find_similar import ImageSimilaritySearcher
from model_utils import find_images_in_folder

# Page configuration
st.set_page_config(
    page_title="Image Similarity Search",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-size: 1.2rem;
        padding: 0.5rem;
        border-radius: 10px;
    }
    .stButton>button:hover {
        background-color: #1557a0;
    }
    .result-card {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 10px;
        margin: 10px;
        text-align: center;
    }
    .similarity-score {
        font-size: 1.2rem;
        font-weight: bold;
        color: #2ecc71;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'searcher' not in st.session_state:
    st.session_state.searcher = None
if 'embeddings_loaded' not in st.session_state:
    st.session_state.embeddings_loaded = False
if 'image_folder' not in st.session_state:
    st.session_state.image_folder = "images/"

@st.cache_resource
def load_searcher(model_name, use_faiss):
    """Load and cache the searcher model"""
    return ImageSimilaritySearcher(model_name=model_name, use_faiss=use_faiss)

@st.cache_data
def load_embeddings(_searcher, folder_path):
    """Load or compute embeddings - cached for performance"""
    with st.spinner("Loading image database... This may take a few minutes on first run."):
        embeddings, image_paths = _searcher.load_or_compute_embeddings(folder_path)
    return embeddings, image_paths

def main():
    # Header
    st.markdown('<h1 class="main-header">🔍 Image Similarity Search</h1>', unsafe_allow_html=True)
    st.markdown("### Find visually similar images using deep learning!")
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Model selection
        model_name = st.selectbox(
            "Select Model",
            options=["clip", "resnet50"],
            index=0,
            help="CLIP: Better for semantic similarity\nResNet50: Faster, good for visual patterns"
        )
        
        # Number of results
        top_k = st.slider(
            "Number of Results",
            min_value=1,
            max_value=20,
            value=5,
            help="How many similar images to display"
        )
        
        # FAISS toggle
        use_faiss = st.checkbox(
            "Use FAISS (Fast Search)",
            value=True,
            help="Enable FAISS for faster similarity search"
        )
        
        # Image folder path
        st.divider()
        image_folder = st.text_input(
            "Image Database Folder",
            value=st.session_state.image_folder,
            help="Path to your image collection"
        )
        
        if st.button("🔄 Reload Database"):
            st.session_state.embeddings_loaded = False
            st.cache_data.clear()
            st.rerun()
        
        st.divider()
        
        # Stats
        if st.session_state.embeddings_loaded:
            st.success("✅ Database Loaded")
            st.info(f"📊 Total Images: {len(st.session_state.image_paths)}")
        else:
            st.warning("⏳ Database not loaded")
        
        st.divider()
        st.markdown("---")
        st.markdown("### About")
        st.markdown("""
        This app uses deep learning to find visually similar images.
        
        **Models:**
        - **CLIP**: Semantic similarity
        - **ResNet50**: Visual patterns
        
        Upload an image to search!
        """)
    
    # Main content
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("📤 Upload Reference Image")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=['jpg', 'jpeg', 'png', 'bmp', 'gif', 'webp'],
            help="Upload an image to find similar ones"
        )
        
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption="Reference Image", use_column_width=True)
            
            # Image info
            st.caption(f"📐 Size: {image.size[0]} x {image.size[1]} pixels")
            st.caption(f"📁 Format: {image.format}")
    
    with col2:
        st.subheader("🎯 Similar Images")
        
        if uploaded_file is not None:
            # Initialize searcher
            if st.session_state.searcher is None or st.session_state.searcher.embedder.model_name != model_name:
                with st.spinner(f"Loading {model_name.upper()} model..."):
                    st.session_state.searcher = load_searcher(model_name, use_faiss)
            
            # Load embeddings
            if not st.session_state.embeddings_loaded:
                try:
                    embeddings, image_paths = load_embeddings(
                        st.session_state.searcher,
                        image_folder
                    )
                    st.session_state.searcher.embeddings = embeddings
                    st.session_state.searcher.image_paths = image_paths
                    st.session_state.image_paths = image_paths
                    st.session_state.embeddings_loaded = True
                except Exception as e:
                    st.error(f"❌ Error loading image database: {str(e)}")
                    st.info("💡 Make sure the image folder path is correct and contains images.")
                    return
            
            # Search button
            if st.button("🔍 Find Similar Images", type="primary"):
                try:
                    # Save uploaded file temporarily
                    temp_path = "temp_reference.jpg"
                    image.save(temp_path)
                    
                    # Perform search
                    start_time = time.time()
                    
                    with st.spinner("Searching for similar images..."):
                        # Get reference embedding
                        ref_embedding = st.session_state.searcher.embedder.get_embedding(temp_path)
                        
                        # Build FAISS index if needed
                        if use_faiss and st.session_state.searcher.index is None:
                            st.session_state.searcher.build_faiss_index(
                                st.session_state.searcher.embeddings
                            )
                        
                        # Search
                        if use_faiss:
                            ref_normalized = ref_embedding / np.linalg.norm(ref_embedding)
                            ref_normalized = ref_normalized.reshape(1, -1).astype('float32')
                            similarities, indices = st.session_state.searcher.index.search(
                                ref_normalized, top_k
                            )
                            indices = indices[0]
                            similarities = similarities[0]
                        else:
                            from model_utils import compute_similarity_matrix
                            similarities = compute_similarity_matrix(
                                ref_embedding,
                                st.session_state.searcher.embeddings
                            )
                            indices = np.argsort(similarities)[::-1][:top_k]
                            similarities = similarities[indices]
                        
                        similar_paths = [st.session_state.image_paths[i] for i in indices]
                        scores = similarities.tolist()
                    
                    elapsed_time = time.time() - start_time
                    
                    # Clean up temp file
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
                    
                    # Display results
                    st.success(f"✅ Found {len(similar_paths)} similar images in {elapsed_time:.2f} seconds!")
                    
                    # Display results in grid
                    st.markdown("---")
                    
                    # Create columns for results
                    cols_per_row = 3
                    for i in range(0, len(similar_paths), cols_per_row):
                        cols = st.columns(cols_per_row)
                        for j, col in enumerate(cols):
                            idx = i + j
                            if idx < len(similar_paths):
                                with col:
                                    try:
                                        result_img = Image.open(similar_paths[idx])
                                        st.image(result_img, use_column_width=True)
                                        
                                        # Similarity score with color coding
                                        score = scores[idx]
                                        if score >= 0.9:
                                            color = "#2ecc71"  # Green
                                        elif score >= 0.7:
                                            color = "#f39c12"  # Orange
                                        else:
                                            color = "#e74c3c"  # Red
                                        
                                        st.markdown(
                                            f'<div style="text-align: center;">'
                                            f'<span style="font-size: 1.5rem; font-weight: bold; color: {color};">'
                                            f'{score:.2%}</span><br>'
                                            f'<span style="font-size: 0.9rem; color: #666;">'
                                            f'#{idx+1}</span>'
                                            f'</div>',
                                            unsafe_allow_html=True
                                        )
                                        
                                        # File name
                                        filename = Path(similar_paths[idx]).name
                                        st.caption(f"📄 {filename[:30]}...")
                                        
                                        # Download button
                                        with open(similar_paths[idx], "rb") as file:
                                            st.download_button(
                                                label="📥 Download",
                                                data=file,
                                                file_name=filename,
                                                mime="image/jpeg",
                                                key=f"download_{idx}"
                                            )
                                    except Exception as e:
                                        st.error(f"Error loading image: {str(e)}")
                
                except Exception as e:
                    st.error(f"❌ Error during search: {str(e)}")
                    st.exception(e)
        else:
            st.info("👆 Upload an image on the left to start searching!")
            
            # Show sample images from database if available
            if st.session_state.embeddings_loaded and len(st.session_state.image_paths) > 0:
                st.markdown("---")
                st.markdown("### 📚 Sample Images from Database")
                
                # Show random sample
                import random
                sample_size = min(6, len(st.session_state.image_paths))
                sample_images = random.sample(st.session_state.image_paths, sample_size)
                
                cols = st.columns(3)
                for i, img_path in enumerate(sample_images):
                    with cols[i % 3]:
                        try:
                            img = Image.open(img_path)
                            st.image(img, use_column_width=True)
                            st.caption(Path(img_path).name[:25] + "...")
                        except:
                            pass
    
    # Footer
    st.markdown("---")
    st.markdown(
        '<div style="text-align: center; color: #666;">'
        'Powered by Deep Learning | CLIP & ResNet50 Models'
        '</div>',
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()

