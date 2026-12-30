from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.channel_account_report_dto import ChannelAccountReportDto





T = TypeVar("T", bound="ChannelReportDto")



@_attrs_define
class ChannelReportDto:
    

    channel_type: None | str | Unset = UNSET
    """ Loại kênh """
    account_count: int | Unset = UNSET
    accounts: list[ChannelAccountReportDto] | None | Unset = UNSET
    conversations: int | Unset = UNSET
    """ Các hội thoại """
    messages: int | Unset = UNSET
    avg_first_response_seconds: float | None | Unset = UNSET
    resolved_pct: float | Unset = UNSET
    sla_breached: int | None | Unset = UNSET
    """ Đã quá hạn phản hồi """
    revenue_won: float | Unset = UNSET
    sparkline: list[int] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_account_report_dto import ChannelAccountReportDto # noqa: PLC0415
        channel_type: None | str | Unset
        if isinstance(self.channel_type, Unset):
            channel_type = UNSET
        else:
            channel_type = self.channel_type

        account_count = self.account_count

        accounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.accounts, Unset):
            accounts = UNSET
        elif isinstance(self.accounts, list):
            accounts = []
            for accounts_type_0_item_data in self.accounts:
                accounts_type_0_item = accounts_type_0_item_data.to_dict()
                accounts.append(accounts_type_0_item)


        else:
            accounts = self.accounts

        conversations = self.conversations

        messages = self.messages

        avg_first_response_seconds: float | None | Unset
        if isinstance(self.avg_first_response_seconds, Unset):
            avg_first_response_seconds = UNSET
        else:
            avg_first_response_seconds = self.avg_first_response_seconds

        resolved_pct = self.resolved_pct

        sla_breached: int | None | Unset
        if isinstance(self.sla_breached, Unset):
            sla_breached = UNSET
        else:
            sla_breached = self.sla_breached

        revenue_won = self.revenue_won

        sparkline: list[int] | None | Unset
        if isinstance(self.sparkline, Unset):
            sparkline = UNSET
        elif isinstance(self.sparkline, list):
            sparkline = self.sparkline


        else:
            sparkline = self.sparkline


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if account_count is not UNSET:
            field_dict["accountCount"] = account_count
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if messages is not UNSET:
            field_dict["messages"] = messages
        if avg_first_response_seconds is not UNSET:
            field_dict["avgFirstResponseSeconds"] = avg_first_response_seconds
        if resolved_pct is not UNSET:
            field_dict["resolvedPct"] = resolved_pct
        if sla_breached is not UNSET:
            field_dict["slaBreached"] = sla_breached
        if revenue_won is not UNSET:
            field_dict["revenueWon"] = revenue_won
        if sparkline is not UNSET:
            field_dict["sparkline"] = sparkline

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_account_report_dto import ChannelAccountReportDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_channel_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_type = _parse_channel_type(d.pop("channelType", UNSET))


        account_count = d.pop("accountCount", UNSET)

        def _parse_accounts(data: object) -> list[ChannelAccountReportDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                accounts_type_0 = []
                _accounts_type_0 = data
                for accounts_type_0_item_data in (_accounts_type_0):
                    accounts_type_0_item = ChannelAccountReportDto.from_dict(accounts_type_0_item_data)



                    accounts_type_0.append(accounts_type_0_item)

                return accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChannelAccountReportDto] | None | Unset, data)

        accounts = _parse_accounts(d.pop("accounts", UNSET))


        conversations = d.pop("conversations", UNSET)

        messages = d.pop("messages", UNSET)

        def _parse_avg_first_response_seconds(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_first_response_seconds = _parse_avg_first_response_seconds(d.pop("avgFirstResponseSeconds", UNSET))


        resolved_pct = d.pop("resolvedPct", UNSET)

        def _parse_sla_breached(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_breached = _parse_sla_breached(d.pop("slaBreached", UNSET))


        revenue_won = d.pop("revenueWon", UNSET)

        def _parse_sparkline(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sparkline_type_0 = cast(list[int], data)

                return sparkline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        sparkline = _parse_sparkline(d.pop("sparkline", UNSET))


        channel_report_dto = cls(
            channel_type=channel_type,
            account_count=account_count,
            accounts=accounts,
            conversations=conversations,
            messages=messages,
            avg_first_response_seconds=avg_first_response_seconds,
            resolved_pct=resolved_pct,
            sla_breached=sla_breached,
            revenue_won=revenue_won,
            sparkline=sparkline,
        )

        return channel_report_dto

