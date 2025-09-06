import unittest
from unittest.mock import patch
from io import StringIO
from calculator import Calculator  # Assuming calculator.py is in the same directory
from calculator_ui import CalculatorUI

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.ui = CalculatorUI()
        self.calculator = Calculator()

    def tearDown(self):
        pass

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])  # Addition, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])  # Subtraction, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 - 3.0 = 2.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])  # Multiplication, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiplication(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 * 3.0 = 15.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['4', '6', '2', '6'])  # Division, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("6.0 / 2.0 = 3.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['4', '5', '0', '6'])  # Division by zero, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_by_zero(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Error: Cannot divide by zero!", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['5', '6'])  # Clear, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear(self, mock_stdout, mock_input):
        self.ui.calculator.add(5, 5)
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Calculator cleared!", output)
        self.assertIn("Current result: 0.0", output)

    @patch('builtins.input', side_effect=['7', '6'])  # Invalid choice, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Invalid choice! Please enter 1-6.", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['a', '1', '5', '3', '6'])  # Invalid number input, addition, exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Please enter a valid number!", output)
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('sys.stdout', new_callable=StringIO)
    def test_showMenu(self, mock_stdout):
        self.ui.showMenu()
        output = mock_stdout.getvalue()
        self.assertIn("--- Calculator Menu ---", output)
        self.assertIn("1. Addition (+)", output)
        self.assertIn("2. Subtraction (-)", output)
        self.assertIn("3. Multiplication (*)", output)
        self.assertIn("4. Division (/)", output)
        self.assertIn("5. Clear", output)
        self.assertIn("6. Exit", output)
        self.assertIn("Current result: 0.0", output)

    @patch('builtins.input', return_value='5')
    def test_getNumberInput_valid(self, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 5.0)

    @patch('builtins.input', side_effect=['a', '5'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_getNumberInput_invalid_then_valid(self, mock_stdout, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        output = mock_stdout.getvalue()
        self.assertIn("Please enter a valid number!", output)
        self.assertEqual(result, 5.0)

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_addition(self, mock_stdout, mock_input):
        self.ui.performCalculation('1')
        output = mock_stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_subtraction(self, mock_stdout, mock_input):
        self.ui.performCalculation('2')
        output = mock_stdout.getvalue()
        self.assertIn("5.0 - 3.0 = 2.0", output)

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_multiplication(self, mock_stdout, mock_input):
        self.ui.performCalculation('3')
        output = mock_stdout.getvalue()
        self.assertIn("5.0 * 3.0 = 15.0", output)

    @patch('builtins.input', side_effect=['6', '2'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_division(self, mock_stdout, mock_input):
        self.ui.performCalculation('4')
        output = mock_stdout.getvalue()
        self.assertIn("6.0 / 2.0 = 3.0", output)

    @patch('builtins.input', side_effect=['5', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_division_by_zero(self, mock_stdout, mock_input):
        self.ui.performCalculation('4')
        output = mock_stdout.getvalue()
        self.assertIn("Error: Cannot divide by zero!", output)


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def tearDown(self):
        pass

    def test_add(self):
        self.assertEqual(self.calculator.add(5, 3), 8)
        self.assertEqual(self.calculator.add(-1, 1), 0)
        self.assertEqual(self.calculator.add(0, 0), 0)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(5, 3), 2)
        self.assertEqual(self.calculator.subtract(-1, 1), -2)
        self.assertEqual(self.calculator.subtract(0, 0), 0)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(5, 3), 15)
        self.assertEqual(self.calculator.multiply(-1, 1), -1)
        self.assertEqual(self.calculator.multiply(0, 5), 0)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(6, 2), 3)
        self.assertEqual(self.calculator.divide(-4, 2), -2)
        self.assertEqual(self.calculator.divide(0, 5), 0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(5, 0)

    def test_clear(self):
        self.calculator.add(5, 5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_getResult(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)
        self.calculator.subtract(2, 1)
        self.assertEqual(self.calculator.getResult(), 1)


if __name__ == '__main__':
    unittest.main()