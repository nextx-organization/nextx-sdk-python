from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.mrp_run_dto_status import check_mrp_run_dto_status
from ..models.mrp_run_dto_status import MrpRunDtoStatus
from ..models.mrp_run_dto_trigger import check_mrp_run_dto_trigger
from ..models.mrp_run_dto_trigger import MrpRunDtoTrigger
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="MrpRunDto")



@_attrs_define
class MrpRunDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    warehouse_id: None | Unset | UUID = UNSET
    """ Id kho """
    run_date: datetime.date | Unset = UNSET
    """ Ngày chạy """
    horizon_to: datetime.date | Unset = UNSET
    """ Tính nhu cầu tới ngày """
    include_sales_orders: bool | Unset = UNSET
    """ Có tính đơn bán hàng không """
    include_plan: bool | Unset = UNSET
    """ Có tính kế hoạch sản xuất không """
    apply_safety_stock: bool | Unset = UNSET
    """ Có tính tồn an toàn không """
    include_open_purchase_orders: bool | Unset = UNSET
    """ Có trừ hàng đang đặt mua không """
    include_open_production_orders: bool | Unset = UNSET
    """ Có trừ hàng đang sản xuất không """
    trigger: MrpRunDtoTrigger | Unset = UNSET
    """ Cách chạy: `MANUAL` bấm tay, `AUTO` tự động """
    status: MrpRunDtoStatus | Unset = UNSET
    """ Trạng thái """
    started_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bắt đầu """
    finished_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    item_count: int | Unset = UNSET
    """ Số mặt hàng đã tính """
    production_suggestion_count: int | Unset = UNSET
    """ Số đề xuất sản xuất """
    purchase_suggestion_count: int | Unset = UNSET
    """ Số đề xuất mua hàng """
    late_count: int | Unset = UNSET
    """ Số mặt hàng trễ hạn """
    warnings: list[str] | None | Unset = UNSET
    """ Các cảnh báo """
    created_by: None | Unset | UUID = UNSET
    """ Id người tạo """
    alert_count: int | Unset = UNSET
    """ Số cảnh báo """
    refreshed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tính lại gần nhất """
    transfer_suggestion_count: int | Unset = UNSET
    """ Số đề xuất chuyển kho """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        warehouse_id: None | str | Unset
        if isinstance(self.warehouse_id, Unset):
            warehouse_id = UNSET
        elif isinstance(self.warehouse_id, UUID):
            warehouse_id = str(self.warehouse_id)
        else:
            warehouse_id = self.warehouse_id

        run_date: str | Unset = UNSET
        if not isinstance(self.run_date, Unset):
            run_date = self.run_date.isoformat()

        horizon_to: str | Unset = UNSET
        if not isinstance(self.horizon_to, Unset):
            horizon_to = self.horizon_to.isoformat()

        include_sales_orders = self.include_sales_orders

        include_plan = self.include_plan

        apply_safety_stock = self.apply_safety_stock

        include_open_purchase_orders = self.include_open_purchase_orders

        include_open_production_orders = self.include_open_production_orders

        trigger: str | Unset = UNSET
        if not isinstance(self.trigger, Unset):
            trigger = self.trigger


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        item_count = self.item_count

        production_suggestion_count = self.production_suggestion_count

        purchase_suggestion_count = self.purchase_suggestion_count

        late_count = self.late_count

        warnings: list[str] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = self.warnings


        else:
            warnings = self.warnings

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        elif isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        alert_count = self.alert_count

        refreshed_at: None | str | Unset
        if isinstance(self.refreshed_at, Unset):
            refreshed_at = UNSET
        elif isinstance(self.refreshed_at, datetime.datetime):
            refreshed_at = self.refreshed_at.isoformat()
        else:
            refreshed_at = self.refreshed_at

        transfer_suggestion_count = self.transfer_suggestion_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if warehouse_id is not UNSET:
            field_dict["warehouseId"] = warehouse_id
        if run_date is not UNSET:
            field_dict["runDate"] = run_date
        if horizon_to is not UNSET:
            field_dict["horizonTo"] = horizon_to
        if include_sales_orders is not UNSET:
            field_dict["includeSalesOrders"] = include_sales_orders
        if include_plan is not UNSET:
            field_dict["includePlan"] = include_plan
        if apply_safety_stock is not UNSET:
            field_dict["applySafetyStock"] = apply_safety_stock
        if include_open_purchase_orders is not UNSET:
            field_dict["includeOpenPurchaseOrders"] = include_open_purchase_orders
        if include_open_production_orders is not UNSET:
            field_dict["includeOpenProductionOrders"] = include_open_production_orders
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if item_count is not UNSET:
            field_dict["itemCount"] = item_count
        if production_suggestion_count is not UNSET:
            field_dict["productionSuggestionCount"] = production_suggestion_count
        if purchase_suggestion_count is not UNSET:
            field_dict["purchaseSuggestionCount"] = purchase_suggestion_count
        if late_count is not UNSET:
            field_dict["lateCount"] = late_count
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if alert_count is not UNSET:
            field_dict["alertCount"] = alert_count
        if refreshed_at is not UNSET:
            field_dict["refreshedAt"] = refreshed_at
        if transfer_suggestion_count is not UNSET:
            field_dict["transferSuggestionCount"] = transfer_suggestion_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warehouse_id_type_0 = UUID(data)



                return warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        warehouse_id = _parse_warehouse_id(d.pop("warehouseId", UNSET))


        _run_date = d.pop("runDate", UNSET)
        run_date: datetime.date | Unset
        if isinstance(_run_date,  Unset):
            run_date = UNSET
        else:
            run_date = datetime.date.fromisoformat(_run_date)




        _horizon_to = d.pop("horizonTo", UNSET)
        horizon_to: datetime.date | Unset
        if isinstance(_horizon_to,  Unset):
            horizon_to = UNSET
        else:
            horizon_to = datetime.date.fromisoformat(_horizon_to)




        include_sales_orders = d.pop("includeSalesOrders", UNSET)

        include_plan = d.pop("includePlan", UNSET)

        apply_safety_stock = d.pop("applySafetyStock", UNSET)

        include_open_purchase_orders = d.pop("includeOpenPurchaseOrders", UNSET)

        include_open_production_orders = d.pop("includeOpenProductionOrders", UNSET)

        _trigger = d.pop("trigger", UNSET)
        trigger: MrpRunDtoTrigger | Unset
        if isinstance(_trigger,  Unset):
            trigger = UNSET
        else:
            trigger = check_mrp_run_dto_trigger(_trigger)




        _status = d.pop("status", UNSET)
        status: MrpRunDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_mrp_run_dto_status(_status)




        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at,  Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)




        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finishedAt", UNSET))


        item_count = d.pop("itemCount", UNSET)

        production_suggestion_count = d.pop("productionSuggestionCount", UNSET)

        purchase_suggestion_count = d.pop("purchaseSuggestionCount", UNSET)

        late_count = d.pop("lateCount", UNSET)

        def _parse_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))


        def _parse_created_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)



                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))


        alert_count = d.pop("alertCount", UNSET)

        def _parse_refreshed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refreshed_at_type_0 = datetime.datetime.fromisoformat(data)



                return refreshed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        refreshed_at = _parse_refreshed_at(d.pop("refreshedAt", UNSET))


        transfer_suggestion_count = d.pop("transferSuggestionCount", UNSET)

        mrp_run_dto = cls(
            id=id,
            branch_id=branch_id,
            warehouse_id=warehouse_id,
            run_date=run_date,
            horizon_to=horizon_to,
            include_sales_orders=include_sales_orders,
            include_plan=include_plan,
            apply_safety_stock=apply_safety_stock,
            include_open_purchase_orders=include_open_purchase_orders,
            include_open_production_orders=include_open_production_orders,
            trigger=trigger,
            status=status,
            started_at=started_at,
            finished_at=finished_at,
            item_count=item_count,
            production_suggestion_count=production_suggestion_count,
            purchase_suggestion_count=purchase_suggestion_count,
            late_count=late_count,
            warnings=warnings,
            created_by=created_by,
            alert_count=alert_count,
            refreshed_at=refreshed_at,
            transfer_suggestion_count=transfer_suggestion_count,
        )

        return mrp_run_dto

