import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

class FilePathExtractor:
    def __init__(self, path):
        self.path = path

    def extract_tokens(self):
        try:
            if not os.path.exists(self.path):
                raise FileNotFoundError(f"The path '{self.path}' does not exist.")
            tokens = self.path.split(os.sep)
            if not tokens:
                raise ValueError("No tokens found in the path.")
            return tokens
        except Exception as e:
            logging.error(f'Error extracting tokens: {e}')
            return None

# Example usage
if __name__ == '__main__':
    path = '/example/path/to/file'
    extractor = FilePathExtractor(path)
    tokens = extractor.extract_tokens()
    if tokens:
        logging.info(f'Tokens extracted: {tokens}')
    else:
        logging.info('Failed to extract tokens.')