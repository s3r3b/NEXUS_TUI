
import time
import psutil


class SystemCollector:
    """Collects system resource metrics."""

    def __init__(self):
        self.previous_net = psutil.net_io_counters()
        self.previous_time = psutil.time.time()

    def get_metrics(self) -> dict:
        memory = psutil.virtual_memory()
        cpu = psutil.cpu_percent(interval=None)

        # Disk usage
        disk = psutil.disk_usage("C:\\")

        # Network speed
        current_net = psutil.net_io_counters()
        current_time = psutil.time.time()

        elapsed = current_time - self.previous_time

        download_speed = 0
        upload_speed = 0

        if elapsed > 0:
            download_speed = (
                current_net.bytes_recv - self.previous_net.bytes_recv
            ) / elapsed

            upload_speed = (
                current_net.bytes_sent - self.previous_net.bytes_sent
            ) / elapsed

        self.previous_net = current_net
        self.previous_time = current_time

        return {
            "cpu_percent": cpu,
            "ram_percent": memory.percent,
            "ram_used_gb": round(memory.used / (1024 ** 3), 2),
            "ram_total_gb": round(memory.total / (1024 ** 3), 2),
            "disk_percent": disk.percent,
            "disk_used_gb": round(disk.used / (1024 ** 3), 2),
            "disk_total_gb": round(disk.total / (1024 ** 3), 2),
            "download_mbps": round(download_speed * 8 / 1_000_000, 2),
            "upload_mbps": round(upload_speed * 8 / 1_000_000, 2),
        }
