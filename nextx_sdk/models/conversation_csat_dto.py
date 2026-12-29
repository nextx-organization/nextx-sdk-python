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






T = TypeVar("T", bound="ConversationCsatDto")



@_attrs_define
class ConversationCsatDto:
    

    conversation_id: UUID | Unset = UNSET
    """ Id hội thoại """
    agent_id: None | Unset | UUID = UNSET
    """ Id nhân viên trực """
    score: int | Unset = UNSET
    """ Điểm """
    comment: None | str | Unset = UNSET
    """ Nhận xét """
    rated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm đánh giá """





    def to_dict(self) -> dict[str, Any]:
        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        agent_id: None | str | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        elif isinstance(self.agent_id, UUID):
            agent_id = str(self.agent_id)
        else:
            agent_id = self.agent_id

        score = self.score

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        rated_at: str | Unset = UNSET
        if not isinstance(self.rated_at, Unset):
            rated_at = self.rated_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if score is not UNSET:
            field_dict["score"] = score
        if comment is not UNSET:
            field_dict["comment"] = comment
        if rated_at is not UNSET:
            field_dict["ratedAt"] = rated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _conversation_id = d.pop("conversationId", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id,  Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)




        def _parse_agent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_id_type_0 = UUID(data)



                return agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        agent_id = _parse_agent_id(d.pop("agentId", UNSET))


        score = d.pop("score", UNSET)

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        _rated_at = d.pop("ratedAt", UNSET)
        rated_at: datetime.datetime | Unset
        if isinstance(_rated_at,  Unset):
            rated_at = UNSET
        else:
            rated_at = datetime.datetime.fromisoformat(_rated_at)




        conversation_csat_dto = cls(
            conversation_id=conversation_id,
            agent_id=agent_id,
            score=score,
            comment=comment,
            rated_at=rated_at,
        )

        return conversation_csat_dto

