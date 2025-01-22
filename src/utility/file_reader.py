import pandas as pd


class FileReader:

    def __init__(self, file) -> None:
        self.file = file
        self.file_format = file.filename.split(".")[-1]

    def read_csv(self):
        df = pd.read_csv(self.file.file)
        return df

    def read_xlsx(self):
        df = pd.read_excel(self.file.file)
        return df

    def read_file(self):
        readers = {
            "csv": self.read_csv,
            "xlsx": self.read_xlsx,
        }

        return readers.get(self.file_format)().get("Номер купона")
