from cev.interfaces.v1 import common_pb2 as _common_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AckermannCommand(_message.Message):
    __slots__ = ("header", "steering_angle_rad", "speed_mps")
    HEADER_FIELD_NUMBER: _ClassVar[int]
    STEERING_ANGLE_RAD_FIELD_NUMBER: _ClassVar[int]
    SPEED_MPS_FIELD_NUMBER: _ClassVar[int]
    header: _common_pb2.Header
    steering_angle_rad: float
    speed_mps: float
    def __init__(self, header: _Optional[_Union[_common_pb2.Header, _Mapping]] = ..., steering_angle_rad: _Optional[float] = ..., speed_mps: _Optional[float] = ...) -> None: ...
