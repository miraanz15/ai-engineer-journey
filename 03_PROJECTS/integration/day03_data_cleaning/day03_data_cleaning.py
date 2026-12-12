import argparse
import json
import logging
from pydantic import BaseModel, EmailStr, ValidationError, Field

# Logger named after this module — same pattern as Day 2's Contact Book CLI.
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s %(filename)s %(levelname)s %(name)s %(lineno)s %(message)s"
)
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)


# What a "clean" record must look like. Used to VALIDATE every record after cleaning.
class CleanRecord(BaseModel):
    name: str = Field(min_length=1)  # empty name is rejected
    email: EmailStr
    age: int


def load_records(path):
    """Read a JSON file of records and return them as a list of dicts."""
    with open(path, "r") as f:
        data = json.load(f)
    return data


def save_records(records, path):
    """Write a list of dicts to a JSON file, pretty-printed (indent=2)."""
    with open(path, "w") as f:
        json.dump(records, f, indent=2)


def clean_record(raw):
    """Fix formatting issues BEFORE validation: strip whitespace, lowercase email.
    Works directly on the single record dict it's given — no loop needed here,
    since the caller (process()) already loops over every record one at a time.
    """
    raw["name"] = raw.get("name").strip()
    if "email" in raw:  # email might be missing entirely — guard before touching it
        raw["email"] = raw.get("email").lower()
    return raw


def remove_duplicates(records):
    """Drop exact duplicate records (every field matching, not just one field),
    keeping the first occurrence and preserving order.
    """
    seen = set()  # holds a comparable STRING version of every record seen so far
    unique_records = []
    for record in records:
        # sort_keys=True makes two records with identical content always produce
        # the identical string, even if their keys were built in a different order.
        record_string = json.dumps(record, sort_keys=True)
        if record_string in seen:
            continue  # exact duplicate — skip it
        seen.add(record_string)
        unique_records.append(record)  # keep the ORIGINAL dict, not the string
    return unique_records


def process(records, strict):
    """Clean + validate every record. Invalid ones are flagged (kept) by default,
    or dropped entirely when strict=True.
    """
    cleaned = []
    valid_count = 0
    invalid_count = 0
    for raw in records:
        fixed = clean_record(raw)
        try:
            validated = CleanRecord(**fixed)
            cleaned.append(validated.model_dump())
            valid_count += 1
        except ValidationError as e:
            logger.info(f"Invalid record: {fixed} — {e}")
            if strict:
                invalid_count += 1
                continue  # drop it entirely
            fixed["_invalid"] = True  # keep it, but mark it as invalid
            cleaned.append(fixed)
            invalid_count += 1
    return cleaned, valid_count, invalid_count


def main():
    parser = argparse.ArgumentParser(description="Clean a messy JSON dataset")
    parser.add_argument("input_file")
    parser.add_argument("output_file")
    parser.add_argument(
        "--strict", action="store_true"
    )  # drop invalid records instead of flagging
    args = parser.parse_args()

    records = load_records(args.input_file)
    records = remove_duplicates(records)
    cleaned, valid_count, invalid_count = process(records, args.strict)
    save_records(cleaned, args.output_file)
    logger.info(
        f"Done: {valid_count} valid, {invalid_count} invalid/flagged, {len(cleaned)} total saved"
    )


if __name__ == "__main__":
    main()
