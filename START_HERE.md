# 🚀 How to Run This Project

## Quick Start Guide

### Option 1: Web Application (RECOMMENDED - Easiest!)

```powershell
# Run the web application
python -m streamlit run web_app.py
```

**What happens:**
- Opens automatically in your browser at http://localhost:8501
- Upload images, search for similar ones
- Beautiful visual interface
- Perfect for everyone!

---

### Option 2: Command Line Tool

```powershell
# Find top 5 similar images
python find_similar.py --reference images\YOUR_IMAGE.jpg --folder images\ --top 5
```

**What happens:**
- Searches through all 3,875 images
- Shows results in terminal
- Opens visualization window
- Good for automation and scripting

---

### Option 3: Jupyter Notebook (Interactive)

```powershell
# Start Jupyter
jupyter notebook image_similarity.ipynb
```

**What happens:**
- Opens interactive notebook
- Step-by-step tutorials
- Great for learning and experimenting

---

## 📋 Complete Instructions

### 1️⃣ Start the Web Application

```powershell
# Make sure you're in the project directory
cd c:\annecreation\deepsearch

# Start the web app
python -m streamlit run web_app.py
```

**First time?** It will load your 3,875 images (takes ~1-2 minutes)
**After that?** Instant! Everything is cached.

### 2️⃣ Use the Web Interface

1. **Browser opens automatically** at http://localhost:8501
2. **Upload an image** (drag & drop or browse)
3. **Click "Find Similar Images"**
4. **View results** with similarity scores
5. **Download** any images you like

### 3️⃣ Settings (Left Sidebar)

- **Model**: CLIP (semantic) or ResNet50 (faster)
- **Results**: 1-20 similar images
- **FAISS**: Keep ON for fast search
- **Folder**: Your image database path

---

## 🎯 All Available Commands

### Web Application
```powershell
# Standard
python -m streamlit run web_app.py

# Custom port
python -m streamlit run web_app.py --server.port 8080

# Share on network (others can access)
python -m streamlit run web_app.py --server.address=0.0.0.0
```

### Command Line Tool
```powershell
# Basic search
python find_similar.py --reference images\image.jpg --folder images\ --top 5

# More results
python find_similar.py --reference images\image.jpg --folder images\ --top 10

# Use ResNet50 (faster)
python find_similar.py --reference images\image.jpg --folder images\ --model resnet50

# Save visualization
python find_similar.py --reference images\image.jpg --folder images\ --save-viz results.png
```

### Jupyter Notebook
```powershell
# Start Jupyter
jupyter notebook image_similarity.ipynb

# Or use JupyterLab
jupyter lab image_similarity.ipynb
```

### Run Examples
```powershell
python example_usage.py
```

---

## 📁 Project Structure

```
c:\annecreation\deepsearch\
├── web_app.py              ⭐ WEB APPLICATION
├── find_similar.py         💻 COMMAND LINE TOOL
├── image_similarity.ipynb  📓 JUPYTER NOTEBOOK
├── model_utils.py          🔧 Core utilities
├── example_usage.py        📖 Example code
├── embeddings/             💾 Cache folder
│   └── embeddings_images_clip.pkl (cached data)
└── images/                 🖼️ Your 3,875 images
```

---

## ⚡ Quick Command Reference

| What You Want | Command |
|---------------|---------|
| **Start web app** | `python -m streamlit run web_app.py` |
| **Command line search** | `python find_similar.py --reference images\img.jpg --folder images\ --top 5` |
| **Jupyter notebook** | `jupyter notebook image_similarity.ipynb` |
| **Run examples** | `python example_usage.py` |

---

## 🆘 Troubleshooting

### "streamlit is not recognized"
**Solution:** Use `python -m streamlit` instead of just `streamlit`

### "No images found"
**Solution:** Make sure you have images in the `images/` folder

### "Module not found"
**Solution:** Install dependencies:
```powershell
python -m pip install -r requirements_core.txt
```

### Database not loading
**Solution:** Click "Reload Database" in the web app sidebar

### Port already in use
**Solution:** Use a different port:
```powershell
python -m streamlit run web_app.py --server.port 8502
```

---

## 🎓 First Time User?

### Recommended Steps:

1. **Start with the web app:**
   ```powershell
   python -m streamlit run web_app.py
   ```

2. **Wait for it to load** (1-2 minutes first time)

3. **Upload a test image** from your `images/` folder

4. **Click "Find Similar Images"**

5. **Explore the results!**

---

## 🌟 Pro Tips

1. **First run is slow** - Loading 3,875 images takes time
2. **After that, it's instant** - Everything is cached
3. **Try different models** - CLIP vs ResNet50 give different results
4. **Adjust the number** - Start with 5 results, increase if needed
5. **Keep FAISS enabled** - Makes search much faster

---

## 📞 Need More Help?

- **Web App Guide**: See `WEB_APP_COMPLETE.md`
- **Full Documentation**: See `README.md`
- **Quick Start**: See `QUICK_START.md`

---

## 🎉 You're Ready!

**Start now:**
```powershell
python -m streamlit run web_app.py
```

**Enjoy finding similar embroidery patterns!** 🎨✨

