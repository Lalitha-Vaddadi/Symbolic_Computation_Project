def encode_expression(expr_str):
    # Very simple encoder: count coefficients
    coeffs = [int(c) for c in expr_str.replace('*x', '').replace(' + ', ' ').split() if c.isdigit()]
    while len(coeffs) < 3:
        coeffs.append(0)
    return coeffs[:3]  # Return only first 3 values
