def classify_yield_band(yield_tha):
    if yield_tha < 0:
        return "Invalid"
    elif yield_tha < 1.0:
        return "Very Low Band"
    elif yield_tha < 2.0:
        return "Low Band"
    elif yield_tha < 3.5:
        return "Medium Band"
    elif yield_tha < 5.0:
        return "High Band"
    else:
        return "Very High Band"

def classify_crop(crop_code):
    if not isinstance(crop_code, int):
        return {'status': 'REJECTED', 'recommendation': 'crop_code must be an integer.'}
    crop_map = {
        1: "Wheat",
        2: "Rice",
        3: "Maize",
        4: "Cotton",
        5: "Sugarcane",
        6: "Soybean",
        7: "Sunflower"
    }
    return crop_map.get(crop_code, "Unknown Crop")

def assess_crop_record(crop_code, yield_tha, input_cost):
    if input_cost < 0:
        return {'status': 'REJECTED', 'recommendation': 'Invalid input cost. Must be >= 0.'}
    crop = classify_crop(crop_code)
    yield_band = classify_yield_band(yield_tha)
    if crop == 'Unknown Crop':
        status = "REJECTED"
        recommendation = "Invalid crop code. Record cannot be processed."
    else:
        if yield_tha < 0:
            status = "REJECTED"
            recommendation = "Invalid yield value. Must be >= 0."
        elif yield_tha < 2.0:
            if input_cost > 1500:
                status = "REVIEW_REQUIRED"
                recommendation = "Input cost too high for low yield. Possible data error."
            else:
                status = "VIABLE"
                recommendation = f"Low-yield {crop} record. Band: {yield_band}."
        elif yield_tha < 5.0:
            if input_cost > 2500:
                status = "REVIEW_REQUIRED"
                recommendation = "Input cost above expected range for medium yield."
            else:
                status = "VIABLE"
                recommendation = f"Medium-yield {crop} record. Band: {yield_band}."
        else:
            if input_cost < 500:
                status = "REVIEW_REQUIRED"
                recommendation = "Input cost unusually low for high yield. Verify record."
            else:
                status = "VIABLE"
                recommendation = f"High-yield {crop} record. Band: {yield_band}."
    return {
        'crop': crop,
        'yield_band': yield_band,
        'status': status,
        'recommendation': recommendation
    }
