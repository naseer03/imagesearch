# Quick Start Guide

## Your Project is Ready! 🎉

All dependencies have been installed successfully. Here's how to use your image similarity search system.

## Setup Complete

✅ Python 3.14 environment
✅ PyTorch & Torchvision installed
✅ CLIP model support  
✅ ResNet50 model support
✅ FAISS for fast search
✅ Matplotlib for visualization
✅ Jupyter notebook ready
✅ All dependencies installed

**Note:** UMAP is not compatible with Python 3.14 yet, but all other features work perfectly!

## 📁 Project Structure

```
c:\annecreation\deepsearch\
├── find_similar.py          # Main CLI tool
├── model_utils.py           # Core utilities
├── image_similarity.ipynb   # Jupyter notebook
├── example_usage.py         # Example scripts
├── requirements.txt         # Full dependencies list
├── requirements_core.txt    # Python 3.14 compatible deps
├── README.md               # Complete documentation
├── embeddings/             # Cache folder (auto-created)
└── images/                 # Your images go here!
```

## 🚀 Getting Started

### Step 1: Add Your Images

Place your images in the `images/` folder:
```powershell
# Example: copy your images
Copy-Item C:\path\to\your\images\*.jpg images\
```

### Step 2: Find Similar Images

```powershell
# Basic usage
python find_similar.py --reference images\your_ref_image.jpg --folder images\ --top 5

# Use ResNet50 for faster processing
python find_similar.py --reference images\ref.jpg --folder images\ --model resnet50
```

### Step 3: Explore the Jupyter Notebook

```powershell
jupyter notebook image_similarity.ipynb
```

## 📊 Example Commands

```powershell
# Find top 5 similar embroidery patterns
python find_similar.py -r images\pattern1.jpg -f images\ --top 5

# Find top 10 using ResNet50  
python find_similar.py -r images\design.jpg -f images\ -m resnet50 --top 10

# Force recompute embeddings
python find_similar.py -r images\ref.jpg -f images\ --force-recompute

# Save visualization to file
python find_similar.py -r images\ref.jpg -f images\ --save-viz results.png
```

## 🧪 Test the Installation

Run the example script:
```powershell
python example_usage.py
```

## 💡 Tips

1. **First Run**: The first time you run the script, it will download the CLIP model (~500MB)
2. **Caching**: Embeddings are automatically cached in the `embeddings/` folder
3. **Speed**: Use FAISS (enabled by default) for faster search on large datasets
4. **Model Choice**:
   - **CLIP**: Better for semantic similarity (what the image represents)
   - **ResNet50**: Better for visual patterns (textures, colors, shapes)

## 🔧 Python API Usage

```python
from model_utils import ImageEmbedder, cosine_similarity

# Initialize model
embedder = ImageEmbedder(model_name='clip')

# Get embeddings
emb1 = embedder.get_embedding('image1.jpg')
emb2 = embedder.get_embedding('image2.jpg')

# Calculate similarity
similarity = cosine_similarity(emb1, emb2)
print(f"Similarity: {similarity:.4f}")
```

## 📖 Full Documentation

See `README.md` for complete documentation including:
- Detailed API reference
- Advanced usage
- Troubleshooting
- Performance tips
- Model comparisons

## 🐛 Troubleshooting

### Issue: No images found
**Solution**: Add images to the `images/` folder

### Issue: Model download fails
**Solution**: Check your internet connection. Models download on first run.

### Issue: Slow performance
**Solutions**:
- Use `--model resnet50` for faster processing
- Make sure FAISS is enabled (default)
- Use GPU if available: `--device cuda`

## 🎯 Next Steps

1. ✅ Dependencies installed
2. ⏭️ Add your images to `images/` folder
3. ⏭️ Run your first search
4. ⏭️ Explore the Jupyter notebook
5. ⏭️ Customize for your needs

## 📞 Need Help?

- Check `README.md` for detailed documentation
- Review `example_usage.py` for code examples
- Open `image_similarity.ipynb` for interactive examples

---

**Happy Image Searching!** 🔍

