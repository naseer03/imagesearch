"""
Image Similarity Finder using Deep Learning

This script finds visually similar images using deep learning embeddings.
Supports CLIP and ResNet50 models with FAISS for efficient similarity search.
"""

import argparse
import os
import pickle
import time
from pathlib import Path
from typing import List, Tuple, Dict
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from tqdm import tqdm

# Import model utilities
from model_utils import (
    ImageEmbedder,
    find_images_in_folder,
    compute_similarity_matrix
)

# Optional FAISS support
try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False
    print("Warning: FAISS not installed. Using numpy for similarity search.")
    print("For faster search on large datasets, install FAISS: pip install faiss-cpu")


class ImageSimilaritySearcher:
    """
    Main class for image similarity search with caching and FAISS support.
    """
    
    def __init__(self, model_name: str = 'clip', use_faiss: bool = True, device: str = None):
        """
        Initialize the similarity searcher.
        
        Args:
            model_name: 'clip' or 'resnet50'
            use_faiss: Whether to use FAISS for fast search
            device: Device to use for model
        """
        self.embedder = ImageEmbedder(model_name=model_name, device=device)
        self.use_faiss = use_faiss and FAISS_AVAILABLE
        self.embeddings = None
        self.image_paths = None
        self.index = None
        
    def get_cache_path(self, folder_path: str, model_name: str) -> str:
        """Generate cache file path for embeddings."""
        folder_name = Path(folder_path).name
        cache_dir = Path("embeddings")
        cache_dir.mkdir(exist_ok=True)
        return cache_dir / f"embeddings_{folder_name}_{model_name}.pkl"
    
    def load_or_compute_embeddings(self, folder_path: str, force_recompute: bool = False) -> Tuple[np.ndarray, List[str]]:
        """
        Load embeddings from cache or compute them.
        
        Args:
            folder_path: Path to folder containing images
            force_recompute: Force recomputation even if cache exists
            
        Returns:
            Tuple of (embeddings array, list of image paths)
        """
        cache_path = self.get_cache_path(folder_path, self.embedder.model_name)
        
        # Find all images in folder
        image_paths = find_images_in_folder(folder_path)
        
        if not image_paths:
            raise ValueError(f"No images found in {folder_path}")
        
        print(f"Found {len(image_paths)} images in {folder_path}")
        
        # Try to load from cache
        if cache_path.exists() and not force_recompute:
            try:
                print(f"Loading cached embeddings from {cache_path}...")
                with open(cache_path, 'rb') as f:
                    cache_data = pickle.load(f)
                
                cached_paths = cache_data['image_paths']
                cached_embeddings = cache_data['embeddings']
                
                # Check if cached data matches current images
                if set(cached_paths) == set(image_paths):
                    print("[OK] Cache is valid and up-to-date")
                    return cached_embeddings, cached_paths
                else:
                    print("Cache is outdated. Recomputing embeddings...")
            except Exception as e:
                print(f"Error loading cache: {e}. Recomputing embeddings...")
        
        # Compute embeddings
        print("Computing embeddings for all images...")
        embeddings = []
        
        for img_path in tqdm(image_paths, desc="Processing images"):
            try:
                embedding = self.embedder.get_embedding(img_path)
                embeddings.append(embedding)
            except Exception as e:
                print(f"Error processing {img_path}: {e}")
                continue
        
        embeddings = np.array(embeddings)
        
        # Save to cache
        print(f"Saving embeddings to cache: {cache_path}")
        cache_data = {
            'embeddings': embeddings,
            'image_paths': image_paths,
            'model_name': self.embedder.model_name
        }
        with open(cache_path, 'wb') as f:
            pickle.dump(cache_data, f)
        
        return embeddings, image_paths
    
    def build_faiss_index(self, embeddings: np.ndarray):
        """
        Build FAISS index for fast similarity search.
        
        Args:
            embeddings: Array of embeddings
        """
        if not self.use_faiss:
            return
        
        print("Building FAISS index...")
        embedding_dim = embeddings.shape[1]
        
        # Use IndexFlatIP for inner product (cosine similarity with normalized vectors)
        self.index = faiss.IndexFlatIP(embedding_dim)
        
        # Normalize embeddings for cosine similarity
        embeddings_normalized = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
        
        # Add to index
        self.index.add(embeddings_normalized.astype('float32'))
        print(f"[OK] FAISS index built with {self.index.ntotal} vectors")
    
    def search_similar(self, reference_image: str, folder_path: str, 
                      top_k: int = 5, force_recompute: bool = False) -> Tuple[List[str], List[float]]:
        """
        Search for similar images.
        
        Args:
            reference_image: Path to reference image
            folder_path: Path to folder with images to search
            top_k: Number of top results to return
            force_recompute: Force recomputation of embeddings
            
        Returns:
            Tuple of (list of similar image paths, list of similarity scores)
        """
        print(f"\n{'='*60}")
        print(f"Searching for images similar to: {reference_image}")
        print(f"{'='*60}\n")
        
        # Load or compute embeddings for the folder
        self.embeddings, self.image_paths = self.load_or_compute_embeddings(
            folder_path, force_recompute
        )
        
        # Get embedding for reference image
        print("\nProcessing reference image...")
        ref_embedding = self.embedder.get_embedding(reference_image)
        ref_embedding = ref_embedding.reshape(1, -1)
        
        # Perform search
        if self.use_faiss:
            # Build FAISS index if not already built
            if self.index is None:
                self.build_faiss_index(self.embeddings)
            
            # Normalize query embedding
            ref_normalized = ref_embedding / np.linalg.norm(ref_embedding)
            
            # Search using FAISS
            similarities, indices = self.index.search(ref_normalized.astype('float32'), top_k)
            indices = indices[0]
            similarities = similarities[0]
        else:
            # Use numpy-based search
            print("Performing similarity search...")
            similarities = compute_similarity_matrix(ref_embedding.flatten(), self.embeddings)
            indices = np.argsort(similarities)[::-1][:top_k]
            similarities = similarities[indices]
        
        # Get results
        similar_paths = [self.image_paths[i] for i in indices]
        scores = similarities.tolist()
        
        return similar_paths, scores
    
    def print_results(self, similar_paths: List[str], scores: List[float]):
        """Print search results to console."""
        print(f"\n{'='*60}")
        print("Top Similar Images:")
        print(f"{'='*60}")
        
        for i, (path, score) in enumerate(zip(similar_paths, scores), 1):
            filename = Path(path).name
            print(f"{i}. {filename}")
            print(f"   Similarity: {score:.4f}")
            print(f"   Path: {path}")
            print()


