# Images Folder

Place your images here for similarity search.

## Supported Formats
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- GIF (.gif)
- TIFF (.tiff)
- WebP (.webp)

## Example Structure

```
images/
├── pattern1.jpg
├── pattern2.jpg
├── design1.png
├── design2.png
└── embroidery_samples/
    ├── sample1.jpg
    └── sample2.jpg
```

## Tips

1. **Image Quality**: Higher quality images generally produce better embeddings
2. **Image Size**: Images are automatically resized by the model (224x224 for ResNet, 224x224 for CLIP)
3. **Quantity**: The more images you have, the better the search results
4. **Organization**: You can organize images in subfolders, but the script only searches the specified folder level

## Getting Started

1. Add at least 2 images to this folder
2. Run the similarity search:
   ```bash
   python find_similar.py --reference images/your_image.jpg --folder images/ --top 5
   ```

## Note

This folder is initially empty. Add your images to get started!

