"""
AI Damage Assessment Module for Project Q-SHELTER
=================================================

This module provides mock AI-powered damage assessment from satellite imagery.
For the PoC, it analyzes the average color composition of images to classify damage levels:
- Green (vegetation) = Low Damage
- Grey (concrete/urban) = Medium Damage  
- Red/Orange (fire/destruction) = High Damage

In a real implementation, this would use a trained CNN model on actual satellite imagery.
"""

import numpy as np
from PIL import Image
import io
import base64
from typing import Tuple, Dict

def analyze_image_colors(image: Image.Image) -> Dict[str, float]:
    """
    Analyze the color composition of an image.
    
    Args:
        image (PIL.Image): Input image to analyze
    
    Returns:
        dict: Color composition percentages
    """
    
    # Convert to numpy array
    img_array = np.array(image)
    
    # Calculate average RGB values
    avg_red = np.mean(img_array[:, :, 0])
    avg_green = np.mean(img_array[:, :, 1]) 
    avg_blue = np.mean(img_array[:, :, 2])
    
    # Calculate color dominance scores
    total = avg_red + avg_green + avg_blue
    red_ratio = avg_red / total if total > 0 else 0
    green_ratio = avg_green / total if total > 0 else 0
    blue_ratio = avg_blue / total if total > 0 else 0
    
    # Calculate grayscale tendency (how uniform are the RGB values)
    rgb_variance = np.var([avg_red, avg_green, avg_blue])
    grayscale_score = 1.0 / (1.0 + rgb_variance / 100.0)  # Normalize
    
    return {
        "red_ratio": red_ratio,
        "green_ratio": green_ratio,
        "blue_ratio": blue_ratio,
        "avg_red": avg_red,
        "avg_green": avg_green,
        "avg_blue": avg_blue,
        "grayscale_score": grayscale_score
    }

def classify_damage(image_path: str) -> Tuple[str, float, Dict]:
    """
    Classify damage level from satellite image based on color analysis.
    
    This is a mock CNN implementation that uses color analysis as a proxy for damage assessment.
    In a real system, this would be replaced with a trained neural network.
    
    Args:
        image_path (str): Path to the satellite image file
    
    Returns:
        tuple: (damage_classification, confidence_score, analysis_details)
    """
    
    try:
        # Load the image
        image = Image.open(image_path)
        
        # Ensure image is in RGB mode
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Analyze color composition
        color_analysis = analyze_image_colors(image)
        
        # Mock CNN decision logic based on color analysis
        red_ratio = color_analysis["red_ratio"]
        green_ratio = color_analysis["green_ratio"]
        grayscale_score = color_analysis["grayscale_score"]
        avg_red = color_analysis["avg_red"]
        avg_green = color_analysis["avg_green"]
        
        # Classification logic
        if green_ratio > 0.4 and avg_green > 100:
            # Predominantly green = healthy vegetation = low damage
            damage_class = "Low Damage"
            base_confidence = 0.85 + (green_ratio - 0.4) * 0.3
            
        elif grayscale_score > 0.7 and avg_green < 150 and avg_red < 150:
            # High grayscale = urban/concrete = medium damage
            damage_class = "Medium Damage"
            base_confidence = 0.80 + grayscale_score * 0.15
            
        elif red_ratio > 0.35 or avg_red > 120:
            # High red content = fire/destruction = high damage
            damage_class = "High Damage"
            base_confidence = 0.88 + (red_ratio - 0.35) * 0.2 if red_ratio > 0.35 else 0.88
            
        else:
            # Mixed or unclear = medium damage (default)
            damage_class = "Medium Damage"
            base_confidence = 0.75
        
        # Add some realistic variance to confidence
        confidence = min(0.98, max(0.65, base_confidence + np.random.normal(0, 0.05)))
        
        # Additional analysis details for debugging/transparency
        analysis_details = {
            "color_analysis": color_analysis,
            "classification_reasoning": _get_classification_reasoning(
                damage_class, red_ratio, green_ratio, grayscale_score
            ),
            "image_size": image.size,
            "image_mode": image.mode
        }
        
        return damage_class, confidence, analysis_details
        
    except Exception as e:
        # Handle errors gracefully
        return "Error", 0.0, {"error": str(e)}

