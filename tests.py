import unittest
from functions.get_file_content import get_file_content

class TestGetFileContent(unittest.TestCase):
    #def test_get_file_lorem(self):
    #    working_directory = "calculator"
    #    file_path = "lorem.txt"
    #    result = get_file_content(working_directory, file_path)
    #    self.assertIn(f'...File "{file_path}" truncated at 10000 characters', result)
    #    print("Result for 'lorem.txt':")
    #    print(result)

    def test_calculator_mainpy(self):
        working_directory = "calculator"
        file_path = "main.py"
        result = get_file_content(working_directory, file_path)
        self.assertIn(f'def main():', result)
        print("Result for 'main.py':")
        print(result)  

    def test_calculator_pkg_slash_calculator(self):
        working_directory = "calculator"
        file_path = "pkg/calculator.py"
        result = get_file_content(working_directory, file_path)
        self.assertIn(f'def _apply_operator(self, operators, values)', result)
        print("Result for 'pkg/calculator.py':")
        print(result)

    def test_slash_bin_slash_cat(self):
        working_directory = "calculator"
        file_path = "bin/cat"
        result = get_file_content(working_directory, file_path)
        self.assertIn(f'Error: File not found or is not a regular file: "{file_path}"', result)
        print("Result for 'bin/cat':")
        print(result)

    def test_pkg_slash_does_not_exist_py(self):
        working_directory = "calculator"
        file_path = "pkg/does_not_exist.py"
        result = get_file_content(working_directory, file_path)
        self.assertIn(f'Error: File not found or is not a regular file: "{file_path}"', result)
        print("Result for 'pkg/does_not_exist.py':")
        print(result)
        
         
if __name__ == "__main__":
    unittest.main()