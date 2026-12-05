
def import_customers(records):
    imported_ids = []
    errors = []

    for record in records:
        customer_id = record.get("id", "unknown")

        try:
            if "age" not in record:
                raise KeyError(
                    f"id {customer_id}: missing age"
                )

            age = record["age"]

            if not isinstance(age, int) or isinstance(age, bool):
                raise ValueError(
                    f"id {customer_id}: age must be int"
                )

            if age < 0:
                raise ValueError(
                    f"id {customer_id}: age must be >= 0"
                )

            imported_ids.append(customer_id)

        except (ValueError, KeyError) as e:
            errors.append(e)

    print("imported ids:", imported_ids)

    if errors:
        raise ExceptionGroup(
            "Customer import failed",
            errors
        )


records = [
    {'id': 1, 'age': 30},
    {'id': 2, 'age': -5},
    {'id': 3},
    {'id': 4, 'age': 'x'}
]

try:
    import_customers(records)

except* ValueError as group:
    print(
        "ValueError group:",
        [str(e) for e in group.exceptions]
    )

except* KeyError as group:
    print(
        "KeyError group:",
        [str(e) for e in group.exceptions]
    )
