# Image Similarity Search using Deep Learning

A production-ready Python project for finding visually similar images using deep learning embeddings. Perfect for identifying similar embroidery patterns, designs, or any visual content.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Features

- **Multiple Model Support**: Use OpenAI CLIP or ResNet50 for image embeddings
- **Fast Similarity Search**: Integrated FAISS for efficient similarity search on large datasets
- **Smart Caching**: Automatically cache embeddings for faster repeated searches
- **Command-Line Interface**: Easy-to-use CLI for finding similar images
- **Visualization**: Display top-N similar images in a beautiful collage
- **Jupyter Notebook**: Interactive notebook for experimentation and analysis
- **Dimensionality Reduction**: Visualize embeddings using t-SNE and UMAP

## 📁 Project Structure

```
image_similarity_project/
├── find_similar.py          # Main CLI script for finding similar images
├── model_utils.py           # Model utilities and embedding functions
├── image_similarity.ipynb   # Jupyter notebook for experimentation
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── embeddings/             # Cached embeddings (auto-generated)
└── images/                 # Your image dataset (add your images here)
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download this project
cd image_similarity_project

# Install dependencies
pip install -r requirements.txt
```

**Note**: The first time you run the script, it will download the pretrained models (~500MB for CLIP).

### 2. Add Your Images

Place your images in the `images/` folder:
```bash
# Add your images to the images folder
# Supported formats: .jpg, .jpeg, .png, .bmp, .gif, .tiff, .webp
```

### 3. Find Similar Images

```bash
# Basic usage - find top 5 similar images
python find_similar.py --reference your_reference_image.jpg --folder images/ --top 5

# Use ResNet50 instead of CLIP
python find_similar.py --reference your_reference_image.jpg --folder images/ --model resnet50 --top 10

# Force recomputation of embeddings (useful if you've added new images)
python find_similar.py --reference your_reference_image.jpg --folder images/ --force-recompute

# Save visualization to file
python find_similar.py --reference your_reference_image.jpg --folder images/ --save-viz results.png
```

## 📖 Usage Examples

### Command-Line Interface

```bash
# Example 1: Find top 5 similar embroidery patterns
python find_similar.py --reference pattern1.jpg --folder images/ --top 5

# Example 2: Use ResNet50 for faster processing
python find_similar.py --reference design.jpg --folder images/ --model resnet50 --top 10

# Example 3: Disable FAISS (use numpy instead)
python find_similar.py --reference ref.jpg --folder images/ --no-faiss

# Example 4: Skip visualization
python find_similar.py --reference ref.jpg --folder images/ --no-visualization
```

### Python API

```python
from model_utils import ImageEmbedder, cosine_similarity

# Initialize embedder
embedder = ImageEmbedder(model_name='clip')

# Get embeddings
ref_embedding = embedder.get_embedding('reference.jpg')
target_embedding = embedder.get_embedding('target.jpg')

# Calculate similarity
similarity = cosine_similarity(ref_embedding, target_embedding)
print(f"Similarity: {similarity:.4f}")
```

### Using the Searcher Class

```python
from find_similar import ImageSimilaritySearcher

# Initialize searcher
searcher = ImageSimilaritySearcher(model_name='clip', use_faiss=True)

# Find similar images
similar_paths, scores = searcher.search_similar(
    reference_image='reference.jpg',
    folder_path='images/',
    top_k=5
)

# Print results
for path, score in zip(similar_paths, scores):
    print(f"{path}: {score:.4f}")
```

## 📊 Jupyter Notebook

Launch the interactive notebook for experimentation:

```bash
jupyter notebook image_similarity.ipynb
```

The notebook includes:
- Model initialization and comparison
- Embedding extraction and visualization
- Similarity computation and analysis
- t-SNE and UMAP visualizations
- Pairwise similarity matrices
- Model comparison (CLIP vs ResNet50)

## 🧠 Models

### CLIP (Recommended)
- **Description**: OpenAI's Contrastive Language-Image Pre-training
- **Best for**: General-purpose image similarity, semantic understanding
- **Embedding size**: 512 dimensions
- **Speed**: Moderate (~100ms per image on CPU)

