import unittest
from functions.write_file import write_file

class test_write_file(unittest.TestCase):
    def test_calculator_lorem_dot_txt(self):
        working_directory = "calculator"
        file_path = "lorem.txt"
        content = "wait, this isn't lorem ipsum"
        result = write_file(working_directory,file_path,content)
        self.assertIn(f"{len(content)} characters written",result)
        print(result)

    def test_calculator_pkg_lorem_dot_txt(self):
        working_directory = "calculator"
        file_path = "pkg/morelorem.txt"
        content = "lorem ipsum dolor sit amet"
        result = write_file(working_directory,file_path,content)
        self.assertIn(f"{len(content)} characters written",result)
        print(result)

    def test_calculator_tmp_lorem_dot_txt(self):
        working_directory = "calculator"
        file_path = "/tmp/temp.txt"
        content = "this should not be allowed"
        result = write_file(working_directory,file_path,content)
        self.assertIn(f"Error",result)
        print(result)

if __name__ == "__main__":
    unittest.main()