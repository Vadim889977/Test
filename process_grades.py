def process_grades(records: list[str]) -> dict:
    valid_count = 0
    total = 0
    passed_set = set()
    skipped = 0

    for record in records:
        try:
            if not record or ":" not in record:
                raise ValueError

            name, grade_str = record.split(":", 1)
            name = name.strip()
            grade_str = grade_str.strip()

            if not name:
                raise ValueError

            grade = int(grade_str)

            if grade < 0 or grade > 100:
                raise ValueError

            valid_count += 1
            total += grade

            if grade >= 60:
                passed_set.add(name)

        except Exception:
            skipped += 1

    if valid_count == 0:
        average = 0.0
        passed = []
    else:
        average = round(total / valid_count, 1)
        passed = sorted(passed_set)

    return {
        "valid_count": valid_count,
        "average": average,
        "passed": passed,
        "skipped": skipped
    }