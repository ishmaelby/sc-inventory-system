import unittest
from inventory import calculate_restock_order

class TestInventoryManagement(unittest.TestCase):

    # --- HAPPY PATH TESTS ---
    
    def test_happy_path_standard_velocity_false(self) -> None:
        """Test ordering logic without velocity premium."""
        # Max capacity (100) - Current stock (30) = Base order (70)
        # 70 is already a multiple of batch size (10). Expected return: 70
        result = calculate_restock_order(
            current_stock=30,
            reorder_point=40,
            max_capacity=100,
            high_velocity=False,
            supplier_batch_size=10
        )
        self.assertEqual(result, 70)

    def test_happy_path_high_velocity_true(self) -> None:
        """Test ordering logic with 15% velocity premium and supplier rounding."""
        # Max capacity (100) - Current stock (30) = Base order (70)
        # Velocity premium = 70 * 0.15 = 10.5 -> Ceil rounded up to 11
        # Order total before batch adjustments = 70 + 11 = 81
        # Round up to nearest multiple of batch size (10) -> 90
        result = calculate_restock_order(
            current_stock=30,
            reorder_point=40,
            max_capacity=100,
            high_velocity=True,
            supplier_batch_size=10
        )
        self.assertEqual(result, 90)


    # --- DEFENSIVE / EDGE-CASE TESTS ---

    def test_exception_invalid_capacity_and_reorder_boundary(self) -> None:
        """Assert ValueError is raised when max_capacity <= reorder_point."""
        with self.assertRaises(ValueError):
            calculate_restock_order(
                current_stock=10,
                reorder_point=50,
                max_capacity=50, # Critical failure: Equal to reorder point
                high_velocity=False,
                supplier_batch_size=10
            )

    def test_exception_negative_values_protection(self) -> None:
        """Assert ValueError is raised when inventory values are negative numbers."""
        with self.assertRaises(ValueError):
            calculate_restock_order(
                current_stock=-5, # Critical failure: Negative stock
                reorder_point=40,
                max_capacity=100,
                high_velocity=False,
                supplier_batch_size=10
            )

    def test_exception_invalid_supplier_batch_size(self) -> None:
        """Assert ValueError is raised when supplier batch size is zero or negative."""
        with self.assertRaises(ValueError):
            calculate_restock_order(
                current_stock=20,
                reorder_point=40,
                max_capacity=100,
                high_velocity=False,
                supplier_batch_size=0 # Critical failure: Zero division hazard
            )

if __name__ == '__main__':
    unittest.main()
