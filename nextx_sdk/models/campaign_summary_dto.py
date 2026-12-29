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






T = TypeVar("T", bound="CampaignSummaryDto")



@_attrs_define
class CampaignSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    type_: None | str | Unset = UNSET
    """ Loại """
    dialer_mode: None | str | Unset = UNSET
    """ Cách quay số: `preview` xem trước rồi gọi, `progressive` lần lượt, `power` nhiều cuộc, `predictive` dự đoán
    """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    caller_id: None | str | Unset = UNSET
    """ Số điện thoại hiển thị khi gọi ra """
    concurrent_calls: int | Unset = UNSET
    """ Số cuộc gọi cùng lúc """
    total_contacts: int | Unset = UNSET
    """ Tổng số khách """
    called_contacts: int | Unset = UNSET
    """ Số khách đã gọi """
    completed_contacts: int | Unset = UNSET
    """ Số khách đã hoàn tất """
    pending_contacts: int | Unset = UNSET
    """ Số khách đang chờ gọi """
    progress_percent: float | Unset = UNSET
    """ Tiến độ, % """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    queue_name: None | str | Unset = UNSET
    """ Tên nhóm trực """
    done_contacts: int | Unset = UNSET
    """ Số khách đã gọi xong """
    active_run_id: None | Unset | UUID = UNSET
    """ Id lượt đang chạy """
    needs_update: bool | Unset = UNSET
    """ Cần cập nhật cấu hình """
    connect_mode: None | str | Unset = UNSET
    """ Gọi ai trước: `customer_first` khách, `agent_first` nhân viên """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        dialer_mode: None | str | Unset
        if isinstance(self.dialer_mode, Unset):
            dialer_mode = UNSET
        else:
            dialer_mode = self.dialer_mode

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        caller_id: None | str | Unset
        if isinstance(self.caller_id, Unset):
            caller_id = UNSET
        else:
            caller_id = self.caller_id

        concurrent_calls = self.concurrent_calls

        total_contacts = self.total_contacts

        called_contacts = self.called_contacts

        completed_contacts = self.completed_contacts

        pending_contacts = self.pending_contacts

        progress_percent = self.progress_percent

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        queue_id: None | str | Unset
        if isinstance(self.queue_id, Unset):
            queue_id = UNSET
        elif isinstance(self.queue_id, UUID):
            queue_id = str(self.queue_id)
        else:
            queue_id = self.queue_id

        queue_name: None | str | Unset
        if isinstance(self.queue_name, Unset):
            queue_name = UNSET
        else:
            queue_name = self.queue_name

        done_contacts = self.done_contacts

        active_run_id: None | str | Unset
        if isinstance(self.active_run_id, Unset):
            active_run_id = UNSET
        elif isinstance(self.active_run_id, UUID):
            active_run_id = str(self.active_run_id)
        else:
            active_run_id = self.active_run_id

        needs_update = self.needs_update

        connect_mode: None | str | Unset
        if isinstance(self.connect_mode, Unset):
            connect_mode = UNSET
        else:
            connect_mode = self.connect_mode


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if dialer_mode is not UNSET:
            field_dict["dialerMode"] = dialer_mode
        if status is not UNSET:
            field_dict["status"] = status
        if caller_id is not UNSET:
            field_dict["callerId"] = caller_id
        if concurrent_calls is not UNSET:
            field_dict["concurrentCalls"] = concurrent_calls
        if total_contacts is not UNSET:
            field_dict["totalContacts"] = total_contacts
        if called_contacts is not UNSET:
            field_dict["calledContacts"] = called_contacts
        if completed_contacts is not UNSET:
            field_dict["completedContacts"] = completed_contacts
        if pending_contacts is not UNSET:
            field_dict["pendingContacts"] = pending_contacts
        if progress_percent is not UNSET:
            field_dict["progressPercent"] = progress_percent
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if queue_name is not UNSET:
            field_dict["queueName"] = queue_name
        if done_contacts is not UNSET:
            field_dict["doneContacts"] = done_contacts
        if active_run_id is not UNSET:
            field_dict["activeRunId"] = active_run_id
        if needs_update is not UNSET:
            field_dict["needsUpdate"] = needs_update
        if connect_mode is not UNSET:
            field_dict["connectMode"] = connect_mode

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


        def _parse_dialer_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dialer_mode = _parse_dialer_mode(d.pop("dialerMode", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id = _parse_caller_id(d.pop("callerId", UNSET))


        concurrent_calls = d.pop("concurrentCalls", UNSET)

        total_contacts = d.pop("totalContacts", UNSET)

        called_contacts = d.pop("calledContacts", UNSET)

        completed_contacts = d.pop("completedContacts", UNSET)

        pending_contacts = d.pop("pendingContacts", UNSET)

        progress_percent = d.pop("progressPercent", UNSET)

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)



                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))


        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)



                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_queue_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queue_id_type_0 = UUID(data)



                return queue_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        queue_id = _parse_queue_id(d.pop("queueId", UNSET))


        def _parse_queue_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        queue_name = _parse_queue_name(d.pop("queueName", UNSET))


        done_contacts = d.pop("doneContacts", UNSET)

        def _parse_active_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                active_run_id_type_0 = UUID(data)



                return active_run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        active_run_id = _parse_active_run_id(d.pop("activeRunId", UNSET))


        needs_update = d.pop("needsUpdate", UNSET)

        def _parse_connect_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connect_mode = _parse_connect_mode(d.pop("connectMode", UNSET))


        campaign_summary_dto = cls(
            id=id,
            name=name,
            type_=type_,
            dialer_mode=dialer_mode,
            status=status,
            caller_id=caller_id,
            concurrent_calls=concurrent_calls,
            total_contacts=total_contacts,
            called_contacts=called_contacts,
            completed_contacts=completed_contacts,
            pending_contacts=pending_contacts,
            progress_percent=progress_percent,
            start_date=start_date,
            end_date=end_date,
            created_at=created_at,
            queue_id=queue_id,
            queue_name=queue_name,
            done_contacts=done_contacts,
            active_run_id=active_run_id,
            needs_update=needs_update,
            connect_mode=connect_mode,
        )

        return campaign_summary_dto

