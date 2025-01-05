from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber
from scheduling_module.scheduler.SolutionEvaluator import SolutionEvaluator
from scheduling_module.testing_files.test_cases.CasesDataSource import case1_solution, case2_solution, case3_solution, \
    case4_solution, case5_solution, case6_solution, case7_solution, case8_solution, case9_solution
import unittest


class TestSolutionEvaluator(unittest.TestCase):
    def test_case1(self):
        # Arrange: Set up the inputs
        solution = case1_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case2(self):
        # Arrange: Set up the inputs
        solution = case2_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case3(self):
        # Arrange: Set up the inputs
        solution = case3_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case4(self):
        # Arrange: Set up the inputs
        solution = case4_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case5(self):
        # Arrange: Set up the inputs
        solution = case5_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case6(self):
        # Arrange: Set up the inputs
        solution = case6_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case7(self):
        # Arrange: Set up the inputs
        solution = case7_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case8(self):
        # Arrange: Set up the inputs
        solution = case8_solution()
        expected_value = (0.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")

    def test_case9(self):
        # Arrange: Set up the inputs
        solution = case9_solution()
        expected_value = (100.0,)

        # Act: Call the method you want to test
        result = SolutionEvaluator.evaluate_fitness(solution, StoresIdealEmployeeNumber())

        # Assert: Verify the result is as expected
        self.assertEqual(result, expected_value, f"Expected {expected_value} but got {result}")


if __name__ == "__main__":
    unittest.main()