def visualize_results(reference_image: str, similar_paths: List[str], 
                     scores: List[float], save_path: str = None):
    """
    Visualize reference image and top similar images in a collage.
    
    Args:
        reference_image: Path to reference image
        similar_paths: List of similar image paths
        scores: List of similarity scores
        save_path: Optional path to save the visualization
    """
    num_results = len(similar_paths)
    
    # Create figure with subplots
    fig, axes = plt.subplots(1, num_results + 1, figsize=(3 * (num_results + 1), 4))
    
    if num_results == 0:
        axes = [axes]
    
    # Display reference image
    ref_img = Image.open(reference_image)
    axes[0].imshow(ref_img)
    axes[0].set_title("Reference Image", fontsize=12, fontweight='bold')
    axes[0].axis('off')
    
    # Display similar images
    for i, (path, score) in enumerate(zip(similar_paths, scores), 1):
        try:
            img = Image.open(path)
            axes[i].imshow(img)
            axes[i].set_title(f"#{i}\nSimilarity: {score:.3f}", fontsize=10)
            axes[i].axis('off')
        except Exception as e:
            axes[i].text(0.5, 0.5, f"Error loading\n{Path(path).name}", 
                        ha='center', va='center')
            axes[i].axis('off')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"\n✓ Visualization saved to: {save_path}")
    
    plt.show()


def main():
    """Main function with CLI interface."""
    parser = argparse.ArgumentParser(
        description="Find visually similar images using deep learning embeddings",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python find_similar.py --reference ref.jpg --folder images/ --top 5
  python find_similar.py --reference ref.jpg --folder images/ --model resnet50 --top 10
  python find_similar.py --reference ref.jpg --folder images/ --no-faiss --force-recompute
        """
    )
    
    parser.add_argument('--reference', '-r', type=str, required=True,
                       help='Path to reference image')
    parser.add_argument('--folder', '-f', type=str, required=True,
                       help='Path to folder containing images to search')
    parser.add_argument('--top', '-k', type=int, default=5,
                       help='Number of top similar images to return (default: 5)')
    parser.add_argument('--model', '-m', type=str, default='clip',
                       choices=['clip', 'resnet50'],
                       help='Model to use for embeddings (default: clip)')
    parser.add_argument('--device', '-d', type=str, default=None,
                       help='Device to use: cuda or cpu (default: auto-detect)')
    parser.add_argument('--no-faiss', action='store_true',
                       help='Disable FAISS and use numpy for search')
    parser.add_argument('--force-recompute', action='store_true',
                       help='Force recomputation of embeddings (ignore cache)')
    parser.add_argument('--no-visualization', action='store_true',
                       help='Skip visualization of results')
    parser.add_argument('--save-viz', type=str, default=None,
                       help='Save visualization to specified path')
    
    args = parser.parse_args()
    
    # Validate inputs
    if not os.path.exists(args.reference):
        print(f"Error: Reference image not found: {args.reference}")
        return
    
    if not os.path.isdir(args.folder):
        print(f"Error: Folder not found: {args.folder}")
        return
    
    # Initialize searcher
    print(f"Initializing Image Similarity Searcher")
    print(f"Model: {args.model}")
    print(f"FAISS: {'Enabled' if not args.no_faiss else 'Disabled'}")
    print()
    
    start_time = time.time()
    
    searcher = ImageSimilaritySearcher(
        model_name=args.model,
        use_faiss=not args.no_faiss,
        device=args.device
    )
    
    # Search for similar images
    similar_paths, scores = searcher.search_similar(
        reference_image=args.reference,
        folder_path=args.folder,
        top_k=args.top,
        force_recompute=args.force_recompute
    )
    
    # Print results
    searcher.print_results(similar_paths, scores)
    
    elapsed_time = time.time() - start_time
    print(f"Total time: {elapsed_time:.2f} seconds")
    
    # Visualize results
    if not args.no_visualization:
        print("\nGenerating visualization...")
        visualize_results(args.reference, similar_paths, scores, args.save_viz)


if __name__ == "__main__":
    main()

