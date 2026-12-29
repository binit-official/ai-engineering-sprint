from src.decorators import timer
from src.processor import process_records

rows = [
    {"name": "Aman", "score": 82},
    {"name": "Riya", "score": 39},
    {"name": "Neha", "score": "40"},
    {"name": "Kabir", "score": 82},
    {"name": "Dev", "score": -5},
    {"name": "Sam", "score": "invalid"},
    {"name": "Priya"},
]
timed_processor = timer(process_records)

report = timed_processor(rows)
print(report)

assert report == {
    "count": 4,
    "avg": 60.75,
    "passed": 3,
    "failed": 1,
    "skipped": 3,
}

assert process_records([]) == {
    "count": 0,
    "avg": None,
    "passed": 0,
    "failed": 0,
    "skipped": 0,
}

assert process_records(rows, min_score=80)["passed"] == 2
assert process_records([{"score": 0}])["count"] == 1
assert process_records([{"score": True}])["skipped"] == 1

assert report["passed"] + report["failed"] == report["count"]
assert report["count"] + report["skipped"] == len(rows)

print("All assertions passed.")
