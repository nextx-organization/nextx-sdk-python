from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.contract_audit_log_dto_action import check_contract_audit_log_dto_action
from ..models.contract_audit_log_dto_action import ContractAuditLogDtoAction
from ..models.contract_audit_log_dto_actor_type import check_contract_audit_log_dto_actor_type
from ..models.contract_audit_log_dto_actor_type import ContractAuditLogDtoActorType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ContractAuditLogDto")



@_attrs_define
class ContractAuditLogDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    action: ContractAuditLogDtoAction | Unset = UNSET
    actor_type: ContractAuditLogDtoActorType | Unset = UNSET
    """ Loại người thực hiện """
    actor_id: None | Unset | UUID = UNSET
    """ Id người thực hiện """
    signer_id: None | Unset | UUID = UNSET
    """ Id người ký """
    details: None | str | Unset = UNSET
    """ Chi tiết """
    ip_address: None | str | Unset = UNSET
    """ Địa chỉ IP """
    occurred_at: datetime.datetime | Unset = UNSET
    """ Thời điểm xảy ra """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        actor_type: str | Unset = UNSET
        if not isinstance(self.actor_type, Unset):
            actor_type = self.actor_type


        actor_id: None | str | Unset
        if isinstance(self.actor_id, Unset):
            actor_id = UNSET
        elif isinstance(self.actor_id, UUID):
            actor_id = str(self.actor_id)
        else:
            actor_id = self.actor_id

        signer_id: None | str | Unset
        if isinstance(self.signer_id, Unset):
            signer_id = UNSET
        elif isinstance(self.signer_id, UUID):
            signer_id = str(self.signer_id)
        else:
            signer_id = self.signer_id

        details: None | str | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        else:
            details = self.details

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if action is not UNSET:
            field_dict["action"] = action
        if actor_type is not UNSET:
            field_dict["actorType"] = actor_type
        if actor_id is not UNSET:
            field_dict["actorId"] = actor_id
        if signer_id is not UNSET:
            field_dict["signerId"] = signer_id
        if details is not UNSET:
            field_dict["details"] = details
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at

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




        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        _action = d.pop("action", UNSET)
        action: ContractAuditLogDtoAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_contract_audit_log_dto_action(_action)




        _actor_type = d.pop("actorType", UNSET)
        actor_type: ContractAuditLogDtoActorType | Unset
        if isinstance(_actor_type,  Unset):
            actor_type = UNSET
        else:
            actor_type = check_contract_audit_log_dto_actor_type(_actor_type)




        def _parse_actor_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                actor_id_type_0 = UUID(data)



                return actor_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        actor_id = _parse_actor_id(d.pop("actorId", UNSET))


        def _parse_signer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signer_id_type_0 = UUID(data)



                return signer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        signer_id = _parse_signer_id(d.pop("signerId", UNSET))


        def _parse_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        details = _parse_details(d.pop("details", UNSET))


        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))


        _occurred_at = d.pop("occurredAt", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at,  Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)




        contract_audit_log_dto = cls(
            id=id,
            contract_id=contract_id,
            action=action,
            actor_type=actor_type,
            actor_id=actor_id,
            signer_id=signer_id,
            details=details,
            ip_address=ip_address,
            occurred_at=occurred_at,
        )

        return contract_audit_log_dto

