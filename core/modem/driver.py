import time
from typing import Optional

import serial

from core.modem import at_commands as AT


class ModemDriver:
    def __init__(self, port: str = "COM3", baudrate: int = 57600, timeout_s: float = 1.0) -> None:
        self.port_name = port
        self.baudrate = baudrate
        self.timeout_s = timeout_s
        self.serial: Optional[serial.Serial] = None

    def open(self) -> None:
        self.serial = serial.Serial(self.port_name, self.baudrate, timeout=self.timeout_s)
        time.sleep(0.2)
        self._initialize_modem()

    def close(self) -> None:
        if self.serial and self.serial.is_open:
            self.serial.close()

    def _send(self, command: str) -> str:
        if not self.serial or not self.serial.is_open:
            raise RuntimeError("Modem non ouvert")
        data = (command + "\r").encode("ascii")
        self.serial.write(data)
        self.serial.flush()
        return self._read_response()

    def _read_response(self) -> str:
        if not self.serial:
            return ""
        lines = []
        start = time.time()
        while time.time() - start < 2.0:
            raw = self.serial.readline()
            if not raw:
                break
            try:
                lines.append(raw.decode("ascii", errors="ignore").strip())
            except Exception:
                continue
        return "\n".join(lines)

    def _initialize_modem(self) -> None:
        for cmd in AT.INIT_SEQUENCE:
            self._send(cmd)

    def answer(self) -> None:
        self._send(AT.ANSWER)

    def hangup(self) -> None:
        self._send(AT.HANGUP)

