from enum import Enum, auto
from typing import Optional

from core.modem.driver import ModemDriver


class CallState(Enum):
    IDLE = auto()
    RINGING = auto()
    GREETING = auto()
    RECORDING = auto()
    HANGUP = auto()


class CallFlowEngine:
    def __init__(self, modem: ModemDriver) -> None:
        self.modem = modem
        self.state: CallState = CallState.IDLE
        self.current_caller_id: Optional[str] = None

    def on_ring(self, caller_id: Optional[str]) -> None:
        self.state = CallState.RINGING
        self.current_caller_id = caller_id
        # Pour l'instant: répondre immédiatement
        self.modem.answer()
        self.state = CallState.GREETING
        # TODO: jouer un prompt puis passer en RECORDING

    def on_timeout_or_end(self) -> None:
        self.modem.hangup()
        self.state = CallState.HANGUP

