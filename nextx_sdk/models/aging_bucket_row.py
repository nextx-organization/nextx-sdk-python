from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="AgingBucketRow")



@_attrs_define
class AgingBucketRow:
    

    party_id: UUID | Unset = UNSET
    """ Id khách hàng hoặc nhà cung cấp """
    party_name: None | str | Unset = UNSET
    """ Tên khách hàng hoặc nhà cung cấp """
    party_code: None | str | Unset = UNSET
    """ Mã khách hàng hoặc nhà cung cấp """
    total_balance: float | Unset = UNSET
    """ Tổng còn nợ, VND """
    current: float | Unset = UNSET
    """ Chưa đến hạn, VND """
    days_1_to_30: float | Unset = UNSET
    """ Quá hạn 1 đến 30 ngày, VND """
    days_31_to_60: float | Unset = UNSET
    """ Quá hạn 31 đến 60 ngày, VND """
    days_61_to_90: float | Unset = UNSET
    """ Quá hạn 61 đến 90 ngày, VND """
    days_90_plus: float | Unset = UNSET
    """ Quá hạn trên 90 ngày, VND """





    def to_dict(self) -> dict[str, Any]:
        party_id: str | Unset = UNSET
        if not isinstance(self.party_id, Unset):
            party_id = str(self.party_id)

        party_name: None | str | Unset
        if isinstance(self.party_name, Unset):
            party_name = UNSET
        else:
            party_name = self.party_name

        party_code: None | str | Unset
        if isinstance(self.party_code, Unset):
            party_code = UNSET
        else:
            party_code = self.party_code

        total_balance = self.total_balance

        current = self.current

        days_1_to_30 = self.days_1_to_30

        days_31_to_60 = self.days_31_to_60

        days_61_to_90 = self.days_61_to_90

        days_90_plus = self.days_90_plus


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if party_id is not UNSET:
            field_dict["partyId"] = party_id
        if party_name is not UNSET:
            field_dict["partyName"] = party_name
        if party_code is not UNSET:
            field_dict["partyCode"] = party_code
        if total_balance is not UNSET:
            field_dict["totalBalance"] = total_balance
        if current is not UNSET:
            field_dict["current"] = current
        if days_1_to_30 is not UNSET:
            field_dict["days1To30"] = days_1_to_30
        if days_31_to_60 is not UNSET:
            field_dict["days31To60"] = days_31_to_60
        if days_61_to_90 is not UNSET:
            field_dict["days61To90"] = days_61_to_90
        if days_90_plus is not UNSET:
            field_dict["days90Plus"] = days_90_plus

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _party_id = d.pop("partyId", UNSET)
        party_id: UUID | Unset
        if isinstance(_party_id,  Unset):
            party_id = UNSET
        else:
            party_id = UUID(_party_id)




        def _parse_party_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_name = _parse_party_name(d.pop("partyName", UNSET))


        def _parse_party_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_code = _parse_party_code(d.pop("partyCode", UNSET))


        total_balance = d.pop("totalBalance", UNSET)

        current = d.pop("current", UNSET)

        days_1_to_30 = d.pop("days1To30", UNSET)

        days_31_to_60 = d.pop("days31To60", UNSET)

        days_61_to_90 = d.pop("days61To90", UNSET)

        days_90_plus = d.pop("days90Plus", UNSET)

        aging_bucket_row = cls(
            party_id=party_id,
            party_name=party_name,
            party_code=party_code,
            total_balance=total_balance,
            current=current,
            days_1_to_30=days_1_to_30,
            days_31_to_60=days_31_to_60,
            days_61_to_90=days_61_to_90,
            days_90_plus=days_90_plus,
        )

        return aging_bucket_row

