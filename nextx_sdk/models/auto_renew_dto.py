from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.auto_renew_cancel_dto import AutoRenewCancelDto





T = TypeVar("T", bound="AutoRenewDto")



@_attrs_define
class AutoRenewDto:
    

    provider: None | str
    """ Nhà cung cấp """
    status: None | str
    """ Trạng thái """
    lead_days: int
    """ Thu trước hạn bao nhiêu ngày """
    failed_count: int
    """ Số lần lỗi """
    cancel: AutoRenewCancelDto
    stop_kind: None | str | Unset = UNSET
    card_masked: None | str | Unset = UNSET
    """ Số thẻ đã che bớt """
    next_charge_date: datetime.date | None | Unset = UNSET
    """ Ngày thu kế tiếp """
    stopped_at: datetime.datetime | None | Unset = UNSET
    """ Dừng lúc """
    stopped_by_name: None | str | Unset = UNSET
    """ Người dừng """
    stop_reason_code: None | str | Unset = UNSET
    today_charge: None | str | Unset = UNSET
    linked_contract_count: int | None | Unset = UNSET
    """ Số hợp đồng liên kết """





    def to_dict(self) -> dict[str, Any]:
        from ..models.auto_renew_cancel_dto import AutoRenewCancelDto # noqa: PLC0415
        provider: None | str
        provider = self.provider

        status: None | str
        status = self.status

        lead_days = self.lead_days

        failed_count = self.failed_count

        cancel = self.cancel.to_dict()

        stop_kind: None | str | Unset
        if isinstance(self.stop_kind, Unset):
            stop_kind = UNSET
        else:
            stop_kind = self.stop_kind

        card_masked: None | str | Unset
        if isinstance(self.card_masked, Unset):
            card_masked = UNSET
        else:
            card_masked = self.card_masked

        next_charge_date: None | str | Unset
        if isinstance(self.next_charge_date, Unset):
            next_charge_date = UNSET
        elif isinstance(self.next_charge_date, datetime.date):
            next_charge_date = self.next_charge_date.isoformat()
        else:
            next_charge_date = self.next_charge_date

        stopped_at: None | str | Unset
        if isinstance(self.stopped_at, Unset):
            stopped_at = UNSET
        elif isinstance(self.stopped_at, datetime.datetime):
            stopped_at = self.stopped_at.isoformat()
        else:
            stopped_at = self.stopped_at

        stopped_by_name: None | str | Unset
        if isinstance(self.stopped_by_name, Unset):
            stopped_by_name = UNSET
        else:
            stopped_by_name = self.stopped_by_name

        stop_reason_code: None | str | Unset
        if isinstance(self.stop_reason_code, Unset):
            stop_reason_code = UNSET
        else:
            stop_reason_code = self.stop_reason_code

        today_charge: None | str | Unset
        if isinstance(self.today_charge, Unset):
            today_charge = UNSET
        else:
            today_charge = self.today_charge

        linked_contract_count: int | None | Unset
        if isinstance(self.linked_contract_count, Unset):
            linked_contract_count = UNSET
        else:
            linked_contract_count = self.linked_contract_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "provider": provider,
            "status": status,
            "leadDays": lead_days,
            "failedCount": failed_count,
            "cancel": cancel,
        })
        if stop_kind is not UNSET:
            field_dict["stopKind"] = stop_kind
        if card_masked is not UNSET:
            field_dict["cardMasked"] = card_masked
        if next_charge_date is not UNSET:
            field_dict["nextChargeDate"] = next_charge_date
        if stopped_at is not UNSET:
            field_dict["stoppedAt"] = stopped_at
        if stopped_by_name is not UNSET:
            field_dict["stoppedByName"] = stopped_by_name
        if stop_reason_code is not UNSET:
            field_dict["stopReasonCode"] = stop_reason_code
        if today_charge is not UNSET:
            field_dict["todayCharge"] = today_charge
        if linked_contract_count is not UNSET:
            field_dict["linkedContractCount"] = linked_contract_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auto_renew_cancel_dto import AutoRenewCancelDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_provider(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider = _parse_provider(d.pop("provider"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        lead_days = d.pop("leadDays")

        failed_count = d.pop("failedCount")

        cancel = AutoRenewCancelDto.from_dict(d.pop("cancel"))




        def _parse_stop_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stop_kind = _parse_stop_kind(d.pop("stopKind", UNSET))


        def _parse_card_masked(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        card_masked = _parse_card_masked(d.pop("cardMasked", UNSET))


        def _parse_next_charge_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_charge_date_type_0 = datetime.date.fromisoformat(data)



                return next_charge_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        next_charge_date = _parse_next_charge_date(d.pop("nextChargeDate", UNSET))


        def _parse_stopped_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stopped_at_type_0 = datetime.datetime.fromisoformat(data)



                return stopped_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        stopped_at = _parse_stopped_at(d.pop("stoppedAt", UNSET))


        def _parse_stopped_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stopped_by_name = _parse_stopped_by_name(d.pop("stoppedByName", UNSET))


        def _parse_stop_reason_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stop_reason_code = _parse_stop_reason_code(d.pop("stopReasonCode", UNSET))


        def _parse_today_charge(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        today_charge = _parse_today_charge(d.pop("todayCharge", UNSET))


        def _parse_linked_contract_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        linked_contract_count = _parse_linked_contract_count(d.pop("linkedContractCount", UNSET))


        auto_renew_dto = cls(
            provider=provider,
            status=status,
            lead_days=lead_days,
            failed_count=failed_count,
            cancel=cancel,
            stop_kind=stop_kind,
            card_masked=card_masked,
            next_charge_date=next_charge_date,
            stopped_at=stopped_at,
            stopped_by_name=stopped_by_name,
            stop_reason_code=stop_reason_code,
            today_charge=today_charge,
            linked_contract_count=linked_contract_count,
        )

        return auto_renew_dto

