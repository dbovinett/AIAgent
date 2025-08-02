import unittest
from functions.get_files_info import get_files_info

class TestGetFilesInfo(unittest.TestCase):
    
    def test_get_current_directory_files(self):
        working_directory = "calculator"
        directory = "."
        result = get_files_info(working_directory, directory)
        #self.assertIn("Result for current directory:", result)
        self.assertIn("file_size=", result)
        self.assertIn("is_dir=", result)
        print("Result for current directory:")
        print(result)
        #self.assertTrue(result.startswith("Result for current directory:"))

    def test_directory_calculator_pkg(self):
        working_directory = "calculator"
        directory = "pkg"
        result = get_files_info(working_directory, directory)
        #self.assertIn(f"Result for '{directory}' directory:", result)
        self.assertIn("file_size=", result)
        self.assertIn("is_dir=", result)
        print("Result for 'pkg' directory:")
        print(result)
        #self.assertTrue(result.startswith(f"Result for '{directory}' directory:"))

    def test_get_bin(self):
        working_directory = "calculator"
        directory = "/bin"
        result = get_files_info(working_directory, directory)
        print("Result for '/bin' directory:")
        print(result)
        #self.assertIn(f"Result for '{directory}' directory:", result)
        self.assertEqual(result, f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory")

    def test_get_dotdotslash(self):
        working_directory = "calculator"
        directory = "../"
        result = get_files_info(working_directory, directory)
        print("Result for '../' directory:")
        print(result)
        #self.assertIn(f"Result for '{directory}' directory:", result)
        self.assertEqual(result, f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory")

if __name__ == "__main__":
    unittest.main()