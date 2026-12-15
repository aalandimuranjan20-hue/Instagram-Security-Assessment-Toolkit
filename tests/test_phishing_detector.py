
import unittest
from unittest.mock import patch
from src.phishing_awareness.phishing_detector import check_url


class TestPhishingDetector(unittest.TestCase):

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_https_normal_url(self, mock_print):
        check_url("https://example.com/")
        output = str(mock_print.call_args_list)
        self.assertIn("0", output)

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_http_warning(self, mock_print):
        check_url("http://example.com/")
        output = str(mock_print.call_args_list)
        self.assertIn("HTTPS", output)

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_shortened_url(self, mock_print):
        check_url("https://bit.ly/example")
        output = str(mock_print.call_args_list)
        self.assertIn("shortened domain", output)

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_ip_address_url(self, mock_print):
        check_url("http://192.0.2.1/login")
        output = str(mock_print.call_args_list)
        self.assertIn("IP address", output)

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_empty_url(self, mock_print):
        check_url("")
        self.assertTrue(mock_print.called)

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_malformed_ipv6_url(self, mock_print):
        check_url("https://[invalid")
        output = str(mock_print.call_args_list)
        self.assertIn("malformed address", output)

    @patch("src.phishing_awareness.phishing_detector.console.print")
    def test_invalid_port(self, mock_print):
        check_url("https://example.com:abc")
        output = str(mock_print.call_args_list)
        self.assertIn("malformed address", output)


if __name__ == "__main__":
    unittest.main()
