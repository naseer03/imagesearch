"""
Example usage script for the image similarity search project.

This script demonstrates different ways to use the image similarity tools.
"""

from model_utils import ImageEmbedder, cosine_similarity, find_images_in_folder
from find_similar import ImageSimilaritySearcher
import numpy as np


def example_1_basic_similarity():
    """Example 1: Basic similarity between two images"""
    print("=" * 60)
    print("Example 1: Basic Similarity Between Two Images")
    print("=" * 60)
    
    # Initialize embedder
    embedder = ImageEmbedder(model_name='clip')
    
    # Get embeddings for two images
    # Note: Replace these paths with actual image paths
    image1_path = "images/image1.jpg"
    image2_path = "images/image2.jpg"
    
    try:
        emb1 = embedder.get_embedding(image1_path)
        emb2 = embedder.get_embedding(image2_path)
        
        # Calculate similarity
        similarity = cosine_similarity(emb1, emb2)
        print(f"\nSimilarity between images: {similarity:.4f}")
        print(f"(1.0 = identical, 0.0 = completely different)")
    except Exception as e:
        print(f"Error: {e}")
        print("Please add images to the 'images/' folder first!")


def example_2_find_similar_images():
    """Example 2: Find top-K similar images"""
    print("\n" + "=" * 60)
    print("Example 2: Find Top Similar Images")
    print("=" * 60)
    
    # Initialize searcher
    searcher = ImageSimilaritySearcher(model_name='clip', use_faiss=True)
    
    try:
        # Find similar images
        reference_image = "images/reference.jpg"  # Replace with actual path
        folder_path = "images/"
        
        similar_paths, scores = searcher.search_similar(
            reference_image=reference_image,
            folder_path=folder_path,
            top_k=5
        )
        
        # Display results
        searcher.print_results(similar_paths, scores)
        
    except Exception as e:
        print(f"Error: {e}")
        print("Please add images to the 'images/' folder first!")


def example_3_batch_processing():
    """Example 3: Batch process multiple images"""
    print("\n" + "=" * 60)
    print("Example 3: Batch Processing")
    print("=" * 60)
    
    try:
        # Find all images in folder
        image_paths = find_images_in_folder("images/")
        
        if len(image_paths) == 0:
            print("No images found in 'images/' folder!")
            return
        
        print(f"Found {len(image_paths)} images")
        
        # Initialize embedder
        embedder = ImageEmbedder(model_name='clip')
        
        # Extract embeddings for all images
        print("\nExtracting embeddings...")
        embeddings = embedder.get_batch_embeddings(image_paths)
        
        print(f"✓ Extracted embeddings: {embeddings.shape}")
        print(f"  - {len(image_paths)} images")
        print(f"  - {embeddings.shape[1]} dimensions per embedding")
        
        # Compute pairwise similarities
        print("\nComputing pairwise similarities...")
        embeddings_norm = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
        similarity_matrix = np.dot(embeddings_norm, embeddings_norm.T)
        
        # Find most similar pair (excluding self-similarity)
        np.fill_diagonal(similarity_matrix, -1)
        max_idx = np.unravel_index(similarity_matrix.argmax(), similarity_matrix.shape)
        max_similarity = similarity_matrix[max_idx]
        
        print(f"\nMost similar pair:")
        print(f"  Image 1: {image_paths[max_idx[0]]}")
        print(f"  Image 2: {image_paths[max_idx[1]]}")
        print(f"  Similarity: {max_similarity:.4f}")
        
    except Exception as e:
        print(f"Error: {e}")


def example_4_compare_models():
    """Example 4: Compare CLIP vs ResNet50"""
    print("\n" + "=" * 60)
    print("Example 4: Compare CLIP vs ResNet50")
    print("=" * 60)
    
    try:
        # Find images
        image_paths = find_images_in_folder("images/")
        
        if len(image_paths) < 2:
            print("Need at least 2 images in 'images/' folder!")
            return
        
        # Initialize both models
        print("\nInitializing models...")
        embedder_clip = ImageEmbedder(model_name='clip')
        embedder_resnet = ImageEmbedder(model_name='resnet50')
        
        # Use first two images
        img1 = image_paths[0]
        img2 = image_paths[1]
        
        print(f"\nComparing similarity between:")
        print(f"  Image 1: {img1}")
        print(f"  Image 2: {img2}")
        
        # Extract embeddings
        clip_emb1 = embedder_clip.get_embedding(img1)
        clip_emb2 = embedder_clip.get_embedding(img2)
        
        resnet_emb1 = embedder_resnet.get_embedding(img1)
        resnet_emb2 = embedder_resnet.get_embedding(img2)
        
        # Calculate similarities
        clip_sim = cosine_similarity(clip_emb1, clip_emb2)
        resnet_sim = cosine_similarity(resnet_emb1, resnet_emb2)
        
        print(f"\nResults:")
        print(f"  CLIP similarity:    {clip_sim:.4f}")
        print(f"  ResNet50 similarity: {resnet_sim:.4f}")
        print(f"\n💡 CLIP focuses on semantic content, ResNet on visual patterns")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("IMAGE SIMILARITY SEARCH - EXAMPLE USAGE")
    print("=" * 60)
    print("\nThis script demonstrates how to use the image similarity tools.")
    print("Make sure to add some images to the 'images/' folder first!\n")
    
    # Run examples
    examples = [
        example_1_basic_similarity,
        example_2_find_similar_images,
        example_3_batch_processing,
        example_4_compare_models
    ]
    
    for i, example_func in enumerate(examples, 1):
        try:
            example_func()
        except Exception as e:
            print(f"\n⚠️ Example {i} failed: {e}")
        print()
    
    print("=" * 60)
    print("Examples completed!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Add your images to the 'images/' folder")
    print("2. Run: python find_similar.py --reference images/ref.jpg --folder images/ --top 5")
    print("3. Open image_similarity.ipynb for interactive exploration")


if __name__ == "__main__":
    main()

