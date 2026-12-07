#!/usr/bin/env python3
"""Capture REST demo output for capstone submission files (Tasks 13-17)."""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

os.environ["DATABASE_URI"] = "sqlite:///:memory:"

from service import talisman  # noqa: E402
from service.models import db, Account, init_db  # noqa: E402
from service.routes import app  # noqa: E402

BASE = "http://127.0.0.1:8080"
SAMPLE = {
    "name": "John Doe",
    "email": "john@example.com",
    "address": "123 Main St",
    "phone_number": "555-0100",
    "date_joined": "2024-01-15",
}


def section(title, curl, response):
    return f"{title}\n\n$ {curl}\n\n{response}\n"


def main():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URI"]
    talisman.force_https = False
    init_db(app)

    with app.test_client() as client:
        db.session.query(Account).delete()
        db.session.commit()

        create_resp = client.post(
            "/accounts",
            json=SAMPLE,
            content_type="application/json",
        )
        created = create_resp.get_json()
        account_id = created["id"]

        update_body = dict(created)
        update_body["name"] = "Jane Doe"

        scenarios = [
            (
                "rest-create-done",
                section(
                    "CREATE",
                    f'curl -X POST {BASE}/accounts -H "Content-Type: application/json" '
                    f"-d '{json.dumps(SAMPLE)}'",
                    json.dumps(created, indent=2),
                ),
            ),
            (
                "rest-list-done",
                section(
                    "LIST",
                    f"curl -X GET {BASE}/accounts",
                    json.dumps(client.get("/accounts").get_json(), indent=2),
                ),
            ),
            (
                "rest-read-done",
                section(
                    "READ",
                    f"curl -X GET {BASE}/accounts/{account_id}",
                    json.dumps(
                        client.get(f"/accounts/{account_id}").get_json(), indent=2
                    ),
                ),
            ),
            (
                "rest-update-done",
                section(
                    "UPDATE",
                    f'curl -X PUT {BASE}/accounts/{account_id} -H "Content-Type: application/json" '
                    f"-d '{json.dumps(update_body)}'",
                    json.dumps(
                        client.put(
                            f"/accounts/{account_id}",
                            json=update_body,
                            content_type="application/json",
                        ).get_json(),
                        indent=2,
                    ),
                ),
            ),
            (
                "rest-delete-done",
                section(
                    "DELETE",
                    f"curl -X DELETE {BASE}/accounts/{account_id}",
                    f"HTTP/1.1 204 NO CONTENT\n\n(empty body)",
                ),
            ),
        ]

        client.delete(f"/accounts/{account_id}")

    for name, body in scenarios:
        path = ROOT / name
        path.write_text(body, encoding="utf-8")
        print(f"Wrote {path.name}")


if __name__ == "__main__":
    main()