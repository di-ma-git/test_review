from contextlib import contextmanager
from typing import Dict, Optional, Generator

from paramiko.ed25519key import Ed25519Key
from sshtunnel import SSHTunnelForwarder

from config import report_notification_config
from logger import logger


class SSHTunnelUtil:
    _active_tunnels: Dict[str, SSHTunnelForwarder] = {}

    def __init__(self):
        self.ssh_config = {}

    @contextmanager
    def create_tunnel(self, remote_host: str, remote_port: int = 443,
                      local_port: Optional[int] = None,
                      use_https: bool = True) -> Generator[str, None, None]:

        tunnel_key = f"{remote_host}:{remote_port}"
        tunnel = None

        try:
            if tunnel_key in self._active_tunnels:
                tunnel = self._active_tunnels[tunnel_key]

                if tunnel.is_active:
                    protocol = "https" if use_https else "http"
                    local_url = f"{protocol}://localhost:{tunnel.local_bind_port}"
                    logger.info(f"Using existing tunnel to {remote_host}:{remote_port}")
                    yield local_url
                    return

            logger.info(f"Creating SSH tunnel to {remote_host}:{remote_port}")

            tunnel = SSHTunnelForwarder(
                (report_notification_config.remote_server_host_ip, 22),
                ssh_username=report_notification_config.remote_server_user,
                ssh_pkey=Ed25519Key(filename=r'C:\Users\ksadmrizp-09366\.ssh\id_ed25519'),
                remote_bind_address=(remote_host, remote_port),
                local_bind_address=('127.0.0.1', local_port or 0)
            )

            tunnel.start()
            self._active_tunnels[tunnel_key] = tunnel

            protocol = "https" if use_https else "http"

            actual_port = tunnel.local_bind_port

            local_url = f"{protocol}://localhost:{actual_port}"
            logger.info(f"SSH tunnel established {local_url} -> {remote_host}:{remote_port}")
            yield local_url

        except Exception as e:
            logger.error(f"SSH tunnel error for {remote_host}: {e}")
            raise RuntimeError(f"SSH tunnel failed: {e}") from e

    def close_tunnel(self, remote_host: str, remote_port: int = 443):
        tunnel_key = f"{remote_host}:{remote_port}"
        if tunnel_key in self._active_tunnels:
            try:
                self._active_tunnels[tunnel_key].stop()
                del self._active_tunnels[tunnel_key]
                logger.info(f"Closed SSH tunnel to {remote_host}:{remote_port}")
            except Exception as e:
                logger.warning(f"Error closing tunnel {tunnel_key}: {e}")

    def close_all_tunnels(self):
        for tunnel_key, tunnel in list(self._active_tunnels.items()):
            try:
                tunnel.stop()
                logger.info(f"Closed tunnel: {tunnel_key}")
            except Exception as e:
                logger.warning(f"Error closing tunnel {tunnel_key}: {e}")

        self._active_tunnels.clear()

    def is_tunnel_active(self, remote_host: str, remote_port: int = 443) -> bool:
        tunnel_key = f"{remote_host}:{remote_port}"
        return (tunnel_key in self._active_tunnels and
                self._active_tunnels[tunnel_key].is_active)

ssh_tunnel_util = SSHTunnelUtil()
