from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.equipment_dto_condition import check_equipment_dto_condition
from ..models.equipment_dto_condition import EquipmentDtoCondition
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EquipmentDto")



@_attrs_define
class EquipmentDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    station_id: None | Unset | UUID = UNSET
    """ Id trạm làm việc """
    station_name: None | str | Unset = UNSET
    """ Tên trạm làm việc """
    model: None | str | Unset = UNSET
    """ Kiểu máy """
    serial_no: None | str | Unset = UNSET
    """ Số máy """
    purchased_on: datetime.date | None | Unset = UNSET
    """ Ngày mua """
    asset_code: None | str | Unset = UNSET
    """ Mã tài sản """
    warranty_until: datetime.date | None | Unset = UNSET
    """ Bảo hành đến ngày """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    responsible_id: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    condition: EquipmentDtoCondition | Unset = UNSET
    """ Điều kiện """
    hours: float | Unset = UNSET
    """ Số giờ máy đã chạy """
    uses: float | Unset = UNSET
    """ Số lượt đã dùng """
    count_from: datetime.datetime | Unset = UNSET
    """ Tính số đã dùng từ lúc """
    next_plan_name: None | str | Unset = UNSET
    """ Lần bảo trì tới """
    next_plan_on: datetime.date | None | Unset = UNSET
    """ Ngày bảo trì tới """
    is_plan_overdue: bool | Unset = UNSET
    """ Quá hạn bảo trì """
    open_order_count: int | Unset = UNSET
    """ Số phiếu bảo trì đang mở """
    down_since: datetime.datetime | None | Unset = UNSET
    """ Dừng máy từ lúc """
    open_downtime_id: None | Unset | UUID = UNSET
    """ Id lần dừng máy chưa kết thúc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        station_id: None | str | Unset
        if isinstance(self.station_id, Unset):
            station_id = UNSET
        elif isinstance(self.station_id, UUID):
            station_id = str(self.station_id)
        else:
            station_id = self.station_id

        station_name: None | str | Unset
        if isinstance(self.station_name, Unset):
            station_name = UNSET
        else:
            station_name = self.station_name

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        serial_no: None | str | Unset
        if isinstance(self.serial_no, Unset):
            serial_no = UNSET
        else:
            serial_no = self.serial_no

        purchased_on: None | str | Unset
        if isinstance(self.purchased_on, Unset):
            purchased_on = UNSET
        elif isinstance(self.purchased_on, datetime.date):
            purchased_on = self.purchased_on.isoformat()
        else:
            purchased_on = self.purchased_on

        asset_code: None | str | Unset
        if isinstance(self.asset_code, Unset):
            asset_code = UNSET
        else:
            asset_code = self.asset_code

        warranty_until: None | str | Unset
        if isinstance(self.warranty_until, Unset):
            warranty_until = UNSET
        elif isinstance(self.warranty_until, datetime.date):
            warranty_until = self.warranty_until.isoformat()
        else:
            warranty_until = self.warranty_until

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        responsible_id: None | str | Unset
        if isinstance(self.responsible_id, Unset):
            responsible_id = UNSET
        elif isinstance(self.responsible_id, UUID):
            responsible_id = str(self.responsible_id)
        else:
            responsible_id = self.responsible_id

        is_active = self.is_active

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        condition: str | Unset = UNSET
        if not isinstance(self.condition, Unset):
            condition = self.condition


        hours = self.hours

        uses = self.uses

        count_from: str | Unset = UNSET
        if not isinstance(self.count_from, Unset):
            count_from = self.count_from.isoformat()

        next_plan_name: None | str | Unset
        if isinstance(self.next_plan_name, Unset):
            next_plan_name = UNSET
        else:
            next_plan_name = self.next_plan_name

        next_plan_on: None | str | Unset
        if isinstance(self.next_plan_on, Unset):
            next_plan_on = UNSET
        elif isinstance(self.next_plan_on, datetime.date):
            next_plan_on = self.next_plan_on.isoformat()
        else:
            next_plan_on = self.next_plan_on

        is_plan_overdue = self.is_plan_overdue

        open_order_count = self.open_order_count

        down_since: None | str | Unset
        if isinstance(self.down_since, Unset):
            down_since = UNSET
        elif isinstance(self.down_since, datetime.datetime):
            down_since = self.down_since.isoformat()
        else:
            down_since = self.down_since

        open_downtime_id: None | str | Unset
        if isinstance(self.open_downtime_id, Unset):
            open_downtime_id = UNSET
        elif isinstance(self.open_downtime_id, UUID):
            open_downtime_id = str(self.open_downtime_id)
        else:
            open_downtime_id = self.open_downtime_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if station_id is not UNSET:
            field_dict["stationId"] = station_id
        if station_name is not UNSET:
            field_dict["stationName"] = station_name
        if model is not UNSET:
            field_dict["model"] = model
        if serial_no is not UNSET:
            field_dict["serialNo"] = serial_no
        if purchased_on is not UNSET:
            field_dict["purchasedOn"] = purchased_on
        if asset_code is not UNSET:
            field_dict["assetCode"] = asset_code
        if warranty_until is not UNSET:
            field_dict["warrantyUntil"] = warranty_until
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if responsible_id is not UNSET:
            field_dict["responsibleId"] = responsible_id
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if note is not UNSET:
            field_dict["note"] = note
        if condition is not UNSET:
            field_dict["condition"] = condition
        if hours is not UNSET:
            field_dict["hours"] = hours
        if uses is not UNSET:
            field_dict["uses"] = uses
        if count_from is not UNSET:
            field_dict["countFrom"] = count_from
        if next_plan_name is not UNSET:
            field_dict["nextPlanName"] = next_plan_name
        if next_plan_on is not UNSET:
            field_dict["nextPlanOn"] = next_plan_on
        if is_plan_overdue is not UNSET:
            field_dict["isPlanOverdue"] = is_plan_overdue
        if open_order_count is not UNSET:
            field_dict["openOrderCount"] = open_order_count
        if down_since is not UNSET:
            field_dict["downSince"] = down_since
        if open_downtime_id is not UNSET:
            field_dict["openDowntimeId"] = open_downtime_id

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_station_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                station_id_type_0 = UUID(data)



                return station_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        station_id = _parse_station_id(d.pop("stationId", UNSET))


        def _parse_station_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        station_name = _parse_station_name(d.pop("stationName", UNSET))


        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))


        def _parse_serial_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial_no = _parse_serial_no(d.pop("serialNo", UNSET))


        def _parse_purchased_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                purchased_on_type_0 = datetime.date.fromisoformat(data)



                return purchased_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        purchased_on = _parse_purchased_on(d.pop("purchasedOn", UNSET))


        def _parse_asset_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_code = _parse_asset_code(d.pop("assetCode", UNSET))


        def _parse_warranty_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warranty_until_type_0 = datetime.date.fromisoformat(data)



                return warranty_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        warranty_until = _parse_warranty_until(d.pop("warrantyUntil", UNSET))


        def _parse_supplier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supplier_id_type_0 = UUID(data)



                return supplier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        supplier_id = _parse_supplier_id(d.pop("supplierId", UNSET))


        def _parse_responsible_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responsible_id_type_0 = UUID(data)



                return responsible_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        responsible_id = _parse_responsible_id(d.pop("responsibleId", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        _condition = d.pop("condition", UNSET)
        condition: EquipmentDtoCondition | Unset
        if isinstance(_condition,  Unset):
            condition = UNSET
        else:
            condition = check_equipment_dto_condition(_condition)




        hours = d.pop("hours", UNSET)

        uses = d.pop("uses", UNSET)

        _count_from = d.pop("countFrom", UNSET)
        count_from: datetime.datetime | Unset
        if isinstance(_count_from,  Unset):
            count_from = UNSET
        else:
            count_from = datetime.datetime.fromisoformat(_count_from)




        def _parse_next_plan_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_plan_name = _parse_next_plan_name(d.pop("nextPlanName", UNSET))


        def _parse_next_plan_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_plan_on_type_0 = datetime.date.fromisoformat(data)



                return next_plan_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        next_plan_on = _parse_next_plan_on(d.pop("nextPlanOn", UNSET))


        is_plan_overdue = d.pop("isPlanOverdue", UNSET)

        open_order_count = d.pop("openOrderCount", UNSET)

        def _parse_down_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                down_since_type_0 = datetime.datetime.fromisoformat(data)



                return down_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        down_since = _parse_down_since(d.pop("downSince", UNSET))


        def _parse_open_downtime_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                open_downtime_id_type_0 = UUID(data)



                return open_downtime_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        open_downtime_id = _parse_open_downtime_id(d.pop("openDowntimeId", UNSET))


        equipment_dto = cls(
            id=id,
            code=code,
            name=name,
            branch_id=branch_id,
            station_id=station_id,
            station_name=station_name,
            model=model,
            serial_no=serial_no,
            purchased_on=purchased_on,
            asset_code=asset_code,
            warranty_until=warranty_until,
            supplier_id=supplier_id,
            responsible_id=responsible_id,
            is_active=is_active,
            note=note,
            condition=condition,
            hours=hours,
            uses=uses,
            count_from=count_from,
            next_plan_name=next_plan_name,
            next_plan_on=next_plan_on,
            is_plan_overdue=is_plan_overdue,
            open_order_count=open_order_count,
            down_since=down_since,
            open_downtime_id=open_downtime_id,
        )

        return equipment_dto

