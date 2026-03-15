import logging

class ConfigHandler:
    
    def read(self, filePath):
        logging.info(f"filePath={filePath}")

    def xxxx(self, a, b):
        """Calculate xxxx(A, B) = 2*A + B/2."""
        return 2 * a + b / 2.0

    def yyyy(self, a, b):
        """Calculate yyyy(A, B) = xxxx(A, B) + 7."""
        return self.xxxx(a, b) + 7.0

    def zzzz(self, a, b):
        """Calculate zzzz(A, B) = yyyy(A, B) / 2."""
        return self.yyyy(a, b) / 2.0
