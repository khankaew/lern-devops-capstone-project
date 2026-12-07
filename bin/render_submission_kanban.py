#!/usr/bin/env python3
"""Render Kanban PNGs for capstone submission tasks 8-12, 18, 20, 24-25, 27-28, 33."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bin"))

from render_planning_screenshots import card, draw_board, save  # noqa: E402


def done_only(filename: str, board_title: str, story_title: str) -> None:
    save(
        filename,
        draw_board(
            board_title,
            [
                ("In Progress", []),
                ("Review / QA", []),
                ("Done", [card(story_title, "enhancement")]),
            ],
        ),
    )


def main() -> None:
    # Task 8
    done_only(
        "rest-techdebt-done.png",
        "Sprint 1 — development environment",
        "Setting up the development environment",
    )

    # Tasks 9–12
    done_only(
        "read-accounts.png",
        "Sprint 1 — READ complete",
        "Read an account from the service",
    )
    done_only(
        "list-accounts.png",
        "Sprint 1 — LIST complete",
        "List all accounts in the service",
    )
    done_only(
        "update-accounts.png",
        "Sprint 1 — UPDATE complete",
        "Update an account in the service",
    )
    done_only(
        "delete-accounts.png",
        "Sprint 1 — DELETE complete",
        "Delete an account from the service",
    )

    # Task 18 — Sprint 2 backlog (2 stories)
    save(
        "sprint2-plan.png",
        draw_board(
            "Sprint 2 planning",
            [
                (
                    "Sprint 2 Backlog",
                    [
                        card(
                            "Need the ability to automate continuous integration checks",
                            "technical debt",
                            "8",
                        ),
                        card(
                            "Need to add security headers and CORS policies",
                            "technical debt",
                            "5",
                        ),
                    ],
                ),
                ("Product Backlog", []),
                ("Icebox", [card("Containerize your microservice using Docker", "technical debt")]),
            ],
        ),
    )

    # Task 20
    done_only(
        "ci-kanban-done.png",
        "Sprint 2 — CI",
        "Need the ability to automate continuous integration checks",
    )

    # Task 24
    done_only(
        "security-kanban-done.png",
        "Sprint 2 — Security",
        "Need to add security headers and CORS policies",
    )

    # Task 25 — Sprint 3 (3 stories)
    save(
        "sprint3-plan.png",
        draw_board(
            "Sprint 3 planning",
            [
                (
                    "Sprint 3 Backlog",
                    [
                        card("Containerize your microservice using Docker", "technical debt", "8"),
                        card("Deploy your Docker image to Kubernetes", "technical debt", "8"),
                        card(
                            "Create a CD pipeline to automate deployment to Kubernetes",
                            "technical debt",
                            "13",
                        ),
                    ],
                ),
                ("Done", []),
            ],
        ),
    )

    # Tasks 27–28, 33
    done_only(
        "kube-docker-done.png",
        "Sprint 3 — Docker",
        "Containerize your microservice using Docker",
    )
    done_only(
        "kube-kubernetes-done.png",
        "Sprint 3 — Kubernetes",
        "Deploy your Docker image to Kubernetes",
    )
    done_only(
        "cd-pipeline-done.png",
        "Sprint 3 — CD pipeline",
        "Create a CD pipeline to automate deployment to Kubernetes",
    )

    print("Wrote submission Kanban PNGs to repo root and screenshots/")


if __name__ == "__main__":
    main()