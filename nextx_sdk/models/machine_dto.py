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
  from ..models.maintenance_dto import MaintenanceDto





T = TypeVar("T", bound="MachineDto")



@_attrs_define
class MachineDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    name: None | str | Unset = UNSET
    """ Tên """
    room_ids: list[UUID] | None | Unset = UNSET
    """ Id các phòng đặt máy """
    blocks_rooms: bool | Unset = UNSET
    """ `true` khi bảo trì máy thì khoá luôn phòng """
    finance_asset_id: None | Unset | UUID = UNSET
    """ Id tài sản cố định trong Tài chính """
    started_on: datetime.date | Unset = UNSET
    """ Ngày bắt đầu dùng """
    maintenance_every_days: int | Unset = UNSET
    """ Bảo trì mỗi bao nhiêu ngày """
    next_maintenance_on: datetime.date | None | Unset = UNSET
    """ Ngày bảo trì tới """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    sessions_run: int | None | Unset = UNSET
    """ Số dịch vụ đã làm ở các phòng gắn máy, `null` khi máy không gắn phòng """
    state: None | str | Unset = UNSET
    """ Tình trạng: `in_use` đang dùng, `scheduled` đã hẹn bảo trì, `maintenance` đang bảo trì, `overdue` quá hạn
    bảo trì, `retired` ngừng dùng """
    maintenance: MaintenanceDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.maintenance_dto import MaintenanceDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        room_ids: list[str] | None | Unset
        if isinstance(self.room_ids, Unset):
            room_ids = UNSET
        elif isinstance(self.room_ids, list):
            room_ids = []
            for room_ids_type_0_item_data in self.room_ids:
                room_ids_type_0_item = str(room_ids_type_0_item_data)
                room_ids.append(room_ids_type_0_item)


        else:
            room_ids = self.room_ids

        blocks_rooms = self.blocks_rooms

        finance_asset_id: None | str | Unset
        if isinstance(self.finance_asset_id, Unset):
            finance_asset_id = UNSET
        elif isinstance(self.finance_asset_id, UUID):
            finance_asset_id = str(self.finance_asset_id)
        else:
            finance_asset_id = self.finance_asset_id

        started_on: str | Unset = UNSET
        if not isinstance(self.started_on, Unset):
            started_on = self.started_on.isoformat()

        maintenance_every_days = self.maintenance_every_days

        next_maintenance_on: None | str | Unset
        if isinstance(self.next_maintenance_on, Unset):
            next_maintenance_on = UNSET
        elif isinstance(self.next_maintenance_on, datetime.date):
            next_maintenance_on = self.next_maintenance_on.isoformat()
        else:
            next_maintenance_on = self.next_maintenance_on

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        is_active = self.is_active

        sessions_run: int | None | Unset
        if isinstance(self.sessions_run, Unset):
            sessions_run = UNSET
        else:
            sessions_run = self.sessions_run

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        maintenance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.maintenance, Unset):
            maintenance = self.maintenance.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if name is not UNSET:
            field_dict["name"] = name
        if room_ids is not UNSET:
            field_dict["roomIds"] = room_ids
        if blocks_rooms is not UNSET:
            field_dict["blocksRooms"] = blocks_rooms
        if finance_asset_id is not UNSET:
            field_dict["financeAssetId"] = finance_asset_id
        if started_on is not UNSET:
            field_dict["startedOn"] = started_on
        if maintenance_every_days is not UNSET:
            field_dict["maintenanceEveryDays"] = maintenance_every_days
        if next_maintenance_on is not UNSET:
            field_dict["nextMaintenanceOn"] = next_maintenance_on
        if note is not UNSET:
            field_dict["note"] = note
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if sessions_run is not UNSET:
            field_dict["sessionsRun"] = sessions_run
        if state is not UNSET:
            field_dict["state"] = state
        if maintenance is not UNSET:
            field_dict["maintenance"] = maintenance

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.maintenance_dto import MaintenanceDto # noqa: PLC0415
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




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_room_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                room_ids_type_0 = []
                _room_ids_type_0 = data
                for room_ids_type_0_item_data in (_room_ids_type_0):
                    room_ids_type_0_item = UUID(room_ids_type_0_item_data)



                    room_ids_type_0.append(room_ids_type_0_item)

                return room_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        room_ids = _parse_room_ids(d.pop("roomIds", UNSET))


        blocks_rooms = d.pop("blocksRooms", UNSET)

        def _parse_finance_asset_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finance_asset_id_type_0 = UUID(data)



                return finance_asset_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        finance_asset_id = _parse_finance_asset_id(d.pop("financeAssetId", UNSET))


        _started_on = d.pop("startedOn", UNSET)
        started_on: datetime.date | Unset
        if isinstance(_started_on,  Unset):
            started_on = UNSET
        else:
            started_on = datetime.date.fromisoformat(_started_on)




        maintenance_every_days = d.pop("maintenanceEveryDays", UNSET)

        def _parse_next_maintenance_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_maintenance_on_type_0 = datetime.date.fromisoformat(data)



                return next_maintenance_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        next_maintenance_on = _parse_next_maintenance_on(d.pop("nextMaintenanceOn", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_sessions_run(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sessions_run = _parse_sessions_run(d.pop("sessionsRun", UNSET))


        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        _maintenance = d.pop("maintenance", UNSET)
        maintenance: MaintenanceDto | Unset
        if isinstance(_maintenance,  Unset):
            maintenance = UNSET
        else:
            maintenance = MaintenanceDto.from_dict(_maintenance)




        machine_dto = cls(
            id=id,
            branch_id=branch_id,
            name=name,
            room_ids=room_ids,
            blocks_rooms=blocks_rooms,
            finance_asset_id=finance_asset_id,
            started_on=started_on,
            maintenance_every_days=maintenance_every_days,
            next_maintenance_on=next_maintenance_on,
            note=note,
            is_active=is_active,
            sessions_run=sessions_run,
            state=state,
            maintenance=maintenance,
        )

        return machine_dto

