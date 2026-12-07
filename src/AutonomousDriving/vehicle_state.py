from enum import Enum

class VehicleState (Enum):
    READY = "READY"
    DRIVING = "DRIVING"
    SLOWING = "SLOWING"
    STOPPED = "STOPPED"
    EMERGENCY = "EMERGENCY"
    PAUSED = "PAUSED"