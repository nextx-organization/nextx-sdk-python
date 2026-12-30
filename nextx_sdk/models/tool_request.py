from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.tool_request_life_end_action import check_tool_request_life_end_action
from ..models.tool_request_life_end_action import ToolRequestLifeEndAction
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ToolRequest")



@_attrs_define
class ToolRequest:
    

    code: None | str
    """ Mã """
    name: None | str
    """ Tên """
    type_: None | str | Unset = UNSET
    """ Loại """
    quantity: float | Unset = UNSET
    """ Số lượng """
    life_uses: float | None | Unset = UNSET
    """ Tuổi thọ, tính theo lượt dùng """
    warn_pct: float | Unset = UNSET
    """ Báo sắp hết khi tuổi thọ còn từ mức này trở xuống, % """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    station_id: None | Unset | UUID = UNSET
    """ Id trạm làm việc """
    spare_for_id: None | Unset | UUID = UNSET
    """ Là khuôn dự phòng cho khuôn có id này """
    life_end_action: ToolRequestLifeEndAction | Unset = UNSET
    """ Khi hết tuổi thọ: `NONE` không làm gì, `PURCHASE` lập đề nghị mua, `MAINTENANCE` lập phiếu bảo trì """
    purchase_product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm sẽ mua thay thế """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    used: float | Unset = UNSET
    """ Số đã dùng """





    def to_dict(self) -> dict[str, Any]:
        code: None | str
        code = self.code

        name: None | str
        name = self.name

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        quantity = self.quantity

        life_uses: float | None | Unset
        if isinstance(self.life_uses, Unset):
            life_uses = UNSET
        else:
            life_uses = self.life_uses

        warn_pct = self.warn_pct

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        station_id: None | str | Unset
        if isinstance(self.station_id, Unset):
            station_id = UNSET
        elif isinstance(self.station_id, UUID):
            station_id = str(self.station_id)
        else:
            station_id = self.station_id

        spare_for_id: None | str | Unset
        if isinstance(self.spare_for_id, Unset):
            spare_for_id = UNSET
        elif isinstance(self.spare_for_id, UUID):
            spare_for_id = str(self.spare_for_id)
        else:
            spare_for_id = self.spare_for_id

        life_end_action: str | Unset = UNSET
        if not isinstance(self.life_end_action, Unset):
            life_end_action = self.life_end_action


        purchase_product_id: None | str | Unset
        if isinstance(self.purchase_product_id, Unset):
            purchase_product_id = UNSET
        elif isinstance(self.purchase_product_id, UUID):
            purchase_product_id = str(self.purchase_product_id)
        else:
            purchase_product_id = self.purchase_product_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        used = self.used


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "code": code,
            "name": name,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if life_uses is not UNSET:
            field_dict["lifeUses"] = life_uses
        if warn_pct is not UNSET:
            field_dict["warnPct"] = warn_pct
        if location is not UNSET:
            field_dict["location"] = location
        if station_id is not UNSET:
            field_dict["stationId"] = station_id
        if spare_for_id is not UNSET:
            field_dict["spareForId"] = spare_for_id
        if life_end_action is not UNSET:
            field_dict["lifeEndAction"] = life_end_action
        if purchase_product_id is not UNSET:
            field_dict["purchaseProductId"] = purchase_product_id
        if note is not UNSET:
            field_dict["note"] = note
        if used is not UNSET:
            field_dict["used"] = used

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        quantity = d.pop("quantity", UNSET)

        def _parse_life_uses(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        life_uses = _parse_life_uses(d.pop("lifeUses", UNSET))


        warn_pct = d.pop("warnPct", UNSET)

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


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


        def _parse_spare_for_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                spare_for_id_type_0 = UUID(data)



                return spare_for_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        spare_for_id = _parse_spare_for_id(d.pop("spareForId", UNSET))


        _life_end_action = d.pop("lifeEndAction", UNSET)
        life_end_action: ToolRequestLifeEndAction | Unset
        if isinstance(_life_end_action,  Unset):
            life_end_action = UNSET
        else:
            life_end_action = check_tool_request_life_end_action(_life_end_action)




        def _parse_purchase_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                purchase_product_id_type_0 = UUID(data)



                return purchase_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        purchase_product_id = _parse_purchase_product_id(d.pop("purchaseProductId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        used = d.pop("used", UNSET)

        tool_request = cls(
            code=code,
            name=name,
            type_=type_,
            quantity=quantity,
            life_uses=life_uses,
            warn_pct=warn_pct,
            location=location,
            station_id=station_id,
            spare_for_id=spare_for_id,
            life_end_action=life_end_action,
            purchase_product_id=purchase_product_id,
            note=note,
            used=used,
        )

        return tool_request

