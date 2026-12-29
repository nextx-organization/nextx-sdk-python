from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CarrierCapabilityDto")



@_attrs_define
class CarrierCapabilityDto:
    

    carrier_code: None | str | Unset = UNSET
    """ Mã đơn vị vận chuyển """
    capabilities: list[str] | None | Unset = UNSET
    """ Những việc bạn được làm """
    active_poll_minutes: int | Unset = UNSET
    pending_poll_minutes: int | None | Unset = UNSET
    active_poll_seconds: int | Unset = UNSET
    pending_poll_seconds: int | None | Unset = UNSET
    poll_seconds: int | Unset = UNSET
    requires_coordinates: bool | Unset = UNSET
    quote_before_create: bool | Unset = UNSET
    driver_location: bool | Unset = UNSET
    supports_estimate_update: bool | Unset = UNSET
    supports_instant: bool | Unset = UNSET
    supports_return_info: bool | Unset = UNSET
    supports_redispatch: bool | Unset = UNSET
    supports_vouchers: bool | Unset = UNSET
    supports_address_directory: bool | Unset = UNSET
    supports_cancel_with_reason: bool | Unset = UNSET
    max_calls_per_minute_per_account: int | Unset = UNSET
    cancel_reasons: list[str] | None | Unset = UNSET
    default_search_timeout_minutes: int | Unset = UNSET
    search_timeout_min_minutes: int | Unset = UNSET
    search_timeout_max_minutes: int | Unset = UNSET
    supports_shop_directory: bool | Unset = UNSET
    webhook_header_name: None | str | Unset = UNSET
    editable_statuses: list[str] | None | Unset = UNSET
    supports_dropoff_points: bool | Unset = UNSET
    supports_hold_resolution: bool | Unset = UNSET
    supports_pick_address_directory: bool | Unset = UNSET
    supports_confirm_ready: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        carrier_code: None | str | Unset
        if isinstance(self.carrier_code, Unset):
            carrier_code = UNSET
        else:
            carrier_code = self.carrier_code

        capabilities: list[str] | None | Unset
        if isinstance(self.capabilities, Unset):
            capabilities = UNSET
        elif isinstance(self.capabilities, list):
            capabilities = self.capabilities


        else:
            capabilities = self.capabilities

        active_poll_minutes = self.active_poll_minutes

        pending_poll_minutes: int | None | Unset
        if isinstance(self.pending_poll_minutes, Unset):
            pending_poll_minutes = UNSET
        else:
            pending_poll_minutes = self.pending_poll_minutes

        active_poll_seconds = self.active_poll_seconds

        pending_poll_seconds: int | None | Unset
        if isinstance(self.pending_poll_seconds, Unset):
            pending_poll_seconds = UNSET
        else:
            pending_poll_seconds = self.pending_poll_seconds

        poll_seconds = self.poll_seconds

        requires_coordinates = self.requires_coordinates

        quote_before_create = self.quote_before_create

        driver_location = self.driver_location

        supports_estimate_update = self.supports_estimate_update

        supports_instant = self.supports_instant

        supports_return_info = self.supports_return_info

        supports_redispatch = self.supports_redispatch

        supports_vouchers = self.supports_vouchers

        supports_address_directory = self.supports_address_directory

        supports_cancel_with_reason = self.supports_cancel_with_reason

        max_calls_per_minute_per_account = self.max_calls_per_minute_per_account

        cancel_reasons: list[str] | None | Unset
        if isinstance(self.cancel_reasons, Unset):
            cancel_reasons = UNSET
        elif isinstance(self.cancel_reasons, list):
            cancel_reasons = self.cancel_reasons


        else:
            cancel_reasons = self.cancel_reasons

        default_search_timeout_minutes = self.default_search_timeout_minutes

        search_timeout_min_minutes = self.search_timeout_min_minutes

        search_timeout_max_minutes = self.search_timeout_max_minutes

        supports_shop_directory = self.supports_shop_directory

        webhook_header_name: None | str | Unset
        if isinstance(self.webhook_header_name, Unset):
            webhook_header_name = UNSET
        else:
            webhook_header_name = self.webhook_header_name

        editable_statuses: list[str] | None | Unset
        if isinstance(self.editable_statuses, Unset):
            editable_statuses = UNSET
        elif isinstance(self.editable_statuses, list):
            editable_statuses = self.editable_statuses


        else:
            editable_statuses = self.editable_statuses

        supports_dropoff_points = self.supports_dropoff_points

        supports_hold_resolution = self.supports_hold_resolution

        supports_pick_address_directory = self.supports_pick_address_directory

        supports_confirm_ready = self.supports_confirm_ready


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if carrier_code is not UNSET:
            field_dict["carrierCode"] = carrier_code
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if active_poll_minutes is not UNSET:
            field_dict["activePollMinutes"] = active_poll_minutes
        if pending_poll_minutes is not UNSET:
            field_dict["pendingPollMinutes"] = pending_poll_minutes
        if active_poll_seconds is not UNSET:
            field_dict["activePollSeconds"] = active_poll_seconds
        if pending_poll_seconds is not UNSET:
            field_dict["pendingPollSeconds"] = pending_poll_seconds
        if poll_seconds is not UNSET:
            field_dict["pollSeconds"] = poll_seconds
        if requires_coordinates is not UNSET:
            field_dict["requiresCoordinates"] = requires_coordinates
        if quote_before_create is not UNSET:
            field_dict["quoteBeforeCreate"] = quote_before_create
        if driver_location is not UNSET:
            field_dict["driverLocation"] = driver_location
        if supports_estimate_update is not UNSET:
            field_dict["supportsEstimateUpdate"] = supports_estimate_update
        if supports_instant is not UNSET:
            field_dict["supportsInstant"] = supports_instant
        if supports_return_info is not UNSET:
            field_dict["supportsReturnInfo"] = supports_return_info
        if supports_redispatch is not UNSET:
            field_dict["supportsRedispatch"] = supports_redispatch
        if supports_vouchers is not UNSET:
            field_dict["supportsVouchers"] = supports_vouchers
        if supports_address_directory is not UNSET:
            field_dict["supportsAddressDirectory"] = supports_address_directory
        if supports_cancel_with_reason is not UNSET:
            field_dict["supportsCancelWithReason"] = supports_cancel_with_reason
        if max_calls_per_minute_per_account is not UNSET:
            field_dict["maxCallsPerMinutePerAccount"] = max_calls_per_minute_per_account
        if cancel_reasons is not UNSET:
            field_dict["cancelReasons"] = cancel_reasons
        if default_search_timeout_minutes is not UNSET:
            field_dict["defaultSearchTimeoutMinutes"] = default_search_timeout_minutes
        if search_timeout_min_minutes is not UNSET:
            field_dict["searchTimeoutMinMinutes"] = search_timeout_min_minutes
        if search_timeout_max_minutes is not UNSET:
            field_dict["searchTimeoutMaxMinutes"] = search_timeout_max_minutes
        if supports_shop_directory is not UNSET:
            field_dict["supportsShopDirectory"] = supports_shop_directory
        if webhook_header_name is not UNSET:
            field_dict["webhookHeaderName"] = webhook_header_name
        if editable_statuses is not UNSET:
            field_dict["editableStatuses"] = editable_statuses
        if supports_dropoff_points is not UNSET:
            field_dict["supportsDropoffPoints"] = supports_dropoff_points
        if supports_hold_resolution is not UNSET:
            field_dict["supportsHoldResolution"] = supports_hold_resolution
        if supports_pick_address_directory is not UNSET:
            field_dict["supportsPickAddressDirectory"] = supports_pick_address_directory
        if supports_confirm_ready is not UNSET:
            field_dict["supportsConfirmReady"] = supports_confirm_ready

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_carrier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_code = _parse_carrier_code(d.pop("carrierCode", UNSET))


        def _parse_capabilities(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                capabilities_type_0 = cast(list[str], data)

                return capabilities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        capabilities = _parse_capabilities(d.pop("capabilities", UNSET))


        active_poll_minutes = d.pop("activePollMinutes", UNSET)

        def _parse_pending_poll_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pending_poll_minutes = _parse_pending_poll_minutes(d.pop("pendingPollMinutes", UNSET))


        active_poll_seconds = d.pop("activePollSeconds", UNSET)

        def _parse_pending_poll_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pending_poll_seconds = _parse_pending_poll_seconds(d.pop("pendingPollSeconds", UNSET))


        poll_seconds = d.pop("pollSeconds", UNSET)

        requires_coordinates = d.pop("requiresCoordinates", UNSET)

        quote_before_create = d.pop("quoteBeforeCreate", UNSET)

        driver_location = d.pop("driverLocation", UNSET)

        supports_estimate_update = d.pop("supportsEstimateUpdate", UNSET)

        supports_instant = d.pop("supportsInstant", UNSET)

        supports_return_info = d.pop("supportsReturnInfo", UNSET)

        supports_redispatch = d.pop("supportsRedispatch", UNSET)

        supports_vouchers = d.pop("supportsVouchers", UNSET)

        supports_address_directory = d.pop("supportsAddressDirectory", UNSET)

        supports_cancel_with_reason = d.pop("supportsCancelWithReason", UNSET)

        max_calls_per_minute_per_account = d.pop("maxCallsPerMinutePerAccount", UNSET)

        def _parse_cancel_reasons(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cancel_reasons_type_0 = cast(list[str], data)

                return cancel_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cancel_reasons = _parse_cancel_reasons(d.pop("cancelReasons", UNSET))


        default_search_timeout_minutes = d.pop("defaultSearchTimeoutMinutes", UNSET)

        search_timeout_min_minutes = d.pop("searchTimeoutMinMinutes", UNSET)

        search_timeout_max_minutes = d.pop("searchTimeoutMaxMinutes", UNSET)

        supports_shop_directory = d.pop("supportsShopDirectory", UNSET)

        def _parse_webhook_header_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_header_name = _parse_webhook_header_name(d.pop("webhookHeaderName", UNSET))


        def _parse_editable_statuses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                editable_statuses_type_0 = cast(list[str], data)

                return editable_statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        editable_statuses = _parse_editable_statuses(d.pop("editableStatuses", UNSET))


        supports_dropoff_points = d.pop("supportsDropoffPoints", UNSET)

        supports_hold_resolution = d.pop("supportsHoldResolution", UNSET)

        supports_pick_address_directory = d.pop("supportsPickAddressDirectory", UNSET)

        supports_confirm_ready = d.pop("supportsConfirmReady", UNSET)

        carrier_capability_dto = cls(
            carrier_code=carrier_code,
            capabilities=capabilities,
            active_poll_minutes=active_poll_minutes,
            pending_poll_minutes=pending_poll_minutes,
            active_poll_seconds=active_poll_seconds,
            pending_poll_seconds=pending_poll_seconds,
            poll_seconds=poll_seconds,
            requires_coordinates=requires_coordinates,
            quote_before_create=quote_before_create,
            driver_location=driver_location,
            supports_estimate_update=supports_estimate_update,
            supports_instant=supports_instant,
            supports_return_info=supports_return_info,
            supports_redispatch=supports_redispatch,
            supports_vouchers=supports_vouchers,
            supports_address_directory=supports_address_directory,
            supports_cancel_with_reason=supports_cancel_with_reason,
            max_calls_per_minute_per_account=max_calls_per_minute_per_account,
            cancel_reasons=cancel_reasons,
            default_search_timeout_minutes=default_search_timeout_minutes,
            search_timeout_min_minutes=search_timeout_min_minutes,
            search_timeout_max_minutes=search_timeout_max_minutes,
            supports_shop_directory=supports_shop_directory,
            webhook_header_name=webhook_header_name,
            editable_statuses=editable_statuses,
            supports_dropoff_points=supports_dropoff_points,
            supports_hold_resolution=supports_hold_resolution,
            supports_pick_address_directory=supports_pick_address_directory,
            supports_confirm_ready=supports_confirm_ready,
        )

        return carrier_capability_dto

