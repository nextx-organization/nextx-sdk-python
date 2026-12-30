from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EquipmentRequest")



@_attrs_define
class EquipmentRequest:
    

    name: None | str
    """ Tên """
    branch_id: UUID
    """ Id chi nhánh """
    code: None | str | Unset = UNSET
    """ Mã """
    station_id: None | Unset | UUID = UNSET
    """ Id trạm làm việc """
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
    hours: float | Unset = UNSET
    """ Số giờ máy đã chạy """
    uses: float | Unset = UNSET
    """ Số lượt đã dùng """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        branch_id = str(self.branch_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        station_id: None | str | Unset
        if isinstance(self.station_id, Unset):
            station_id = UNSET
        elif isinstance(self.station_id, UUID):
            station_id = str(self.station_id)
        else:
            station_id = self.station_id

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

        hours = self.hours

        uses = self.uses


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "branchId": branch_id,
        })
        if code is not UNSET:
            field_dict["code"] = code
        if station_id is not UNSET:
            field_dict["stationId"] = station_id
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
        if hours is not UNSET:
            field_dict["hours"] = hours
        if uses is not UNSET:
            field_dict["uses"] = uses

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        branch_id = UUID(d.pop("branchId"))




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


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


        hours = d.pop("hours", UNSET)

        uses = d.pop("uses", UNSET)

        equipment_request = cls(
            name=name,
            branch_id=branch_id,
            code=code,
            station_id=station_id,
            model=model,
            serial_no=serial_no,
            purchased_on=purchased_on,
            asset_code=asset_code,
            warranty_until=warranty_until,
            supplier_id=supplier_id,
            responsible_id=responsible_id,
            is_active=is_active,
            note=note,
            hours=hours,
            uses=uses,
        )

        return equipment_request

