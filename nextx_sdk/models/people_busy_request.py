from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PeopleBusyRequest")



@_attrs_define
class PeopleBusyRequest:
    

    user_ids: list[UUID] | None
    """ Id các tài khoản """
    from_: datetime.datetime
    """ Từ ngày """
    to: datetime.datetime
    """ Đến ngày """





    def to_dict(self) -> dict[str, Any]:
        user_ids: list[str] | None
        if isinstance(self.user_ids, list):
            user_ids = []
            for user_ids_type_0_item_data in self.user_ids:
                user_ids_type_0_item = str(user_ids_type_0_item_data)
                user_ids.append(user_ids_type_0_item)


        else:
            user_ids = self.user_ids

        from_ = self.from_.isoformat()

        to = self.to.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "userIds": user_ids,
            "from": from_,
            "to": to,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_user_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                user_ids_type_0 = []
                _user_ids_type_0 = data
                for user_ids_type_0_item_data in (_user_ids_type_0):
                    user_ids_type_0_item = UUID(user_ids_type_0_item_data)



                    user_ids_type_0.append(user_ids_type_0_item)

                return user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        user_ids = _parse_user_ids(d.pop("userIds"))


        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        to = datetime.datetime.fromisoformat(d.pop("to"))




        people_busy_request = cls(
            user_ids=user_ids,
            from_=from_,
            to=to,
        )

        return people_busy_request

