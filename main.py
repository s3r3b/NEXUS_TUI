
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static


class NexusApp(App):
    """NEXUS TUI - Developer Command Center."""

    TITLE = "NEXUS TUI"
    SUB_TITLE = "Developer Command Center"

    CSS = """
    Screen {
        background: #08080D;
        color: #E4E4EC;
    }

    Static {
        color: #C084FC;
        content-align: center middle;
        height: 100%;
        border: round #A855F7;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("NEXUS TUI\n\nSYSTEM INITIALIZED")
        yield Footer()


if __name__ == "__main__":
    NexusApp().run()
