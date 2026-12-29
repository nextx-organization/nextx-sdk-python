from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.leave_segment_dto import LeaveSegmentDto





T = TypeVar("T", bound="ApproveLeaveRequest")



@_attrs_define
class ApproveLeaveRequest:
    

    notes: None | str | Unset = UNSET
    """ Ghi chú """
    segments: list[LeaveSegmentDto] | None | Unset = UNSET
    """ Các đoạn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.leave_segment_dto import LeaveSegmentDto # noqa: PLC0415
        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        segments: list[dict[str, Any]] | None | Unset
        if isinstance(self.segments, Unset):
            segments = UNSET
        elif isinstance(self.segments, list):
            segments = []
            for segments_type_0_item_data in self.segments:
                segments_type_0_item = segments_type_0_item_data.to_dict()
                segments.append(segments_type_0_item)


        else:
            segments = self.segments


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if notes is not UNSET:
            field_dict["notes"] = notes
        if segments is not UNSET:
            field_dict["segments"] = segments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.leave_segment_dto import LeaveSegmentDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_segments(data: object) -> list[LeaveSegmentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segments_type_0 = []
                _segments_type_0 = data
                for segments_type_0_item_data in (_segments_type_0):
                    segments_type_0_item = LeaveSegmentDto.from_dict(segments_type_0_item_data)



                    segments_type_0.append(segments_type_0_item)

                return segments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeaveSegmentDto] | None | Unset, data)

        segments = _parse_segments(d.pop("segments", UNSET))


        approve_leave_request = cls(
            notes=notes,
            segments=segments,
        )

        return approve_leave_request

