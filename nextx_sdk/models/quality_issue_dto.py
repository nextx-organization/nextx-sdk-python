from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quality_issue_dto_cause_group import check_quality_issue_dto_cause_group
from ..models.quality_issue_dto_cause_group import QualityIssueDtoCauseGroup
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.held_stock_detail_dto import HeldStockDetailDto
  from ..models.quality_issue_action_dto import QualityIssueActionDto
  from ..models.quality_issue_step_log import QualityIssueStepLog
  from ..models.quality_issue_summary_dto import QualityIssueSummaryDto





T = TypeVar("T", bound="QualityIssueDto")



@_attrs_define
class QualityIssueDto:
    

    summary: QualityIssueSummaryDto | Unset = UNSET
    description: None | str | Unset = UNSET
    """ Mô tả """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    lot_id: None | Unset | UUID = UNSET
    """ Id lô hàng """
    qty: float | None | Unset = UNSET
    """ Số lượng """
    order_id: None | Unset | UUID = UNSET
    """ Id lệnh sản xuất """
    order_code: None | str | Unset = UNSET
    """ Mã lệnh sản xuất """
    inspection_id: None | Unset | UUID = UNSET
    """ Id phiếu kiểm """
    inspection_code: None | str | Unset = UNSET
    """ Mã phiếu kiểm """
    containment_note: None | str | Unset = UNSET
    """ Cách khoanh vùng """
    root_cause: None | str | Unset = UNSET
    """ Nguyên nhân gốc """
    cause_group: QualityIssueDtoCauseGroup | Unset = UNSET
    """ Nhóm nguyên nhân: `PEOPLE` con người, `MACHINE` máy, `MATERIAL` vật tư, `METHOD` phương pháp, `MEASUREMENT`
    đo lường, `ENVIRONMENT` môi trường """
    effectiveness_note: None | str | Unset = UNSET
    """ Kết quả kiểm tra hiệu quả """
    step_logs: list[QualityIssueStepLog] | None | Unset = UNSET
    """ Lịch sử chuyển bước """
    actions: list[QualityIssueActionDto] | None | Unset = UNSET
    """ Các hành động """
    holds: list[HeldStockDetailDto] | None | Unset = UNSET
    """ Các lần khoá hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.held_stock_detail_dto import HeldStockDetailDto # noqa: PLC0415
        from ..models.quality_issue_action_dto import QualityIssueActionDto # noqa: PLC0415
        from ..models.quality_issue_step_log import QualityIssueStepLog # noqa: PLC0415
        from ..models.quality_issue_summary_dto import QualityIssueSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        elif isinstance(self.lot_id, UUID):
            lot_id = str(self.lot_id)
        else:
            lot_id = self.lot_id

        qty: float | None | Unset
        if isinstance(self.qty, Unset):
            qty = UNSET
        else:
            qty = self.qty

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        inspection_id: None | str | Unset
        if isinstance(self.inspection_id, Unset):
            inspection_id = UNSET
        elif isinstance(self.inspection_id, UUID):
            inspection_id = str(self.inspection_id)
        else:
            inspection_id = self.inspection_id

        inspection_code: None | str | Unset
        if isinstance(self.inspection_code, Unset):
            inspection_code = UNSET
        else:
            inspection_code = self.inspection_code

        containment_note: None | str | Unset
        if isinstance(self.containment_note, Unset):
            containment_note = UNSET
        else:
            containment_note = self.containment_note

        root_cause: None | str | Unset
        if isinstance(self.root_cause, Unset):
            root_cause = UNSET
        else:
            root_cause = self.root_cause

        cause_group: str | Unset = UNSET
        if not isinstance(self.cause_group, Unset):
            cause_group = self.cause_group


        effectiveness_note: None | str | Unset
        if isinstance(self.effectiveness_note, Unset):
            effectiveness_note = UNSET
        else:
            effectiveness_note = self.effectiveness_note

        step_logs: list[dict[str, Any]] | None | Unset
        if isinstance(self.step_logs, Unset):
            step_logs = UNSET
        elif isinstance(self.step_logs, list):
            step_logs = []
            for step_logs_type_0_item_data in self.step_logs:
                step_logs_type_0_item = step_logs_type_0_item_data.to_dict()
                step_logs.append(step_logs_type_0_item)


        else:
            step_logs = self.step_logs

        actions: list[dict[str, Any]] | None | Unset
        if isinstance(self.actions, Unset):
            actions = UNSET
        elif isinstance(self.actions, list):
            actions = []
            for actions_type_0_item_data in self.actions:
                actions_type_0_item = actions_type_0_item_data.to_dict()
                actions.append(actions_type_0_item)


        else:
            actions = self.actions

        holds: list[dict[str, Any]] | None | Unset
        if isinstance(self.holds, Unset):
            holds = UNSET
        elif isinstance(self.holds, list):
            holds = []
            for holds_type_0_item_data in self.holds:
                holds_type_0_item = holds_type_0_item_data.to_dict()
                holds.append(holds_type_0_item)


        else:
            holds = self.holds


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if summary is not UNSET:
            field_dict["summary"] = summary
        if description is not UNSET:
            field_dict["description"] = description
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if qty is not UNSET:
            field_dict["qty"] = qty
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if inspection_id is not UNSET:
            field_dict["inspectionId"] = inspection_id
        if inspection_code is not UNSET:
            field_dict["inspectionCode"] = inspection_code
        if containment_note is not UNSET:
            field_dict["containmentNote"] = containment_note
        if root_cause is not UNSET:
            field_dict["rootCause"] = root_cause
        if cause_group is not UNSET:
            field_dict["causeGroup"] = cause_group
        if effectiveness_note is not UNSET:
            field_dict["effectivenessNote"] = effectiveness_note
        if step_logs is not UNSET:
            field_dict["stepLogs"] = step_logs
        if actions is not UNSET:
            field_dict["actions"] = actions
        if holds is not UNSET:
            field_dict["holds"] = holds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.held_stock_detail_dto import HeldStockDetailDto # noqa: PLC0415
        from ..models.quality_issue_action_dto import QualityIssueActionDto # noqa: PLC0415
        from ..models.quality_issue_step_log import QualityIssueStepLog # noqa: PLC0415
        from ..models.quality_issue_summary_dto import QualityIssueSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: QualityIssueSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = QualityIssueSummaryDto.from_dict(_summary)




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_lot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lot_id_type_0 = UUID(data)



                return lot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lot_id = _parse_lot_id(d.pop("lotId", UNSET))


        def _parse_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty = _parse_qty(d.pop("qty", UNSET))


        def _parse_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_id_type_0 = UUID(data)



                return order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_inspection_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                inspection_id_type_0 = UUID(data)



                return inspection_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        inspection_id = _parse_inspection_id(d.pop("inspectionId", UNSET))


        def _parse_inspection_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inspection_code = _parse_inspection_code(d.pop("inspectionCode", UNSET))


        def _parse_containment_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        containment_note = _parse_containment_note(d.pop("containmentNote", UNSET))


        def _parse_root_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        root_cause = _parse_root_cause(d.pop("rootCause", UNSET))


        _cause_group = d.pop("causeGroup", UNSET)
        cause_group: QualityIssueDtoCauseGroup | Unset
        if isinstance(_cause_group,  Unset):
            cause_group = UNSET
        else:
            cause_group = check_quality_issue_dto_cause_group(_cause_group)




        def _parse_effectiveness_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effectiveness_note = _parse_effectiveness_note(d.pop("effectivenessNote", UNSET))


        def _parse_step_logs(data: object) -> list[QualityIssueStepLog] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                step_logs_type_0 = []
                _step_logs_type_0 = data
                for step_logs_type_0_item_data in (_step_logs_type_0):
                    step_logs_type_0_item = QualityIssueStepLog.from_dict(step_logs_type_0_item_data)



                    step_logs_type_0.append(step_logs_type_0_item)

                return step_logs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QualityIssueStepLog] | None | Unset, data)

        step_logs = _parse_step_logs(d.pop("stepLogs", UNSET))


        def _parse_actions(data: object) -> list[QualityIssueActionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                actions_type_0 = []
                _actions_type_0 = data
                for actions_type_0_item_data in (_actions_type_0):
                    actions_type_0_item = QualityIssueActionDto.from_dict(actions_type_0_item_data)



                    actions_type_0.append(actions_type_0_item)

                return actions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QualityIssueActionDto] | None | Unset, data)

        actions = _parse_actions(d.pop("actions", UNSET))


        def _parse_holds(data: object) -> list[HeldStockDetailDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                holds_type_0 = []
                _holds_type_0 = data
                for holds_type_0_item_data in (_holds_type_0):
                    holds_type_0_item = HeldStockDetailDto.from_dict(holds_type_0_item_data)



                    holds_type_0.append(holds_type_0_item)

                return holds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HeldStockDetailDto] | None | Unset, data)

        holds = _parse_holds(d.pop("holds", UNSET))


        quality_issue_dto = cls(
            summary=summary,
            description=description,
            branch_id=branch_id,
            lot_id=lot_id,
            qty=qty,
            order_id=order_id,
            order_code=order_code,
            inspection_id=inspection_id,
            inspection_code=inspection_code,
            containment_note=containment_note,
            root_cause=root_cause,
            cause_group=cause_group,
            effectiveness_note=effectiveness_note,
            step_logs=step_logs,
            actions=actions,
            holds=holds,
        )

        return quality_issue_dto

