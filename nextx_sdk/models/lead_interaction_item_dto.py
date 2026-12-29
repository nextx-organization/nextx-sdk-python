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






T = TypeVar("T", bound="LeadInteractionItemDto")



@_attrs_define
class LeadInteractionItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    kind: None | str | Unset = UNSET
    """ Loại """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_code: None | str | Unset = UNSET
    """ Mã khách """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    actor_id: None | Unset | UUID = UNSET
    """ Id người thực hiện """
    automated: bool | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    """ Thời điểm """
    stage_id: None | Unset | UUID = UNSET
    """ Id bước """
    stage_known: bool | Unset = UNSET
    from_status_id: None | Unset | UUID = UNSET
    to_status_id: None | Unset | UUID = UNSET
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    body: None | str | Unset = UNSET
    """ Nội dung """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        contact_code: None | str | Unset
        if isinstance(self.contact_code, Unset):
            contact_code = UNSET
        else:
            contact_code = self.contact_code

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        actor_id: None | str | Unset
        if isinstance(self.actor_id, Unset):
            actor_id = UNSET
        elif isinstance(self.actor_id, UUID):
            actor_id = str(self.actor_id)
        else:
            actor_id = self.actor_id

        automated = self.automated

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        stage_id: None | str | Unset
        if isinstance(self.stage_id, Unset):
            stage_id = UNSET
        elif isinstance(self.stage_id, UUID):
            stage_id = str(self.stage_id)
        else:
            stage_id = self.stage_id

        stage_known = self.stage_known

        from_status_id: None | str | Unset
        if isinstance(self.from_status_id, Unset):
            from_status_id = UNSET
        elif isinstance(self.from_status_id, UUID):
            from_status_id = str(self.from_status_id)
        else:
            from_status_id = self.from_status_id

        to_status_id: None | str | Unset
        if isinstance(self.to_status_id, Unset):
            to_status_id = UNSET
        elif isinstance(self.to_status_id, UUID):
            to_status_id = str(self.to_status_id)
        else:
            to_status_id = self.to_status_id

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_code is not UNSET:
            field_dict["contactCode"] = contact_code
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if actor_id is not UNSET:
            field_dict["actorId"] = actor_id
        if automated is not UNSET:
            field_dict["automated"] = automated
        if at is not UNSET:
            field_dict["at"] = at
        if stage_id is not UNSET:
            field_dict["stageId"] = stage_id
        if stage_known is not UNSET:
            field_dict["stageKnown"] = stage_known
        if from_status_id is not UNSET:
            field_dict["fromStatusId"] = from_status_id
        if to_status_id is not UNSET:
            field_dict["toStatusId"] = to_status_id
        if title is not UNSET:
            field_dict["title"] = title
        if body is not UNSET:
            field_dict["body"] = body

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




        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_contact_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_code = _parse_contact_code(d.pop("contactCode", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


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


        automated = d.pop("automated", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at,  Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)




        def _parse_stage_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stage_id_type_0 = UUID(data)



                return stage_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        stage_id = _parse_stage_id(d.pop("stageId", UNSET))


        stage_known = d.pop("stageKnown", UNSET)

        def _parse_from_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_status_id_type_0 = UUID(data)



                return from_status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        from_status_id = _parse_from_status_id(d.pop("fromStatusId", UNSET))


        def _parse_to_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                to_status_id_type_0 = UUID(data)



                return to_status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        to_status_id = _parse_to_status_id(d.pop("toStatusId", UNSET))


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("body", UNSET))


        lead_interaction_item_dto = cls(
            id=id,
            kind=kind,
            contact_id=contact_id,
            contact_code=contact_code,
            contact_name=contact_name,
            actor_id=actor_id,
            automated=automated,
            at=at,
            stage_id=stage_id,
            stage_known=stage_known,
            from_status_id=from_status_id,
            to_status_id=to_status_id,
            title=title,
            body=body,
        )

        return lead_interaction_item_dto

