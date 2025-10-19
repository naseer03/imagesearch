# Embeddings Cache Folder

This folder stores cached embeddings for faster repeated searches.

## Cache Files

When you run the similarity search for the first time, the script will:
1. Extract embeddings from all images in your folder
2. Save them as a `.pkl` file in this directory
3. Reuse these embeddings on subsequent runs

## File Naming Convention

Cache files are named based on:
- Folder name
- Model used (CLIP or ResNet50)

Example: `embeddings_images_clip.pkl`

## Cache Invalidation

The cache automatically invalidates when:
- Images are added or removed from the folder
- You use the `--force-recompute` flag

## Benefits

- **Speed**: Loading cached embeddings is 100x faster than recomputing
- **Efficiency**: Process images once, search multiple times
- **Storage**: Embeddings are typically small (few MB for 1000 images)

## Clearing Cache

To clear the cache and force recomputation:

```bash
# Method 1: Use the flag
python find_similar.py --reference ref.jpg --folder images/ --force-recompute

# Method 2: Delete cache files
rm embeddings/*.pkl
```

## Note

This folder is initially empty. Cache files are created automatically on first run.

