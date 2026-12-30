from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.tool_dto_condition import check_tool_dto_condition
from ..models.tool_dto_condition import ToolDtoCondition
from ..models.tool_dto_life_end_action import check_tool_dto_life_end_action
from ..models.tool_dto_life_end_action import ToolDtoLifeEndAction
from ..models.tool_dto_status import check_tool_dto_status
from ..models.tool_dto_status import ToolDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.tool_running_at_dto import ToolRunningAtDto
  from ..models.tool_used_for_dto import ToolUsedForDto





T = TypeVar("T", bound="ToolDto")



@_attrs_define
class ToolDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    type_: None | str | Unset = UNSET
    """ Loại """
    status: ToolDtoStatus | Unset = UNSET
    """ Trạng thái """
    condition: ToolDtoCondition | Unset = UNSET
    """ Điều kiện """
    quantity: float | Unset = UNSET
    """ Số lượng """
    life_uses: float | None | Unset = UNSET
    """ Tuổi thọ, tính theo lượt dùng """
    used: float | Unset = UNSET
    """ Số đã dùng """
    remaining_pct: float | None | Unset = UNSET
    """ Tuổi thọ còn lại, % """
    warn_pct: float | Unset = UNSET
    """ Báo sắp hết khi tuổi thọ còn từ mức này trở xuống, % """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    station_id: None | Unset | UUID = UNSET
    """ Id trạm làm việc """
    spare_for_id: None | Unset | UUID = UNSET
    """ Là khuôn dự phòng cho khuôn có id này """
    spare_for_code: None | str | Unset = UNSET
    """ Là khuôn dự phòng cho khuôn có mã này """
    life_end_action: ToolDtoLifeEndAction | Unset = UNSET
    """ Khi hết tuổi thọ: `NONE` không làm gì, `PURCHASE` lập đề nghị mua, `MAINTENANCE` lập phiếu bảo trì """
    purchase_product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm sẽ mua thay thế """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    purchase_request_id: None | Unset | UUID = UNSET
    """ Id đề nghị mua """
    purchase_request_code: None | str | Unset = UNSET
    """ Mã đề nghị mua """
    count_from: datetime.datetime | None | Unset = UNSET
    """ Tính số đã dùng từ lúc """
    used_for: list[ToolUsedForDto] | None | Unset = UNSET
    """ Dùng cho các quy trình sản xuất """
    running_at: list[ToolRunningAtDto] | None | Unset = UNSET
    """ Đang dùng ở các lệnh sản xuất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.tool_running_at_dto import ToolRunningAtDto # noqa: PLC0415
        from ..models.tool_used_for_dto import ToolUsedForDto # noqa: PLC0415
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

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        condition: str | Unset = UNSET
        if not isinstance(self.condition, Unset):
            condition = self.condition


        quantity = self.quantity

        life_uses: float | None | Unset
        if isinstance(self.life_uses, Unset):
            life_uses = UNSET
        else:
            life_uses = self.life_uses

        used = self.used

        remaining_pct: float | None | Unset
        if isinstance(self.remaining_pct, Unset):
            remaining_pct = UNSET
        else:
            remaining_pct = self.remaining_pct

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

        spare_for_code: None | str | Unset
        if isinstance(self.spare_for_code, Unset):
            spare_for_code = UNSET
        else:
            spare_for_code = self.spare_for_code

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

        purchase_request_id: None | str | Unset
        if isinstance(self.purchase_request_id, Unset):
            purchase_request_id = UNSET
        elif isinstance(self.purchase_request_id, UUID):
            purchase_request_id = str(self.purchase_request_id)
        else:
            purchase_request_id = self.purchase_request_id

        purchase_request_code: None | str | Unset
        if isinstance(self.purchase_request_code, Unset):
            purchase_request_code = UNSET
        else:
            purchase_request_code = self.purchase_request_code

        count_from: None | str | Unset
        if isinstance(self.count_from, Unset):
            count_from = UNSET
        elif isinstance(self.count_from, datetime.datetime):
            count_from = self.count_from.isoformat()
        else:
            count_from = self.count_from

        used_for: list[dict[str, Any]] | None | Unset
        if isinstance(self.used_for, Unset):
            used_for = UNSET
        elif isinstance(self.used_for, list):
            used_for = []
            for used_for_type_0_item_data in self.used_for:
                used_for_type_0_item = used_for_type_0_item_data.to_dict()
                used_for.append(used_for_type_0_item)


        else:
            used_for = self.used_for

        running_at: list[dict[str, Any]] | None | Unset
        if isinstance(self.running_at, Unset):
            running_at = UNSET
        elif isinstance(self.running_at, list):
            running_at = []
            for running_at_type_0_item_data in self.running_at:
                running_at_type_0_item = running_at_type_0_item_data.to_dict()
                running_at.append(running_at_type_0_item)


        else:
            running_at = self.running_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if condition is not UNSET:
            field_dict["condition"] = condition
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if life_uses is not UNSET:
            field_dict["lifeUses"] = life_uses
        if used is not UNSET:
            field_dict["used"] = used
        if remaining_pct is not UNSET:
            field_dict["remainingPct"] = remaining_pct
        if warn_pct is not UNSET:
            field_dict["warnPct"] = warn_pct
        if location is not UNSET:
            field_dict["location"] = location
        if station_id is not UNSET:
            field_dict["stationId"] = station_id
        if spare_for_id is not UNSET:
            field_dict["spareForId"] = spare_for_id
        if spare_for_code is not UNSET:
            field_dict["spareForCode"] = spare_for_code
        if life_end_action is not UNSET:
            field_dict["lifeEndAction"] = life_end_action
        if purchase_product_id is not UNSET:
            field_dict["purchaseProductId"] = purchase_product_id
        if note is not UNSET:
            field_dict["note"] = note
        if purchase_request_id is not UNSET:
            field_dict["purchaseRequestId"] = purchase_request_id
        if purchase_request_code is not UNSET:
            field_dict["purchaseRequestCode"] = purchase_request_code
        if count_from is not UNSET:
            field_dict["countFrom"] = count_from
        if used_for is not UNSET:
            field_dict["usedFor"] = used_for
        if running_at is not UNSET:
            field_dict["runningAt"] = running_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tool_running_at_dto import ToolRunningAtDto # noqa: PLC0415
        from ..models.tool_used_for_dto import ToolUsedForDto # noqa: PLC0415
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


        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        _status = d.pop("status", UNSET)
        status: ToolDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_tool_dto_status(_status)




        _condition = d.pop("condition", UNSET)
        condition: ToolDtoCondition | Unset
        if isinstance(_condition,  Unset):
            condition = UNSET
        else:
            condition = check_tool_dto_condition(_condition)




        quantity = d.pop("quantity", UNSET)

        def _parse_life_uses(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        life_uses = _parse_life_uses(d.pop("lifeUses", UNSET))


        used = d.pop("used", UNSET)

        def _parse_remaining_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        remaining_pct = _parse_remaining_pct(d.pop("remainingPct", UNSET))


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


        def _parse_spare_for_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        spare_for_code = _parse_spare_for_code(d.pop("spareForCode", UNSET))


        _life_end_action = d.pop("lifeEndAction", UNSET)
        life_end_action: ToolDtoLifeEndAction | Unset
        if isinstance(_life_end_action,  Unset):
            life_end_action = UNSET
        else:
            life_end_action = check_tool_dto_life_end_action(_life_end_action)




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


        def _parse_purchase_request_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                purchase_request_id_type_0 = UUID(data)



                return purchase_request_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        purchase_request_id = _parse_purchase_request_id(d.pop("purchaseRequestId", UNSET))


        def _parse_purchase_request_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_request_code = _parse_purchase_request_code(d.pop("purchaseRequestCode", UNSET))


        def _parse_count_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                count_from_type_0 = datetime.datetime.fromisoformat(data)



                return count_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        count_from = _parse_count_from(d.pop("countFrom", UNSET))


        def _parse_used_for(data: object) -> list[ToolUsedForDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                used_for_type_0 = []
                _used_for_type_0 = data
                for used_for_type_0_item_data in (_used_for_type_0):
                    used_for_type_0_item = ToolUsedForDto.from_dict(used_for_type_0_item_data)



                    used_for_type_0.append(used_for_type_0_item)

                return used_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ToolUsedForDto] | None | Unset, data)

        used_for = _parse_used_for(d.pop("usedFor", UNSET))


        def _parse_running_at(data: object) -> list[ToolRunningAtDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                running_at_type_0 = []
                _running_at_type_0 = data
                for running_at_type_0_item_data in (_running_at_type_0):
                    running_at_type_0_item = ToolRunningAtDto.from_dict(running_at_type_0_item_data)



                    running_at_type_0.append(running_at_type_0_item)

                return running_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ToolRunningAtDto] | None | Unset, data)

        running_at = _parse_running_at(d.pop("runningAt", UNSET))


        tool_dto = cls(
            id=id,
            code=code,
            name=name,
            type_=type_,
            status=status,
            condition=condition,
            quantity=quantity,
            life_uses=life_uses,
            used=used,
            remaining_pct=remaining_pct,
            warn_pct=warn_pct,
            location=location,
            station_id=station_id,
            spare_for_id=spare_for_id,
            spare_for_code=spare_for_code,
            life_end_action=life_end_action,
            purchase_product_id=purchase_product_id,
            note=note,
            purchase_request_id=purchase_request_id,
            purchase_request_code=purchase_request_code,
            count_from=count_from,
            used_for=used_for,
            running_at=running_at,
        )

        return tool_dto

