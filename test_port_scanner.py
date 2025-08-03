import unittest
from Port_scanner import PortScanner 

class TestPortScanner(unittest.TestCase):
    def test_known_closed_port(self):
        scanner = PortScanner("127.0.0.1")
        scanner.scan_port(9999)  
        self.assertNotIn(9999, scanner.open_ports)

    def test_known_open_port(self):
        scanner = PortScanner("127.0.0.1")
        scanner.scan_port(135) 
        self.assertIn(135, scanner.open_ports)

if __name__ == '__main__':
    unittest.main()
