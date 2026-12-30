from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.pipeline_stage_brief_dto import PipelineStageBriefDto





T = TypeVar("T", bound="PipelineDto")



@_attrs_define
class PipelineDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    is_system: bool | Unset = UNSET
    """ Có sẵn của hệ thống """
    order_index: int | Unset = UNSET
    """ Thứ tự """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    stage_count: int | Unset = UNSET
    """ Số bước """
    open_opportunity_count: int | Unset = UNSET
    """ Số cơ hội đang mở """
    stages: list[PipelineStageBriefDto] | None | Unset = UNSET
    """ Các bước """
    kind: None | str | Unset = UNSET
    """ Loại """
    process_state: None | str | Unset = UNSET
    """ Trạng thái quy trình """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pipeline_stage_brief_dto import PipelineStageBriefDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        is_default = self.is_default

        is_system = self.is_system

        order_index = self.order_index

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        stage_count = self.stage_count

        open_opportunity_count = self.open_opportunity_count

        stages: list[dict[str, Any]] | None | Unset
        if isinstance(self.stages, Unset):
            stages = UNSET
        elif isinstance(self.stages, list):
            stages = []
            for stages_type_0_item_data in self.stages:
                stages_type_0_item = stages_type_0_item_data.to_dict()
                stages.append(stages_type_0_item)


        else:
            stages = self.stages

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        process_state: None | str | Unset
        if isinstance(self.process_state, Unset):
            process_state = UNSET
        else:
            process_state = self.process_state


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if is_system is not UNSET:
            field_dict["isSystem"] = is_system
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if status is not UNSET:
            field_dict["status"] = status
        if stage_count is not UNSET:
            field_dict["stageCount"] = stage_count
        if open_opportunity_count is not UNSET:
            field_dict["openOpportunityCount"] = open_opportunity_count
        if stages is not UNSET:
            field_dict["stages"] = stages
        if kind is not UNSET:
            field_dict["kind"] = kind
        if process_state is not UNSET:
            field_dict["processState"] = process_state

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pipeline_stage_brief_dto import PipelineStageBriefDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        is_default = d.pop("isDefault", UNSET)

        is_system = d.pop("isSystem", UNSET)

        order_index = d.pop("orderIndex", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        stage_count = d.pop("stageCount", UNSET)

        open_opportunity_count = d.pop("openOpportunityCount", UNSET)

        def _parse_stages(data: object) -> list[PipelineStageBriefDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stages_type_0 = []
                _stages_type_0 = data
                for stages_type_0_item_data in (_stages_type_0):
                    stages_type_0_item = PipelineStageBriefDto.from_dict(stages_type_0_item_data)



                    stages_type_0.append(stages_type_0_item)

                return stages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PipelineStageBriefDto] | None | Unset, data)

        stages = _parse_stages(d.pop("stages", UNSET))


        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        def _parse_process_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        process_state = _parse_process_state(d.pop("processState", UNSET))


        pipeline_dto = cls(
            id=id,
            name=name,
            is_default=is_default,
            is_system=is_system,
            order_index=order_index,
            status=status,
            stage_count=stage_count,
            open_opportunity_count=open_opportunity_count,
            stages=stages,
            kind=kind,
            process_state=process_state,
        )

        return pipeline_dto

