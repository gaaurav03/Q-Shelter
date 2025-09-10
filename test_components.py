"""
Test script for Project Q-SHELTER components
============================================

This script tests that all modules work correctly together.
"""

def test_data_simulator():
    """Test the data simulator module."""
    print("Testing Data Simulator...")
    from data_simulator import get_locations, generate_aid_requests, calculate_distance_matrix, create_mock_satellite_image
    
    # Test location data
    locations = get_locations()
    assert len(locations) == 6, f"Expected 6 locations, got {len(locations)}"
    
    # Test aid requests
    requests = generate_aid_requests()
    assert len(requests) >= 5, f"Expected at least 5 requests, got {len(requests)}"
    
    # Test distance matrix
    distances = calculate_distance_matrix()
    assert len(distances) == 6, f"Expected 6x6 matrix, got {len(distances)}"
    
    # Test satellite image creation
    image = create_mock_satellite_image("green")
    assert image.size == (224, 224), f"Expected 224x224 image, got {image.size}"
    
    print("✅ Data Simulator: OK")
    return True

def test_ai_damage():
    """Test the AI damage assessment module."""
    print("Testing AI Damage Assessment...")
    from ai_damage import classify_damage_from_pil, get_damage_recommendations
    from data_simulator import create_mock_satellite_image
    
    # Create test image
    test_image = create_mock_satellite_image("red")
    
    # Test damage classification
    damage_class, confidence, details = classify_damage_from_pil(test_image)
    assert damage_class in ["Low Damage", "Medium Damage", "High Damage", "Error"], f"Invalid damage class: {damage_class}"
    assert 0 <= confidence <= 1, f"Invalid confidence: {confidence}"
    assert isinstance(details, dict), f"Expected dict for details, got {type(details)}"
    
    # Test recommendations
    recommendations = get_damage_recommendations(damage_class, confidence)
    assert "priority" in recommendations, "Missing priority in recommendations"
    assert "actions" in recommendations, "Missing actions in recommendations"
    
    print("✅ AI Damage Assessment: OK")
    return True

def test_quantum_optimizer():
    """Test the quantum optimizer module."""
    print("Testing Quantum Optimizer...")
    from quantum_optimizer import QuantumRouteOptimizer, format_route_for_display
    from data_simulator import get_locations, calculate_distance_matrix
    
    # Get test data
    locations = get_locations()
    distance_matrix = calculate_distance_matrix()
    
    # Initialize optimizer
    optimizer = QuantumRouteOptimizer(locations, distance_matrix)
    
    # Test route optimization
    results = optimizer.optimize_routes()
    
    # Verify results structure
    required_keys = ["optimal_route", "optimal_cost", "classical_route", "classical_cost", "improvement_percentage"]
    for key in required_keys:
        assert key in results, f"Missing key in results: {key}"
    
    # Test route formatting
    route_display = format_route_for_display(results["optimal_route"], locations)
    assert "→" in route_display, "Route display should contain arrows"
    
    print("✅ Quantum Optimizer: OK")
    return True

def test_app_imports():
    """Test that the main app imports work."""
    print("Testing App Imports...")
    
    # Test imports
    from data_simulator import get_locations, generate_aid_requests, create_mock_satellite_image, calculate_distance_matrix
    from ai_damage import classify_damage_from_pil, get_damage_recommendations
    from quantum_optimizer import QuantumRouteOptimizer, format_route_for_display
    
    print("✅ App Imports: OK")
    return True

def main():
    """Run all tests."""
    print("🛡️ Project Q-SHELTER Component Tests")
    print("====================================")
    
    tests = [
        test_data_simulator,
        test_ai_damage,
        test_quantum_optimizer,
        test_app_imports
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"❌ {test.__name__}: FAILED - {str(e)}")
            failed += 1
    
    print(f"\n📊 Test Results:")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    
    if failed == 0:
        print("\n🎉 All components working correctly!")
        print("Ready to run: streamlit run app.py")
        return True
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please check the issues above.")
        return False

if __name__ == "__main__":
    main()
