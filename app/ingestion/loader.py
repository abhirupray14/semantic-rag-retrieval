from pathlib import Path
class DocumentLoader:

    def load_text(self, file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        return text

class DocumentLoader:

    def load_text(self, file_path):

        path = Path(file_path)

        # Check if file exists
        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        # Check extension
        if path.suffix != ".txt":
            raise ValueError(
                "Only .txt files are supported"
            )

        try:
            with open(path, "r", encoding="utf-8") as file:
                text = file.read()

            return text

        except Exception as e:
            raise RuntimeError(
                f"Error loading document: {e}"
            )