
import subprocess
from pathlib import Path


class GitCollector:
    """Collects Git repository information."""

    def __init__(self, repo_path="."):
        self.repo_path = Path(repo_path).resolve()

    def run_git(self, *args):
        """Execute a Git command safely."""

        try:
            result = subprocess.run(
                ["git", "-C", str(self.repo_path), *args],
                capture_output=True,
                text=True,
                timeout=5,
                encoding="utf-8",
                errors="replace",
            )

            if result.returncode != 0:
                return None

            return result.stdout.strip()

        except (subprocess.TimeoutExpired, FileNotFoundError):
            return None

    def get_metrics(self) -> dict:
        """Return repository status and commit information."""

        is_repo = self.run_git(
            "rev-parse", "--is-inside-work-tree"
        )

        if is_repo != "true":
            return {
                "connected": False,
                "error": "Not a Git repository",
            }

        branch = self.run_git(
            "branch", "--show-current"
        ) or "DETACHED"

        repo_name = self.repo_path.name

        status = self.run_git(
            "status", "--porcelain"
        ) or ""

        staged = 0
        modified = 0
        untracked = 0

        for line in status.splitlines():
            if len(line) < 3:
                continue

            index_status = line[0]
            worktree_status = line[1]

            if index_status in "MADRCU":
                staged += 1

            if worktree_status in "MDU":
                modified += 1

            if index_status == "?":
                untracked += 1

        last_commit = self.run_git(
            "log", "-1", "--format=%h %s"
        ) or "No commits"

        return {
            "connected": True,
            "repository": repo_name,
            "branch": branch,
            "clean": len(status) == 0,
            "staged": staged,
            "modified": modified,
            "untracked": untracked,
            "last_commit": last_commit,
        }