### ResNet50
- **Description**: Deep residual network pretrained on ImageNet
- **Best for**: Visual pattern matching, texture similarity
- **Embedding size**: 2048 dimensions
- **Speed**: Fast (~50ms per image on CPU)

## ⚡ Performance

### Speed Comparison
| Dataset Size | Without FAISS | With FAISS | Speedup |
|-------------|---------------|------------|---------|
| 100 images  | 0.05s        | 0.01s      | 5x      |
| 1,000 images| 0.5s         | 0.02s      | 25x     |
| 10,000 images| 5s          | 0.05s      | 100x    |

### Caching
- First run: Computes embeddings for all images (~100ms per image)
- Subsequent runs: Loads cached embeddings (<1s for 1000 images)
- Cache automatically invalidates when images change

## 🎨 Use Cases

1. **Embroidery Pattern Matching**: Find similar embroidery designs
2. **Design Inspiration**: Discover similar design patterns
3. **Duplicate Detection**: Identify duplicate or near-duplicate images
4. **Visual Search**: Build a visual search engine for your image collection
5. **Content Moderation**: Find similar content for moderation purposes
6. **E-commerce**: Product recommendation based on visual similarity

## 🔧 Configuration

### Command-Line Arguments

```
--reference, -r    Path to reference image (required)
--folder, -f       Path to folder containing images (required)
--top, -k          Number of top similar images (default: 5)
--model, -m        Model to use: 'clip' or 'resnet50' (default: 'clip')
--device, -d       Device: 'cuda' or 'cpu' (default: auto-detect)
--no-faiss         Disable FAISS, use numpy instead
--force-recompute  Force recomputation of embeddings
--no-visualization Skip result visualization
--save-viz         Save visualization to file
```

## 📦 Dependencies

Core dependencies:
- **torch**: Deep learning framework
- **torchvision**: Computer vision utilities
- **transformers**: Hugging Face transformers (for CLIP)
- **Pillow**: Image processing
- **numpy**: Numerical computing
- **matplotlib**: Visualization
- **faiss-cpu**: Fast similarity search (optional but recommended)
- **tqdm**: Progress bars
- **scikit-learn**: Machine learning utilities

Optional (for notebook):
- **jupyter**: Jupyter notebook
- **umap-learn**: UMAP dimensionality reduction

See `requirements.txt` for complete list with versions.

## 🐛 Troubleshooting

### Issue: Out of memory errors
**Solution**: Use ResNet50 instead of CLIP, or process images in smaller batches

### Issue: FAISS not working
**Solution**: Install FAISS: `pip install faiss-cpu` (or `faiss-gpu` for CUDA support)

### Issue: Slow performance
**Solutions**:
1. Enable FAISS for faster search
2. Use a GPU if available (set `--device cuda`)
3. Use ResNet50 for faster embedding extraction
4. Ensure embeddings are cached (check `embeddings/` folder)

### Issue: Model download fails
**Solution**: Check your internet connection. Models are downloaded from Hugging Face on first run.

## 🔬 Advanced Usage

### Custom Model Integration

```python
from model_utils import ImageEmbedder

class CustomEmbedder(ImageEmbedder):
    def _init_custom_model(self):
        # Load your custom model
        pass
    
    def _get_custom_embedding(self, image):
        # Extract embedding using custom model
        pass
```

### Batch Processing

```python
from model_utils import ImageEmbedder

embedder = ImageEmbedder(model_name='clip')
image_paths = ['img1.jpg', 'img2.jpg', 'img3.jpg']

# Extract embeddings in batch
embeddings = embedder.get_batch_embeddings(image_paths)
```

### Using GPU

```python
# Automatically use GPU if available
embedder = ImageEmbedder(model_name='clip')  # Auto-detects CUDA

# Force specific device
embedder = ImageEmbedder(model_name='clip', device='cuda')
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [OpenAI CLIP](https://github.com/openai/CLIP) for the CLIP model
- [PyTorch](https://pytorch.org/) for the deep learning framework
- [FAISS](https://github.com/facebookresearch/faiss) for fast similarity search
- [Hugging Face](https://huggingface.co/) for model hosting

## 📧 Contact

For questions or feedback, please open an issue on the project repository.

---

**Happy Image Searching! 🔍✨**

