
import argparse
import csv
import re

parser = argparse.ArgumentParser(description="Parse Doxygen logs.")
parser.add_argument("--logs", type=str, help="Doxygen logs file.")


def get_log_details(log_line):
    match = re.match(r"^(.*?):(\d+):(.*)$", log_line)
    if match:
        return {
            "file": match.group(1),
            "line": int(match.group(2)),
            "message": match.group(3)
        }
    return None

def read_logs(logs, output_csv):
    print("Reading logs from:", logs)
    writer = csv.DictWriter(open(output_csv, "w"), fieldnames=["file", "line", "message"])
    writer.writeheader()
    with open(logs, "r") as f, open(output_csv, "w") as out_csv:
        for line in f:
            log_details = get_log_details(line)
            if log_details:
                writer.writerow(log_details)
    print("Parsed logs written to:", output_csv)

def main():
    read_logs(parser.parse_args().logs, "doxygen_parsed_logs.csv")

if __name__ == "__main__":
    main()