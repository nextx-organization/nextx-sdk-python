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
  from ..models.lead_stage_cell_dto import LeadStageCellDto





T = TypeVar("T", bound="LeadStageStaffRowDto")



@_attrs_define
class LeadStageStaffRowDto:
    

    staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    leads: int | Unset = UNSET
    """ Số lead """
    share: float | Unset = UNSET
    """ Tỷ trọng, % """
    no_stage: int | Unset = UNSET
    """ Số chưa phân bước """
    cells: list[LeadStageCellDto] | None | Unset = UNSET
    """ Số liệu từng ô """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_stage_cell_dto import LeadStageCellDto # noqa: PLC0415
        staff_id: None | str | Unset
        if isinstance(self.staff_id, Unset):
            staff_id = UNSET
        elif isinstance(self.staff_id, UUID):
            staff_id = str(self.staff_id)
        else:
            staff_id = self.staff_id

        leads = self.leads

        share = self.share

        no_stage = self.no_stage

        cells: list[dict[str, Any]] | None | Unset
        if isinstance(self.cells, Unset):
            cells = UNSET
        elif isinstance(self.cells, list):
            cells = []
            for cells_type_0_item_data in self.cells:
                cells_type_0_item = cells_type_0_item_data.to_dict()
                cells.append(cells_type_0_item)


        else:
            cells = self.cells


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
        if leads is not UNSET:
            field_dict["leads"] = leads
        if share is not UNSET:
            field_dict["share"] = share
        if no_stage is not UNSET:
            field_dict["noStage"] = no_stage
        if cells is not UNSET:
            field_dict["cells"] = cells

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_stage_cell_dto import LeadStageCellDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_staff_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                staff_id_type_0 = UUID(data)



                return staff_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        staff_id = _parse_staff_id(d.pop("staffId", UNSET))


        leads = d.pop("leads", UNSET)

        share = d.pop("share", UNSET)

        no_stage = d.pop("noStage", UNSET)

        def _parse_cells(data: object) -> list[LeadStageCellDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cells_type_0 = []
                _cells_type_0 = data
                for cells_type_0_item_data in (_cells_type_0):
                    cells_type_0_item = LeadStageCellDto.from_dict(cells_type_0_item_data)



                    cells_type_0.append(cells_type_0_item)

                return cells_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadStageCellDto] | None | Unset, data)

        cells = _parse_cells(d.pop("cells", UNSET))


        lead_stage_staff_row_dto = cls(
            staff_id=staff_id,
            leads=leads,
            share=share,
            no_stage=no_stage,
            cells=cells,
        )

        return lead_stage_staff_row_dto

