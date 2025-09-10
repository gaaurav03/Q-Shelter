"""
Data Simulator for Project Q-SHELTER
=====================================

This module simulates the disaster environment data including:
- Key locations in a fictional disaster zone
- Simulated social media aid requests
- Mock satellite images for damage assessment
"""

import random
import json
from PIL import Image, ImageDraw
import numpy as np
import os

# Define 5 key locations in a fictional disaster zone (lat, lon coordinates)
# Using coordinates around a fictional city center
DISASTER_LOCATIONS = {
    "warehouse": {
        "id": 0,
        "name": "Emergency Warehouse",
        "lat": 40.7589,
        "lon": -73.9851,
        "type": "warehouse",
        "description": "Central supply depot for disaster relief"
    },
    "city_hall": {
        "id": 1,
        "name": "City Hall",
        "lat": 40.7614,
        "lon": -73.9776,
        "type": "government",
        "description": "Emergency coordination center"
    },
    "central_park": {
        "id": 2,
        "name": "Central Park",
        "lat": 40.7649,
        "lon": -73.9808,
        "type": "shelter",
        "description": "Temporary evacuation shelter"
    },
    "hospital_north": {
        "id": 3,
        "name": "North General Hospital",
        "lat": 40.7505,
        "lon": -73.9934,
        "type": "medical",
        "description": "Primary medical facility"
    },
    "river_bridge": {
        "id": 4,
        "name": "East River Bridge",
        "lat": 40.7505,
        "lon": -73.9688,
        "type": "infrastructure",
        "description": "Critical transport route"
    },
    "downtown_plaza": {
        "id": 5,
        "name": "Downtown Plaza",
        "lat": 40.7505,
        "lon": -73.9851,
        "type": "public",
        "description": "Public gathering area"
    }
}

def generate_aid_requests():
    """
    Generate simulated social media aid requests for the disaster response.
    
    Returns:
        list: List of aid request dictionaries
    """
    
    # Template aid requests with different urgency levels
    request_templates = [
        {
            "text": "Stranded family needs water and medical supplies at {location}. Please help! #disaster #emergency",
            "urgency": "high",
            "category": "medical"
        },
        {
            "text": "Blocked road at {location}, emergency vehicles can't pass. Need immediate clearing #infrastructure",
            "urgency": "critical",
            "category": "infrastructure"
        },
        {
            "text": "Power outage affecting {location} area. Generators needed for elderly residents #power",
            "urgency": "medium",
            "category": "utilities"
        },
        {
            "text": "Evacuees gathering at {location}, need food and shelter supplies #shelter",
            "urgency": "high",
            "category": "shelter"
        },
        {
            "text": "Injured person at {location}, ambulance access blocked by debris #medical",
            "urgency": "critical",
            "category": "medical"
        },
        {
            "text": "Communication tower down near {location}, backup communications needed #communications",
            "urgency": "medium",
            "category": "communications"
        },
        {
            "text": "Water contamination reported in {location} district, need clean water supply #water",
            "urgency": "high",
            "category": "water"
        },
        {
            "text": "Building collapse at {location}, search and rescue teams needed urgently #rescue",
            "urgency": "critical",
            "category": "rescue"
        }
    ]
    
    aid_requests = []
    location_names = [loc["name"] for loc in DISASTER_LOCATIONS.values() if loc["name"] != "Emergency Warehouse"]
    
    # Generate 8-10 requests
    for i in range(8):
        template = random.choice(request_templates)
        location_name = random.choice(location_names)
        
        # Find the location ID for the selected location
        location_id = None
        for loc_id, loc_data in DISASTER_LOCATIONS.items():
            if loc_data["name"] == location_name:
                location_id = loc_data["id"]
                break
        
        request = {
            "id": f"REQ_{i+1:03d}",
            "text": template["text"].format(location=location_name),
            "location": location_name,
            "location_id": location_id,
            "lat": DISASTER_LOCATIONS[list(DISASTER_LOCATIONS.keys())[location_id]]["lat"] + random.uniform(-0.002, 0.002),
            "lon": DISASTER_LOCATIONS[list(DISASTER_LOCATIONS.keys())[location_id]]["lon"] + random.uniform(-0.002, 0.002),
            "urgency": template["urgency"],
            "category": template["category"],
            "timestamp": f"2024-09-10T{random.randint(8, 23):02d}:{random.randint(0, 59):02d}:00Z",
            "resolved": random.choice([True, False, False, False])  # Most requests unresolved
        }
        aid_requests.append(request)
    
    return aid_requests

