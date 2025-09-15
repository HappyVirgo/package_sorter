def sort(width, height, length, mass):
    """
    Sorts packages into STANDARD, SPECIAL, or REJECTED stacks based on volume and mass.
    
    Args:
        width (float): Package width in centimeters
        height (float): Package height in centimeters  
        length (float): Package length in centimeters
        mass (float): Package mass in kilograms
        
    Returns:
        str: Stack designation - "STANDARD", "SPECIAL", or "REJECTED"
    """
    
    # Calculate volume
    volume = width * height * length
    
    # Check if package is bulky
    is_bulky = (volume >= 1_000_000) or (width >= 150) or (height >= 150) or (length >= 150)
    
    # Check if package is heavy
    is_heavy = mass >= 20
    
    # Determine stack based on classification
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


def run_tests():
    """Run comprehensive test cases to verify the sorting logic."""
    
    test_cases = [
        # Format: (width, height, length, mass, expected_result, description)
        
        # STANDARD cases (not bulky, not heavy)
        (10, 10, 10, 5, "STANDARD", "Small package, light weight"),
        (50, 50, 50, 10, "STANDARD", "Medium package, moderate weight"),
        (99, 99, 99, 19.9, "STANDARD", "Large but under limits"),
        
        # SPECIAL cases - Heavy only
        (10, 10, 10, 20, "SPECIAL", "Small package, exactly 20kg"),
        (50, 50, 50, 25, "SPECIAL", "Medium package, heavy"),
        (99, 99, 99, 50, "SPECIAL", "Large package under volume limit, very heavy"),
        
        # SPECIAL cases - Bulky by volume only
        (100, 100, 100, 5, "SPECIAL", "Exactly 1,000,000 cm³ volume, light"),
        (200, 100, 50, 10, "SPECIAL", "At volume limit, moderate weight"),
        
        # SPECIAL cases - Bulky by dimension only
        (150, 10, 10, 5, "SPECIAL", "One dimension exactly 150cm, light"),
        (200, 50, 50, 15, "SPECIAL", "One dimension over 150cm, moderate weight"),
        (100, 200, 50, 10, "SPECIAL", "Height over 150cm, moderate weight"),
        (50, 50, 300, 19, "SPECIAL", "Length over 150cm, under weight limit"),
        
        # REJECTED cases (both bulky and heavy)
        (150, 150, 150, 20, "REJECTED", "Bulky by dimension and exactly heavy"),
        (200, 200, 200, 30, "REJECTED", "Bulky by both volume and dimension, very heavy"),
        (100, 100, 100, 25, "REJECTED", "Exactly bulky by volume, heavy"),
        (300, 10, 10, 50, "REJECTED", "Bulky by dimension, very heavy"),
        
        # Edge cases
        (99, 99, 99, 19.9, "STANDARD", "Just under all limits"),
        (150, 99, 99, 19.9, "SPECIAL", "Just over dimension limit"),
        (99, 99, 99, 20, "SPECIAL", "Just over weight limit"),
        (1, 1, 1_000_000, 1, "SPECIAL", "Exactly 1M volume with minimal other dimensions"),
        (101, 100, 100, 5, "SPECIAL", "Over volume limit, all dimensions under 150cm"),
    ]
    
    passed = 0
    total = len(test_cases)
    
    print("Running package sorting tests...")
    print("=" * 60)
    
    for i, (width, height, length, mass, expected, description) in enumerate(test_cases, 1):
        result = sort(width, height, length, mass)
        status = "PASS" if result == expected else "FAIL"
        
        print(f"Test {i:2d}: {status} - {description}")
        print(f"         Input: {width}x{height}x{length}cm, {mass}kg")
        print(f"         Expected: {expected}, Got: {result}")
        
        if result == expected:
            passed += 1
        else:
            volume = width * height * length
            is_bulky = (volume >= 1_000_000) or max(width, height, length) >= 150
            is_heavy = mass >= 20
            print(f"         Debug: Volume={volume:,.0f}, Bulky={is_bulky}, Heavy={is_heavy}")
        
        print()
    
    print("=" * 60)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The package sorting function is working correctly.")
    else:
        print(f"❌ {total - passed} test(s) failed. Please check the implementation.")
    
    return passed == total


if __name__ == "__main__":
    # Run the test suite
    success = run_tests()
    
    # Interactive mode for manual testing
    print("\n" + "=" * 60)
    print("Interactive testing mode")
    print("Enter package dimensions and mass to test the sorting function")
    print("(Enter 'quit' to exit)")
    print("=" * 60)
    
    while True:
        try:
            user_input = input("\nEnter width, height, length (cm) and mass (kg) separated by spaces: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                break
                
            values = user_input.split()
            if len(values) != 4:
                print("Please enter exactly 4 values: width height length mass")
                continue
                
            width, height, length, mass = map(float, values)
            
            if any(val <= 0 for val in [width, height, length, mass]):
                print("All values must be positive numbers")
                continue
                
            result = sort(width, height, length, mass)
            volume = width * height * length
            
            print(f"\nPackage: {width} x {height} x {length} cm, {mass} kg")
            print(f"Volume: {volume:,.0f} cm³")
            print(f"Classification: {result}")
            
        except ValueError:
            print("Please enter valid numbers")
        except KeyboardInterrupt:
            break
    
    print("\nGoodbye!")