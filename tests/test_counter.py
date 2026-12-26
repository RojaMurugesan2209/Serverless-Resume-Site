import json
import pathlib
import sys
import unittest
from unittest.mock import MagicMock

sys.modules["boto3"] = MagicMock()  # no AWS needed
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "lambda"))
import counter


def event(method):
    return {"requestContext": {"http": {"method": method}}}


class CounterTest(unittest.TestCase):
    def setUp(self):
        counter.table = MagicMock()

    def test_post_increments(self):
        counter.table.update_item.return_value = {"Attributes": {"visits": 5}}
        body = json.loads(counter.handler(event("POST"), None)["body"])
        self.assertEqual(body["visits"], 5)

    def test_get_does_not_write(self):
        counter.table.get_item.return_value = {}
        body = json.loads(counter.handler(event("GET"), None)["body"])
        self.assertEqual(body["visits"], 0)
        counter.table.update_item.assert_not_called()


if __name__ == "__main__":
    unittest.main()