def create_mock_satellite_image(image_type="mixed", size=(224, 224)):
    """
    Create a mock satellite image for damage assessment testing.
    
    Args:
        image_type (str): Type of image - "green" (low damage), "grey" (medium), 
                         "red" (high damage), or "mixed" (random)
        size (tuple): Image dimensions
    
    Returns:
        PIL.Image: Generated satellite image
    """
    
    # Create a new RGB image
    img = Image.new('RGB', size, color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    if image_type == "mixed":
        image_type = random.choice(["green", "grey", "red"])
    
    if image_type == "green":
        # Simulate healthy vegetation (low damage)
        base_color = (34, 139, 34)  # Forest green
        for _ in range(50):
            x = random.randint(0, size[0])
            y = random.randint(0, size[1])
            radius = random.randint(10, 30)
            color_variation = tuple([max(0, min(255, c + random.randint(-30, 30))) for c in base_color])
            draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=color_variation)
    
    elif image_type == "grey":
        # Simulate concrete/asphalt (medium damage)
        base_color = (128, 128, 128)  # Grey
        for _ in range(40):
            x = random.randint(0, size[0])
            y = random.randint(0, size[1])
            width = random.randint(20, 60)
            height = random.randint(20, 60)
            color_variation = tuple([max(0, min(255, c + random.randint(-40, 40))) for c in base_color])
            draw.rectangle([x, y, x+width, y+height], fill=color_variation)
    
    elif image_type == "red":
        # Simulate fire/destruction (high damage)
        base_colors = [(139, 0, 0), (255, 69, 0), (255, 140, 0)]  # Dark red, red-orange, orange
        for _ in range(60):
            x = random.randint(0, size[0])
            y = random.randint(0, size[1])
            radius = random.randint(8, 25)
            base_color = random.choice(base_colors)
            color_variation = tuple([max(0, min(255, c + random.randint(-20, 20))) for c in base_color])
            draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=color_variation)
    
    return img

def save_sample_satellite_images():
    """
    Save sample satellite images to the images directory.
    """
    os.makedirs("images", exist_ok=True)
    
    # Create sample images of each type
    image_types = ["green", "grey", "red"]
    for img_type in image_types:
        img = create_mock_satellite_image(img_type)
        img.save(f"images/satellite_{img_type}.png")
        print(f"Saved sample image: images/satellite_{img_type}.png")

def get_locations():
    """
    Get all disaster zone locations.
    
    Returns:
        dict: Dictionary of all locations
    """
    return DISASTER_LOCATIONS

def get_warehouse_location():
    """
    Get the warehouse (depot) location specifically.
    
    Returns:
        dict: Warehouse location data
    """
    return DISASTER_LOCATIONS["warehouse"]

def get_delivery_points():
    """
    Get all delivery points (excluding warehouse).
    
    Returns:
        dict: Dictionary of delivery point locations
    """
    return {k: v for k, v in DISASTER_LOCATIONS.items() if k != "warehouse"}

def calculate_distance_matrix():
    """
    Calculate a simplified distance matrix between all locations.
    For the PoC, we'll use simplified Euclidean distances.
    
    Returns:
        list: 6x6 distance matrix
    """
    locations = list(DISASTER_LOCATIONS.values())
    n = len(locations)
    distance_matrix = [[0.0 for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            if i != j:
                lat1, lon1 = locations[i]["lat"], locations[i]["lon"]
                lat2, lon2 = locations[j]["lat"], locations[j]["lon"]
                
                # Simplified distance calculation (Euclidean approximation)
                # In a real application, you'd use Haversine formula
                distance = ((lat2 - lat1) ** 2 + (lon2 - lon1) ** 2) ** 0.5
                distance_matrix[i][j] = round(distance * 100, 2)  # Scale and round
    
    return distance_matrix

if __name__ == "__main__":
    # Demo the data simulator
    print("Project Q-SHELTER Data Simulator")
    print("=================================")
    
    print("\n1. Disaster Zone Locations:")
    for loc_key, loc_data in DISASTER_LOCATIONS.items():
        print(f"   {loc_data['name']} ({loc_data['type']}) - {loc_data['lat']}, {loc_data['lon']}")
    
    print("\n2. Generated Aid Requests:")
    aid_requests = generate_aid_requests()
    for req in aid_requests[:3]:  # Show first 3
        print(f"   {req['id']}: {req['text'][:60]}...")
        print(f"      Location: {req['location']}, Urgency: {req['urgency']}, Resolved: {req['resolved']}")
    
    print(f"\n   Total aid requests generated: {len(aid_requests)}")
    
    print("\n3. Creating sample satellite images...")
    save_sample_satellite_images()
    
    print("\n4. Distance Matrix (simplified):")
    distances = calculate_distance_matrix()
    print("   Warehouse to delivery points:")
    for i, loc in enumerate(get_delivery_points().values()):
        print(f"   -> {loc['name']}: {distances[0][i+1]:.2f} units")
