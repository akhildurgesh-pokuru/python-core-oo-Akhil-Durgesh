
import csv
import os
import tempfile


class InvalidAmountError(Exception):
    pass


def process_csv(filename):
    processed = 0
    failed = []
    total = 0

    lock_file = filename + ".lock"

    try:
        # Create a temporary lock file
        with open(lock_file, "w") as lock:
            lock.write("processing")

        # The with statement automatically closes the CSV file
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for line_number, row in enumerate(reader, start=2):
                try:
                    raw_amount = row["amount"]
                    amount = float(raw_amount)

                    if amount < 0:
                        raise InvalidAmountError(
                            f"invalid amount: {raw_amount}"
                        )

                    total += amount
                    processed += 1

                except (ValueError, InvalidAmountError) as e:
                    if isinstance(e, InvalidAmountError):
                        message = str(e)
                    else:
                        message = f"invalid amount: {row['amount']}"

                    failed.append((line_number, message))

                except KeyError as e:
                    failed.append(
                        (line_number, f"missing column: {e.args[0]}")
                    )

    finally:
        # Always remove the temporary lock file
        if os.path.exists(lock_file):
            os.remove(lock_file)

    return {
        "processed": processed,
        "failed": failed,
        "total": total
    }


# Create a sample CSV file
with tempfile.NamedTemporaryFile(
    mode="w",
    newline="",
    suffix=".csv",
    delete=False
) as temp:
    temp.write("id,amount\n")
    temp.write("1,100\n")
    temp.write("2,abc\n")
    temp.write("3,300\n")
    filename = temp.name

try:
    print(process_csv(filename))
finally:
    if os.path.exists(filename):
        os.remove(filename)
