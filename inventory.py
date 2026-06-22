import math

def calculate_restock_order(
    current_stock: int,
    reorder_point: int,
    max_capacity: int,
    high_velocity: bool,
    supplier_batch_size: int
) -> int:
    """
    Calculates the quantity of units to reorder from a supplier based on 
    current stock levels, velocity profiles, and supplier batch restrictions.
    """
    # 1. Defensive Coding / Input Validation
    if current_stock < 0 or reorder_point < 0 or max_capacity < 0:
        raise ValueError("Current stock, reorder point, and max capacity must be non-negative integers.")
        
    if supplier_batch_size <= 0:
        raise ValueError("Supplier batch size must be a positive integer greater than zero.")
        
    if max_capacity <= reorder_point:
        raise ValueError("Max capacity must be strictly greater than the reorder point.")

    # 2. Base Order Calculation
    if current_stock >= reorder_point:
        return 0

    base_order = max_capacity - current_stock

    # 3. Velocity Premium Calculation
    final_order = base_order
    if high_velocity:
        # Calculate 15% safety stock and round this final addition up to the nearest whole integer
        safety_stock = math.ceil(base_order * 0.15)
        final_order += safety_stock

    # 4. Supplier Constraint Rounding
    # Automatically round up to the nearest multiple of the supplier_batch_size
    remainder = final_order % supplier_batch_size
    if remainder != 0:
        final_order += (supplier_batch_size - remainder)

    return final_order
