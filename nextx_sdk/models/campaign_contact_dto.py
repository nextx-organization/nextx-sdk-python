from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.campaign_contact_dto_status import CampaignContactDtoStatus
from ..models.campaign_contact_dto_status import check_campaign_contact_dto_status
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CampaignContactDto")



@_attrs_define
class CampaignContactDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    name: None | str | Unset = UNSET
    """ Tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    owner_user_id: None | Unset | UUID = UNSET
    """ Id tài khoản người phụ trách """
    owner_name: None | str | Unset = UNSET
    """ Tên người phụ trách """
    import_batch_id: None | Unset | UUID = UNSET
    """ Id lượt nhập tệp """
    import_batch_name: None | str | Unset = UNSET
    """ Tên lượt nhập tệp """
    status: CampaignContactDtoStatus | Unset = UNSET
    """ Trạng thái """
    attempts: int | Unset = UNSET
    """ Số lần đã thử """
    max_attempts: int | Unset = UNSET
    """ Số lần gọi lại tối đa cho mỗi khách """
    next_attempt_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gọi lại kế tiếp """
    result_code: None | str | Unset = UNSET
    """ Mã kết quả """
    result_label: None | str | Unset = UNSET
    """ Tên kết quả """
    result_note: None | str | Unset = UNSET
    """ Ghi chú kết quả """
    answered_by_agent_id: None | Unset | UUID = UNSET
    """ Id nhân viên đã nghe """
    answered_by_name: None | str | Unset = UNSET
    """ Tên nhân viên đã nghe """
    last_call_id: None | Unset | UUID = UNSET
    """ Id cuộc gọi gần nhất """
    skip_reason: None | str | Unset = UNSET
    """ Lý do bỏ qua """
    run_id: None | Unset | UUID = UNSET
    """ Id lượt chạy """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        crm_contact_id: None | str | Unset
        if isinstance(self.crm_contact_id, Unset):
            crm_contact_id = UNSET
        elif isinstance(self.crm_contact_id, UUID):
            crm_contact_id = str(self.crm_contact_id)
        else:
            crm_contact_id = self.crm_contact_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        owner_user_id: None | str | Unset
        if isinstance(self.owner_user_id, Unset):
            owner_user_id = UNSET
        elif isinstance(self.owner_user_id, UUID):
            owner_user_id = str(self.owner_user_id)
        else:
            owner_user_id = self.owner_user_id

        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        import_batch_id: None | str | Unset
        if isinstance(self.import_batch_id, Unset):
            import_batch_id = UNSET
        elif isinstance(self.import_batch_id, UUID):
            import_batch_id = str(self.import_batch_id)
        else:
            import_batch_id = self.import_batch_id

        import_batch_name: None | str | Unset
        if isinstance(self.import_batch_name, Unset):
            import_batch_name = UNSET
        else:
            import_batch_name = self.import_batch_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        attempts = self.attempts

        max_attempts = self.max_attempts

        next_attempt_at: None | str | Unset
        if isinstance(self.next_attempt_at, Unset):
            next_attempt_at = UNSET
        elif isinstance(self.next_attempt_at, datetime.datetime):
            next_attempt_at = self.next_attempt_at.isoformat()
        else:
            next_attempt_at = self.next_attempt_at

        result_code: None | str | Unset
        if isinstance(self.result_code, Unset):
            result_code = UNSET
        else:
            result_code = self.result_code

        result_label: None | str | Unset
        if isinstance(self.result_label, Unset):
            result_label = UNSET
        else:
            result_label = self.result_label

        result_note: None | str | Unset
        if isinstance(self.result_note, Unset):
            result_note = UNSET
        else:
            result_note = self.result_note

        answered_by_agent_id: None | str | Unset
        if isinstance(self.answered_by_agent_id, Unset):
            answered_by_agent_id = UNSET
        elif isinstance(self.answered_by_agent_id, UUID):
            answered_by_agent_id = str(self.answered_by_agent_id)
        else:
            answered_by_agent_id = self.answered_by_agent_id

        answered_by_name: None | str | Unset
        if isinstance(self.answered_by_name, Unset):
            answered_by_name = UNSET
        else:
            answered_by_name = self.answered_by_name

        last_call_id: None | str | Unset
        if isinstance(self.last_call_id, Unset):
            last_call_id = UNSET
        elif isinstance(self.last_call_id, UUID):
            last_call_id = str(self.last_call_id)
        else:
            last_call_id = self.last_call_id

        skip_reason: None | str | Unset
        if isinstance(self.skip_reason, Unset):
            skip_reason = UNSET
        else:
            skip_reason = self.skip_reason

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        elif isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if owner_user_id is not UNSET:
            field_dict["ownerUserId"] = owner_user_id
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name
        if import_batch_id is not UNSET:
            field_dict["importBatchId"] = import_batch_id
        if import_batch_name is not UNSET:
            field_dict["importBatchName"] = import_batch_name
        if status is not UNSET:
            field_dict["status"] = status
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if max_attempts is not UNSET:
            field_dict["maxAttempts"] = max_attempts
        if next_attempt_at is not UNSET:
            field_dict["nextAttemptAt"] = next_attempt_at
        if result_code is not UNSET:
            field_dict["resultCode"] = result_code
        if result_label is not UNSET:
            field_dict["resultLabel"] = result_label
        if result_note is not UNSET:
            field_dict["resultNote"] = result_note
        if answered_by_agent_id is not UNSET:
            field_dict["answeredByAgentId"] = answered_by_agent_id
        if answered_by_name is not UNSET:
            field_dict["answeredByName"] = answered_by_name
        if last_call_id is not UNSET:
            field_dict["lastCallId"] = last_call_id
        if skip_reason is not UNSET:
            field_dict["skipReason"] = skip_reason
        if run_id is not UNSET:
            field_dict["runId"] = run_id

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




        def _parse_crm_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_contact_id_type_0 = UUID(data)



                return crm_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_contact_id = _parse_crm_contact_id(d.pop("crmContactId", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_owner_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_user_id_type_0 = UUID(data)



                return owner_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_user_id = _parse_owner_user_id(d.pop("ownerUserId", UNSET))


        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_name = _parse_owner_name(d.pop("ownerName", UNSET))


        def _parse_import_batch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                import_batch_id_type_0 = UUID(data)



                return import_batch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        import_batch_id = _parse_import_batch_id(d.pop("importBatchId", UNSET))


        def _parse_import_batch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        import_batch_name = _parse_import_batch_name(d.pop("importBatchName", UNSET))


        _status = d.pop("status", UNSET)
        status: CampaignContactDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_campaign_contact_dto_status(_status)




        attempts = d.pop("attempts", UNSET)

        max_attempts = d.pop("maxAttempts", UNSET)

        def _parse_next_attempt_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_attempt_at_type_0 = datetime.datetime.fromisoformat(data)



                return next_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("nextAttemptAt", UNSET))


        def _parse_result_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_code = _parse_result_code(d.pop("resultCode", UNSET))


        def _parse_result_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_label = _parse_result_label(d.pop("resultLabel", UNSET))


        def _parse_result_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_note = _parse_result_note(d.pop("resultNote", UNSET))


        def _parse_answered_by_agent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answered_by_agent_id_type_0 = UUID(data)



                return answered_by_agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        answered_by_agent_id = _parse_answered_by_agent_id(d.pop("answeredByAgentId", UNSET))


        def _parse_answered_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        answered_by_name = _parse_answered_by_name(d.pop("answeredByName", UNSET))


        def _parse_last_call_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_call_id_type_0 = UUID(data)



                return last_call_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        last_call_id = _parse_last_call_id(d.pop("lastCallId", UNSET))


        def _parse_skip_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        skip_reason = _parse_skip_reason(d.pop("skipReason", UNSET))


        def _parse_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                run_id_type_0 = UUID(data)



                return run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        run_id = _parse_run_id(d.pop("runId", UNSET))


        campaign_contact_dto = cls(
            id=id,
            crm_contact_id=crm_contact_id,
            name=name,
            phone=phone,
            owner_user_id=owner_user_id,
            owner_name=owner_name,
            import_batch_id=import_batch_id,
            import_batch_name=import_batch_name,
            status=status,
            attempts=attempts,
            max_attempts=max_attempts,
            next_attempt_at=next_attempt_at,
            result_code=result_code,
            result_label=result_label,
            result_note=result_note,
            answered_by_agent_id=answered_by_agent_id,
            answered_by_name=answered_by_name,
            last_call_id=last_call_id,
            skip_reason=skip_reason,
            run_id=run_id,
        )

        return campaign_contact_dto

