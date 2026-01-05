import csv

def read_csv(file_path):
    """
    Read data from a CSV file and return it as a list of dictionaries.
    """
    data = []
    with open(file_path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data


def print_summary(data):
    """
    Print a simple summary of the data.
    """
    print(f"Total records: {len(data)}")
    for item in data:
        print(item)


if __name__ == "__main__":
    file_path = "data.csv"
    records = read_csv(file_path)
    print_summary(records)
