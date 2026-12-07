import json
import os
import platform
from datetime import datetime, timezone
from pathlib import Path


class EvidenceManager:
    def __init__(self, root, run_id=None):
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        self.run_id = run_id or os.getenv("RUN_ID") or f"run_{timestamp}"
        self.run_directory = root / self.run_id
        self.screenshots = self.run_directory / "screenshots"
        self.traces = self.run_directory / "traces"
        self.logs = self.run_directory / "logs"
        self.results = self.run_directory / "results"
        self.run_metadata = self.run_directory / "run_metadata"
        for directory in (
            self.screenshots,
            self.traces,
            self.logs,
            self.results,
            self.run_metadata,
        ):
            directory.mkdir(parents=True, exist_ok=True)

    def safe_name(self, name):
        return "".join(
            character if character.isalnum() or character in ("-", "_") else "_"
            for character in name
        ).strip("_")

    def screenshot(self, page, name):
        path = self.screenshots / f"{self.safe_name(name)}.png"
        page.screenshot(path=str(path), full_page=True)
        return path

    def save_metadata(self, name, data):
        path = self.run_metadata / f"{self.safe_name(name)}.json"
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return path

    def save_environment(self, extra=None):
        data = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "platform": platform.platform(),
            "python": platform.python_version(),
            "run_id": self.run_id,
        }
        if extra:
            data.update(extra)
        return self.save_metadata("environment", data)

    def save_run_summary(self, summary):
        json_path = self.results / "summary.json"
        json_path.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return json_path
