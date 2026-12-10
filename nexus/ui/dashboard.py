
from textual.app import App, ComposeResult
from textual import work
from textual.containers import Grid, Vertical
from textual.widgets import Header, Footer, Static

from nexus.collectors.system_collector import SystemCollector
from nexus.collectors.docker_collector import DockerCollector
from nexus.collectors.git_collector import GitCollector


class NexusApp(App):
    """NEXUS TUI - Developer Command Center."""

    TITLE = "NEXUS TUI"
    SUB_TITLE = "DEVELOPER COMMAND CENTER"

    CSS = """
    Screen {
        background: #08080D;
        color: #E4E4EC;
    }

    #dashboard {
        layout: grid;
        grid-size: 3 1;
        grid-columns: 1fr 1fr 1fr;
        grid-gutter: 1;
        padding: 1;
        height: 100%;
    }

    .panel {
        background: #12121A;
        border: round #A855F7;
        padding: 1;
        height: 100%;
    }

    .panel-title {
        color: #C084FC;
        text-style: bold;
        text-align: center;
        padding-bottom: 1;
    }

    .panel-content {
        color: #E4E4EC;
    }
    """

    def __init__(self):
        super().__init__()
        self.system_collector = SystemCollector()
        self.docker_collector = DockerCollector()
        self.git_collector = GitCollector()

    def compose(self) -> ComposeResult:
        yield Header()

        with Grid(id="dashboard"):

            # SYSTEM PANEL
            with Vertical(classes="panel"):
                yield Static(
                    "SYSTEM MONITOR",
                    classes="panel-title",
                )
                yield Static(
                    "CPU: WAITING\nRAM: WAITING",
                    id="system_metrics",
                    classes="panel-content",
                )

            # DOCKER PANEL
            with Vertical(classes="panel"):
                yield Static(
                    "DOCKER MONITOR",
                    classes="panel-title",
                )
                yield Static(
                    "ENGINE: WAITING\nCONTAINERS: WAITING",
                    id="docker_metrics",
                    classes="panel-content",
                )

            # GIT PANEL
            with Vertical(classes="panel"):
                yield Static(
                    "GIT MONITOR",
                    classes="panel-title",
                )
                yield Static(
                    "REPOSITORY: WAITING\nBRANCH: WAITING",
                    id="git_metrics",
                    classes="panel-content",
                )

        yield Footer()

    def on_mount(self) -> None:
        # SYSTEM: every second
        self.update_system_metrics()
        self.set_interval(1, self.update_system_metrics)

        # DOCKER: every 5 seconds
        self.update_docker_metrics()
        self.set_interval(5, self.update_docker_metrics)

        # GIT: every 3 seconds
        self.update_git_metrics()
        self.set_interval(3, self.update_git_metrics)

    def update_system_metrics(self) -> None:
        metrics = self.system_collector.get_metrics()

        system_widget = self.query_one(
            "#system_metrics",
            Static,
        )

        system_widget.update(
            f"CPU: {metrics['cpu_percent']}%\n"
            f"RAM: {metrics['ram_percent']}%\n"
            f"USED: {metrics['ram_used_gb']} GB\n"
            f"TOTAL: {metrics['ram_total_gb']} GB\n"
            f"DISK: {metrics['disk_percent']}%\n"
            f"DOWNLOAD: {metrics['download_mbps']} Mbps\n"
            f"UPLOAD: {metrics['upload_mbps']} Mbps"
        )

    @work(thread=True, exclusive=True)
    def update_docker_metrics(self) -> None:
        data = self.docker_collector.get_containers()

        self.call_from_thread(
            self.render_docker_metrics,
            data,
        )

    def render_docker_metrics(self, data: dict) -> None:
        docker_widget = self.query_one(
            "#docker_metrics",
            Static,
        )

        if not data["connected"]:
            docker_widget.update(
                "ENGINE: OFFLINE\n"
                "CONNECTION: FAILED\n"
                f"ERROR: {data['error']}"
            )
            return

        containers = data["containers"]

        running = sum(
            1 for container in containers
            if container["status"] == "running"
        )

        stopped = len(containers) - running

        lines = [
            "ENGINE: ONLINE",
            f"TOTAL: {len(containers)}",
            f"RUNNING: {running}",
            f"STOPPED: {stopped}",
            "",
            "CONTAINERS:",
        ]

        if not containers:
            lines.append("No containers found.")

        for container in containers:
            lines.append(
                f"{container['name']}: "
                f"{container['status'].upper()}"
            )

        docker_widget.update("\n".join(lines))

    @work(thread=True, exclusive=True)
    def update_git_metrics(self) -> None:
        data = self.git_collector.get_metrics()

        self.call_from_thread(
            self.render_git_metrics,
            data,
        )

    def render_git_metrics(self, data: dict) -> None:
        git_widget = self.query_one(
            "#git_metrics",
            Static,
        )

        if not data["connected"]:
            git_widget.update(
                "GIT: OFFLINE\n"
                f"ERROR: {data['error']}"
            )
            return

        status = "CLEAN" if data["clean"] else "DIRTY"

        git_widget.update(
            f"REPOSITORY: {data['repository']}\n"
            f"BRANCH: {data['branch']}\n"
            f"STATUS: {status}\n"
            f"STAGED: {data['staged']}\n"
            f"MODIFIED: {data['modified']}\n"
            f"UNTRACKED: {data['untracked']}\n"
            f"\nLAST COMMIT:\n"
            f"{data['last_commit']}"
        )


if __name__ == "__main__":
    NexusApp().run()