def classify_damage_from_pil(image: Image.Image) -> Tuple[str, float, Dict]:
    """
    Classify damage level from a PIL Image object directly.
    
    Args:
        image (PIL.Image): PIL Image object to analyze
    
    Returns:
        tuple: (damage_classification, confidence_score, analysis_details)
    """
    
    try:
        # Ensure image is in RGB mode
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Analyze color composition
        color_analysis = analyze_image_colors(image)
        
        # Mock CNN decision logic (same as above)
        red_ratio = color_analysis["red_ratio"]
        green_ratio = color_analysis["green_ratio"]
        grayscale_score = color_analysis["grayscale_score"]
        avg_red = color_analysis["avg_red"]
        avg_green = color_analysis["avg_green"]
        
        # Classification logic
        if green_ratio > 0.4 and avg_green > 100:
            damage_class = "Low Damage"
            base_confidence = 0.85 + (green_ratio - 0.4) * 0.3
        elif grayscale_score > 0.7 and avg_green < 150 and avg_red < 150:
            damage_class = "Medium Damage"
            base_confidence = 0.80 + grayscale_score * 0.15
        elif red_ratio > 0.35 or avg_red > 120:
            damage_class = "High Damage"
            base_confidence = 0.88 + (red_ratio - 0.35) * 0.2 if red_ratio > 0.35 else 0.88
        else:
            damage_class = "Medium Damage"
            base_confidence = 0.75
        
        # Add variance to confidence
        confidence = min(0.98, max(0.65, base_confidence + np.random.normal(0, 0.05)))
        
        analysis_details = {
            "color_analysis": color_analysis,
            "classification_reasoning": _get_classification_reasoning(
                damage_class, red_ratio, green_ratio, grayscale_score
            ),
            "image_size": image.size,
            "image_mode": image.mode
        }
        
        return damage_class, confidence, analysis_details
        
    except Exception as e:
        return "Error", 0.0, {"error": str(e)}

def _get_classification_reasoning(damage_class: str, red_ratio: float, 
                                green_ratio: float, grayscale_score: float) -> str:
    """
    Generate human-readable reasoning for the classification decision.
    
    Args:
        damage_class (str): The predicted damage class
        red_ratio (float): Red color ratio
        green_ratio (float): Green color ratio
        grayscale_score (float): Grayscale uniformity score
    
    Returns:
        str: Human-readable reasoning
    """
    
    if damage_class == "Low Damage":
        return (f"High vegetation content detected (green ratio: {green_ratio:.2f}). "
                f"Indicates healthy natural areas with minimal structural damage.")
    
    elif damage_class == "Medium Damage":
        if grayscale_score > 0.7:
            return (f"Uniform gray coloring detected (grayscale score: {grayscale_score:.2f}). "
                    f"Suggests urban/concrete areas with moderate infrastructure damage.")
        else:
            return (f"Mixed color patterns suggest moderate damage levels. "
                    f"Requires further investigation.")
    
    else:  # High Damage
        return (f"High red content detected (red ratio: {red_ratio:.2f}). "
                f"Indicates fire damage, debris, or severe structural destruction.")

def get_damage_recommendations(damage_class: str, confidence: float) -> Dict[str, any]:
    """
    Get recommended actions based on damage assessment results.
    
    Args:
        damage_class (str): Assessed damage level
        confidence (float): Confidence score
    
    Returns:
        dict: Recommended actions and priorities
    """
    
    recommendations = {
        "Low Damage": {
            "priority": "Low",
            "actions": [
                "Continue monitoring for changes",
                "Maintain normal operations",
                "Consider for future development planning"
            ],
            "resources_needed": ["Monitoring equipment", "Survey teams"],
            "timeline": "Non-urgent"
        },
        
        "Medium Damage": {
            "priority": "Medium",
            "actions": [
                "Deploy assessment teams for detailed evaluation",
                "Prepare infrastructure repair resources",
                "Establish temporary services if needed"
            ],
            "resources_needed": ["Engineering teams", "Repair equipment", "Temporary infrastructure"],
            "timeline": "24-48 hours"
        },
        
        "High Damage": {
            "priority": "Critical",
            "actions": [
                "Immediate evacuation if populated areas",
                "Deploy emergency response teams",
                "Establish emergency shelters and services",
                "Begin search and rescue operations"
            ],
            "resources_needed": ["Emergency responders", "Medical teams", "Heavy equipment", "Shelters"],
            "timeline": "Immediate (< 2 hours)"
        }
    }
    
    base_rec = recommendations.get(damage_class, recommendations["Medium Damage"])
    
    # Adjust based on confidence level
    if confidence < 0.75:
        base_rec["actions"].append("Verify assessment with additional imagery or ground teams")
        base_rec["note"] = f"Low confidence ({confidence:.1%}) - verification recommended"
    
    return base_rec

if __name__ == "__main__":
    # Demo the AI damage assessment
    print("Project Q-SHELTER AI Damage Assessment")
    print("=====================================")
    
    # Test with sample images if they exist
    import os
    from data_simulator import save_sample_satellite_images
    
    # Create sample images
    print("\\n1. Creating sample satellite images for testing...")
    save_sample_satellite_images()
    
    # Test classification on each sample
    sample_images = ["images/satellite_green.png", "images/satellite_grey.png", "images/satellite_red.png"]
    
    print("\\n2. Testing AI damage classification:")
    for img_path in sample_images:
        if os.path.exists(img_path):
            print(f"\\n   Analyzing: {img_path}")
            damage_class, confidence, details = classify_damage(img_path)
            
            print(f"   Damage Level: {damage_class}")
            print(f"   Confidence: {confidence:.1%}")
            print(f"   Reasoning: {details['classification_reasoning']}")
            
            # Get recommendations
            recommendations = get_damage_recommendations(damage_class, confidence)
            print(f"   Priority: {recommendations['priority']}")
            print(f"   Actions: {', '.join(recommendations['actions'][:2])}...")
        else:
            print(f"   Warning: {img_path} not found")
    
    print("\\n3. AI Assessment Module Ready for Integration!")
