def check_total_cost(input_data: int) -> float:
    if input_data < 0:
        raise ValueError("Quantity cannot be negative")
    
    if 1 <= input_data <= 100:
        return input_data * 10.0
    elif 101 <= input_data <= 200:
        return input_data * 9.0
    elif 201 <= input_data <= 300:
        return input_data * 8.0
    elif input_data > 300:
        return input_data * 7.0
    else:
        return 0.0
