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

if TYPE_CHECKING:
  from ..models.group_block_dto import GroupBlockDto





T = TypeVar("T", bound="StayGroupDto")



@_attrs_define
class StayGroupDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    name: None | str | Unset = UNSET
    """ Tên """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    arrival: datetime.date | Unset = UNSET
    """ Ngày đến """
    departure: datetime.date | Unset = UNSET
    """ Ngày đi """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    release_on: datetime.date | None | Unset = UNSET
    """ Ngày trả lại phòng giữ chưa dùng """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    blocks: list[GroupBlockDto] | None | Unset = UNSET
    """ Số phòng giữ theo loại """
    reservations: int | Unset = UNSET
    """ Số đặt phòng của đoàn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.group_block_dto import GroupBlockDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        arrival: str | Unset = UNSET
        if not isinstance(self.arrival, Unset):
            arrival = self.arrival.isoformat()

        departure: str | Unset = UNSET
        if not isinstance(self.departure, Unset):
            departure = self.departure.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        release_on: None | str | Unset
        if isinstance(self.release_on, Unset):
            release_on = UNSET
        elif isinstance(self.release_on, datetime.date):
            release_on = self.release_on.isoformat()
        else:
            release_on = self.release_on

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        blocks: list[dict[str, Any]] | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        elif isinstance(self.blocks, list):
            blocks = []
            for blocks_type_0_item_data in self.blocks:
                blocks_type_0_item = blocks_type_0_item_data.to_dict()
                blocks.append(blocks_type_0_item)


        else:
            blocks = self.blocks

        reservations = self.reservations


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if name is not UNSET:
            field_dict["name"] = name
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if arrival is not UNSET:
            field_dict["arrival"] = arrival
        if departure is not UNSET:
            field_dict["departure"] = departure
        if status is not UNSET:
            field_dict["status"] = status
        if release_on is not UNSET:
            field_dict["releaseOn"] = release_on
        if note is not UNSET:
            field_dict["note"] = note
        if blocks is not UNSET:
            field_dict["blocks"] = blocks
        if reservations is not UNSET:
            field_dict["reservations"] = reservations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_block_dto import GroupBlockDto # noqa: PLC0415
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


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        _arrival = d.pop("arrival", UNSET)
        arrival: datetime.date | Unset
        if isinstance(_arrival,  Unset):
            arrival = UNSET
        else:
            arrival = datetime.date.fromisoformat(_arrival)




        _departure = d.pop("departure", UNSET)
        departure: datetime.date | Unset
        if isinstance(_departure,  Unset):
            departure = UNSET
        else:
            departure = datetime.date.fromisoformat(_departure)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_release_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_on_type_0 = datetime.date.fromisoformat(data)



                return release_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        release_on = _parse_release_on(d.pop("releaseOn", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_blocks(data: object) -> list[GroupBlockDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blocks_type_0 = []
                _blocks_type_0 = data
                for blocks_type_0_item_data in (_blocks_type_0):
                    blocks_type_0_item = GroupBlockDto.from_dict(blocks_type_0_item_data)



                    blocks_type_0.append(blocks_type_0_item)

                return blocks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GroupBlockDto] | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))


        reservations = d.pop("reservations", UNSET)

        stay_group_dto = cls(
            id=id,
            code=code,
            branch_id=branch_id,
            name=name,
            contact_id=contact_id,
            arrival=arrival,
            departure=departure,
            status=status,
            release_on=release_on,
            note=note,
            blocks=blocks,
            reservations=reservations,
        )

        return stay_group_dto

