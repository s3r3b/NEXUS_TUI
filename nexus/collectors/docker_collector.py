
import docker
from docker.errors import DockerException, APIError


class DockerCollector:
    """Collects Docker container information (read-only)."""

    def __init__(self):
        self.client = None

    def connect(self) -> bool:
        try:
            self.client = docker.from_env()
            self.client.ping()
            return True

        except DockerException:
            self.client = None
            return False

    def get_containers(self) -> dict:
        if self.client is None:
            if not self.connect():
                return {
                    "connected": False,
                    "containers": [],
                    "error": "Docker Engine unavailable",
                }

        try:
            containers = self.client.containers.list(all=True)

            result = []

            for container in containers:
                result.append({
                    "name": container.name,
                    "id": container.short_id,
                    "status": container.status,
                "image": container.attrs.get(
    "Config", {}
).get("Image", "unknown"),
                })

            return {
                "connected": True,
                "containers": result,
                "error": None,
            }

        except (DockerException, APIError) as error:
            self.client = None

            return {
                "connected": False,
                "containers": [],
                "error": str(error),
            }
