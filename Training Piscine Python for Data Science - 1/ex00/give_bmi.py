def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
    """
    Calculate BMI for given height and weight lists.
    
    Args:
        height: List of heights in meters
        weight: List of weights in kg
        
    Returns:
        List of BMI values
        
    Raises:
        AssertionError: If lists are not same size or contain invalid types
    """
    try:
        assert len(height) == len(weight), "Height and weight lists must be same size"
        
        for h in height:
            assert isinstance(h, (int, float)), "Height must be int or float"
        
        for w in weight:
            assert isinstance(w, (int, float)), "Weight must be int or float"
        
        bmi_list = []
        for h, w in zip(height, weight):
            assert h > 0, "Height must be positive"
            assert w > 0, "Weight must be positive"
            bmi = w / (h ** 2)
            bmi_list.append(bmi)
        
        return bmi_list
    
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Check if BMI values are above a given limit.
    
    Args:
        bmi: List of BMI values
        limit: Threshold value
        
    Returns:
        List of booleans (True if above limit)
        
    Raises:
        AssertionError: If inputs are invalid
    """
    try:
        assert isinstance(bmi, list), "BMI must be a list"
        assert isinstance(limit, int), "Limit must be an integer"
        
        for b in bmi:
            assert isinstance(b, (int, float)), "BMI values must be int or float"
        
        return [b > limit for b in bmi]
    
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
