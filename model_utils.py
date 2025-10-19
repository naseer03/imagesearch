"""
Model utilities for image similarity search using deep learning.
Supports CLIP and ResNet50 models for feature extraction.
"""

import torch
import torch.nn as nn
from torchvision import models, transforms
from transformers import CLIPProcessor, CLIPModel
from PIL import Image
import numpy as np
from typing import Union, List, Tuple
import os


class ImageEmbedder:
    """
    A unified interface for extracting image embeddings using different models.
    Supports CLIP (OpenAI) and ResNet50.
    """
    
    def __init__(self, model_name: str = 'clip', device: str = None):
        """
        Initialize the image embedder.
        
        Args:
            model_name: Either 'clip' or 'resnet50'
            device: Device to use ('cuda', 'cpu', or None for auto-detect)
        """
        self.model_name = model_name.lower()
        self.device = device if device else ('cuda' if torch.cuda.is_available() else 'cpu')
        
        print(f"Initializing {model_name} model on {self.device}...")
        
        if self.model_name == 'clip':
            self._init_clip()
        elif self.model_name == 'resnet50':
            self._init_resnet()
        else:
            raise ValueError(f"Unknown model: {model_name}. Use 'clip' or 'resnet50'")
        
        print(f"[OK] Model loaded successfully on {self.device}")
    
    def _init_clip(self):
        """Initialize CLIP model and processor."""
        self.model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
        self.processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
        self.model.to(self.device)
        self.model.eval()
    
    def _init_resnet(self):
        """Initialize ResNet50 model with pretrained ImageNet weights."""
        # Load pretrained ResNet50
        resnet = models.resnet50(pretrained=True)
        # Remove the final classification layer to get embeddings
        self.model = nn.Sequential(*list(resnet.children())[:-1])
        self.model.to(self.device)
        self.model.eval()
        
        # Standard ImageNet preprocessing
        self.transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406],
                               std=[0.229, 0.224, 0.225])
        ])
    
    def load_image(self, image_path: str) -> Image.Image:
        """
        Load an image from disk.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            PIL Image object
        """
        try:
            image = Image.open(image_path).convert('RGB')
            return image
        except Exception as e:
            raise ValueError(f"Error loading image {image_path}: {str(e)}")
    
    def get_embedding(self, image: Union[str, Image.Image]) -> np.ndarray:
        """
        Extract embedding from an image.
        
        Args:
            image: Either a file path (str) or PIL Image object
            
        Returns:
            Normalized embedding as numpy array
        """
        if isinstance(image, str):
            image = self.load_image(image)
        
        if self.model_name == 'clip':
            return self._get_clip_embedding(image)
        elif self.model_name == 'resnet50':
            return self._get_resnet_embedding(image)
    
    def _get_clip_embedding(self, image: Image.Image) -> np.ndarray:
        """Extract embedding using CLIP model."""
        inputs = self.processor(images=image, return_tensors="pt")
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        with torch.no_grad():
            image_features = self.model.get_image_features(**inputs)
            # Normalize the embedding
            image_features = image_features / image_features.norm(dim=-1, keepdim=True)
        
        return image_features.cpu().numpy().flatten()
    
    def _get_resnet_embedding(self, image: Image.Image) -> np.ndarray:
        """Extract embedding using ResNet50 model."""
        # Preprocess the image
        image_tensor = self.transform(image).unsqueeze(0).to(self.device)
        
        with torch.no_grad():
            embedding = self.model(image_tensor)
            embedding = embedding.flatten()
            # Normalize the embedding
            embedding = embedding / embedding.norm()
        
        return embedding.cpu().numpy()
    
    def get_batch_embeddings(self, image_paths: List[str]) -> np.ndarray:
        """
        Extract embeddings for a batch of images.
        
        Args:
            image_paths: List of image file paths
            
        Returns:
            2D numpy array of embeddings (num_images x embedding_dim)
        """
        embeddings = []
        for img_path in image_paths:
            emb = self.get_embedding(img_path)
            embeddings.append(emb)
        
        return np.array(embeddings)


def cosine_similarity(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two embeddings.
    
    Args:
        embedding1: First embedding vector
        embedding2: Second embedding vector
        
    Returns:
        Cosine similarity score (0 to 1, where 1 is most similar)
    """
    # Ensure embeddings are normalized
    embedding1 = embedding1 / np.linalg.norm(embedding1)
    embedding2 = embedding2 / np.linalg.norm(embedding2)
    
    return np.dot(embedding1, embedding2)


def compute_similarity_matrix(query_embedding: np.ndarray, 
                             embeddings: np.ndarray) -> np.ndarray:
    """
    Compute cosine similarity between a query and multiple embeddings.
    
    Args:
        query_embedding: Single query embedding (1D array)
        embeddings: Multiple embeddings (2D array: num_images x embedding_dim)
        
    Returns:
        Array of similarity scores
    """
    # Normalize embeddings
    query_norm = query_embedding / np.linalg.norm(query_embedding)
    embeddings_norm = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
    
    # Compute similarities
    similarities = np.dot(embeddings_norm, query_norm)
    
    return similarities


def get_top_k_similar(query_embedding: np.ndarray, 
                     embeddings: np.ndarray, 
                     k: int = 5) -> Tuple[np.ndarray, np.ndarray]:
    """
    Find top-k most similar embeddings.
    
    Args:
        query_embedding: Query embedding
        embeddings: Database of embeddings
        k: Number of top results to return
        
    Returns:
        Tuple of (top_k_indices, top_k_scores)
    """
    similarities = compute_similarity_matrix(query_embedding, embeddings)
    
    # Get top k indices (sorted in descending order)
    top_k_indices = np.argsort(similarities)[::-1][:k]
    top_k_scores = similarities[top_k_indices]
    
    return top_k_indices, top_k_scores


def get_supported_image_extensions() -> List[str]:
    """
    Get list of supported image file extensions.
    
    Returns:
        List of supported extensions
    """
    return ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp']


def find_images_in_folder(folder_path: str) -> List[str]:
    """
    Find all image files in a folder.
    
    Args:
        folder_path: Path to the folder containing images
        
    Returns:
        List of image file paths
    """
    supported_extensions = get_supported_image_extensions()
    image_files = []
    
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            _, ext = os.path.splitext(filename.lower())
            if ext in supported_extensions:
                image_files.append(file_path)
    
    return sorted(image_files)

