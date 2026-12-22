"""A five-star review, left by the mosquito, of your ankle at 3 a.m."""

from dataclasses import dataclass
from pathlib import Path

REVIEW = "3:03 a.m., your left ankle by the humming fan: five stars, would dodge your slap again."
REVIEW_CAP = 100


@dataclass(frozen=True)
class BiteReport:
    when: str
    where: str
    spot: str

    def confirm_in(self, text: str) -> None:
        for label, fragment in (("time", self.when), ("place", self.where), ("bite spot", self.spot)):
            if fragment not in text:
                raise AssertionError(f"review is missing its {label}: {fragment!r}")


REPORT = BiteReport(when="3:03 a.m.", where="humming fan", spot="left ankle")


def publish_review() -> None:
    if len(REVIEW) > REVIEW_CAP:
        raise AssertionError(f"{len(REVIEW)} chars exceeds {REVIEW_CAP}")
    REPORT.confirm_in(REVIEW)
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_bytes(REVIEW.encode("utf-8"))
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_bytes(REVIEW.encode("utf-8"))
    print(f"mosquito-3am: {len(REVIEW)} chars written to {target}")


if __name__ == "__main__":
    publish_review()
