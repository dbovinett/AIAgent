import unittest
from functions.run_python import run_python_file

class TestRunPythonFile(unittest.TestCase):
    def test_main_py(self):
        working_directory = "calculator"
        file_path = "main.py"
        result = run_python_file(working_directory, file_path)
        self.assertIn("STDOUT:", result)
        print(result)

    def test_main_py_with_args(self):
        working_directory = "calculator"
        file_path = "main.py"
        args = ["3 + 5"]
        result = run_python_file(working_directory, file_path, args)
        self.assertIn("STDOUT:", result)
        print(result)

    def test_tests_py(self):
        working_directory = "calculator"
        file_path = "tests.py"
        result = run_python_file(working_directory, file_path)
        self.assertIn("STDOUT:", result)
        print(result)

    def test_main_py_outside(self):
        working_directory = "calculator"
        file_path = "../main.py"
        result = run_python_file(working_directory, file_path)
        self.assertIn('Cannot execute "../main.py" as it is outside', result)
        print(result)

    def test_nonexistent_py(self):
        working_directory = "calculator"
        file_path = "nonexistent.py"
        result = run_python_file(working_directory, file_path)
        self.assertIn("Error:", result)
        print(result)

if __name__ == "__main__":
    unittest.main()