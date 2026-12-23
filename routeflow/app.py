from pathlib import Path
from .analytics import summarize
from .importer import Importer

def main() -> None:
    data_path = Path(__file__).resolve().parent.parent / "data" / "shift.csv"
    lines = data_path.read_text(encoding="utf-8").splitlines()[1:]
    importer = Importer()
    result = importer.import_lines(lines)
    print(result)
    print(summarize(importer.records()))

if __name__ == "__main__":
    main()
