# How to Run the Web Application

## Quick Start

1. **Start the web application:**
   ```powershell
   streamlit run web_app.py
   ```

2. **Open your browser:**
   - The app will automatically open at: `http://localhost:8501`
   - Or manually go to the URL shown in the terminal

3. **Use the app:**
   - Upload an image using the file uploader
   - Click "Find Similar Images" button
   - View results with similarity scores
   - Download any similar images you like

## Features

✨ **Upload & Search**: Upload any image to find similar ones
📊 **Adjustable Results**: Choose how many similar images to show (1-20)
🔄 **Model Selection**: Switch between CLIP and ResNet50
⚡ **Fast Search**: Uses FAISS for instant results
💾 **Smart Caching**: Database loads once, then blazing fast
📥 **Download Results**: Download any similar images

## Settings (Sidebar)

- **Select Model**: CLIP (semantic) or ResNet50 (visual patterns)
- **Number of Results**: Slider from 1 to 20
- **Use FAISS**: Toggle fast search (recommended: ON)
- **Image Database Folder**: Path to your images (default: `images/`)
- **Reload Database**: Click to refresh if you add new images

## Tips

1. **First Launch**: The first time may take a minute to load the database
2. **Subsequent Uses**: Instant! Embeddings are cached
3. **Best Results**: Use high-quality, clear images
4. **Model Choice**:
   - CLIP: Better for similar objects/scenes
   - ResNet50: Better for similar patterns/textures

## Keyboard Shortcuts

- `r`: Reload the app
- `c`: Clear cache
- `Ctrl+C` in terminal: Stop the server

## Troubleshooting

### App won't start?
```powershell
# Make sure you're in the project directory
cd c:\annecreation\deepsearch

# Try running with full path to streamlit
python -m streamlit run web_app.py
```

### "No module named streamlit"?
```powershell
python -m pip install streamlit
```

### Database not loading?
1. Check that `images/` folder exists and has images
2. Click "Reload Database" in sidebar
3. Check the folder path in settings

### Slow performance?
1. Make sure FAISS is enabled (checkbox in sidebar)
2. Try using ResNet50 model (faster)
3. First run is always slower (computing embeddings)

## Accessing from Other Devices

To access from other computers on your network:

```powershell
streamlit run web_app.py --server.address=0.0.0.0
```

Then others can access at: `http://YOUR_IP_ADDRESS:8501`

## Stopping the Server

Press `Ctrl+C` in the terminal where streamlit is running.

## Advanced Options

```powershell
# Run on different port
streamlit run web_app.py --server.port 8502

# Run in headless mode (no auto-browser open)
streamlit run web_app.py --server.headless true

# Enable file watching for development
streamlit run web_app.py --server.fileWatcherType auto
```

---

**Enjoy your Image Similarity Web App!** 🚀

