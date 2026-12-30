from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.queue_report_item_dto import QueueReportItemDto
  from ..models.report_period_dto import ReportPeriodDto





T = TypeVar("T", bound="QueueReportDto")



@_attrs_define
class QueueReportDto:
    

    period: ReportPeriodDto | Unset = UNSET
    queues: list[QueueReportItemDto] | None | Unset = UNSET
    """ Các nhóm trực """





    def to_dict(self) -> dict[str, Any]:
        from ..models.queue_report_item_dto import QueueReportItemDto # noqa: PLC0415
        from ..models.report_period_dto import ReportPeriodDto # noqa: PLC0415
        period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.to_dict()

        queues: list[dict[str, Any]] | None | Unset
        if isinstance(self.queues, Unset):
            queues = UNSET
        elif isinstance(self.queues, list):
            queues = []
            for queues_type_0_item_data in self.queues:
                queues_type_0_item = queues_type_0_item_data.to_dict()
                queues.append(queues_type_0_item)


        else:
            queues = self.queues


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if period is not UNSET:
            field_dict["period"] = period
        if queues is not UNSET:
            field_dict["queues"] = queues

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.queue_report_item_dto import QueueReportItemDto # noqa: PLC0415
        from ..models.report_period_dto import ReportPeriodDto # noqa: PLC0415
        d = dict(src_dict)
        _period = d.pop("period", UNSET)
        period: ReportPeriodDto | Unset
        if isinstance(_period,  Unset):
            period = UNSET
        else:
            period = ReportPeriodDto.from_dict(_period)




        def _parse_queues(data: object) -> list[QueueReportItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                queues_type_0 = []
                _queues_type_0 = data
                for queues_type_0_item_data in (_queues_type_0):
                    queues_type_0_item = QueueReportItemDto.from_dict(queues_type_0_item_data)



                    queues_type_0.append(queues_type_0_item)

                return queues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueueReportItemDto] | None | Unset, data)

        queues = _parse_queues(d.pop("queues", UNSET))


        queue_report_dto = cls(
            period=period,
            queues=queues,
        )

        return queue_report_dto

