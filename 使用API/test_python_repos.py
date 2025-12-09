import unittest
import requests
from python_repos import get_python_repos


class TestPythonReposAPI(unittest.TestCase):
    def status_code_test(self):
        """Test if the API request returns a status code of 200."""
        response = get_python_repos()
        self.assertEqual(response.status_code, 200)

    def test_items_count(self):
        r = get_python_repos()
        response_dict = r.json()

        # 断言返回结果中有 "items" 这个 key
        self.assertIn("items", response_dict)

        # 断言返回的项目数量大于 0
        self.assertGreater(len(response_dict["items"]), 0)

    def test_total_count(self):
        r = get_python_repos()
        response_dict = r.json()

        # 断言总仓库数大于 1000（你可以根据自己的预期调整）
        self.assertGreater(response_dict["total_count"], 500)


if __name__ == "__main__":
    unittest.main()
