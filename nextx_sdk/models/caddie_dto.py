from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.caddie_dto_level import CaddieDtoLevel
from ..models.caddie_dto_level import check_caddie_dto_level
from ..models.caddie_dto_status import CaddieDtoStatus
from ..models.caddie_dto_status import check_caddie_dto_status
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CaddieDto")



@_attrs_define
class CaddieDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    caddie_code: None | str | Unset = UNSET
    """ Mã caddie """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    level: CaddieDtoLevel | Unset = UNSET
    """ Cấp """
    join_date: datetime.date | None | Unset = UNSET
    """ Ngày vào làm """
    status: CaddieDtoStatus | Unset = UNSET
    """ Trạng thái """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    is_terminated: bool | Unset = UNSET
    """ Đã nghỉ việc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        caddie_code: None | str | Unset
        if isinstance(self.caddie_code, Unset):
            caddie_code = UNSET
        else:
            caddie_code = self.caddie_code

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level


        join_date: None | str | Unset
        if isinstance(self.join_date, Unset):
            join_date = UNSET
        elif isinstance(self.join_date, datetime.date):
            join_date = self.join_date.isoformat()
        else:
            join_date = self.join_date

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        is_terminated = self.is_terminated


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if caddie_code is not UNSET:
            field_dict["caddieCode"] = caddie_code
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if level is not UNSET:
            field_dict["level"] = level
        if join_date is not UNSET:
            field_dict["joinDate"] = join_date
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if is_terminated is not UNSET:
            field_dict["isTerminated"] = is_terminated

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




        def _parse_caddie_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caddie_code = _parse_caddie_code(d.pop("caddieCode", UNSET))


        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        _level = d.pop("level", UNSET)
        level: CaddieDtoLevel | Unset
        if isinstance(_level,  Unset):
            level = UNSET
        else:
            level = check_caddie_dto_level(_level)




        def _parse_join_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                join_date_type_0 = datetime.date.fromisoformat(data)



                return join_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        join_date = _parse_join_date(d.pop("joinDate", UNSET))


        _status = d.pop("status", UNSET)
        status: CaddieDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_caddie_dto_status(_status)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        is_terminated = d.pop("isTerminated", UNSET)

        caddie_dto = cls(
            id=id,
            caddie_code=caddie_code,
            full_name=full_name,
            phone=phone,
            level=level,
            join_date=join_date,
            status=status,
            created_at=created_at,
            is_terminated=is_terminated,
        )

        return caddie_dto

