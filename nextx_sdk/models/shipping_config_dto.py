from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ShippingConfigDto")



@_attrs_define
class ShippingConfigDto:
    

    default_carrier_code: None | str | Unset = UNSET
    auto_assign_enabled: bool | Unset = UNSET
    cod_fee_percent: float | Unset = UNSET
    label_format: None | str | Unset = UNSET
    notify_pickup: bool | Unset = UNSET
    notify_delivered: bool | Unset = UNSET
    notify_failed: bool | Unset = UNSET
    return_policy_days: int | Unset = UNSET
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    inherit_common: bool | Unset = UNSET
    carrier_sort: None | str | Unset = UNSET
    cod_max_amount: float | None | Unset = UNSET
    cod_reconcile_cycle: None | str | Unset = UNSET
    label_auto_print: bool | Unset = UNSET
    label_merge: bool | Unset = UNSET
    notify_channel: None | str | Unset = UNSET
    notify_staff_pickup: bool | Unset = UNSET
    notify_staff_delivered: bool | Unset = UNSET
    notify_staff_failed: bool | Unset = UNSET
    has_branch_row: bool | Unset = UNSET
    partner_mode: None | str | Unset = UNSET
    auto_create_shipment: bool | Unset = UNSET
    cancel_order_on_carrier_cancel: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        default_carrier_code: None | str | Unset
        if isinstance(self.default_carrier_code, Unset):
            default_carrier_code = UNSET
        else:
            default_carrier_code = self.default_carrier_code

        auto_assign_enabled = self.auto_assign_enabled

        cod_fee_percent = self.cod_fee_percent

        label_format: None | str | Unset
        if isinstance(self.label_format, Unset):
            label_format = UNSET
        else:
            label_format = self.label_format

        notify_pickup = self.notify_pickup

        notify_delivered = self.notify_delivered

        notify_failed = self.notify_failed

        return_policy_days = self.return_policy_days

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        inherit_common = self.inherit_common

        carrier_sort: None | str | Unset
        if isinstance(self.carrier_sort, Unset):
            carrier_sort = UNSET
        else:
            carrier_sort = self.carrier_sort

        cod_max_amount: float | None | Unset
        if isinstance(self.cod_max_amount, Unset):
            cod_max_amount = UNSET
        else:
            cod_max_amount = self.cod_max_amount

        cod_reconcile_cycle: None | str | Unset
        if isinstance(self.cod_reconcile_cycle, Unset):
            cod_reconcile_cycle = UNSET
        else:
            cod_reconcile_cycle = self.cod_reconcile_cycle

        label_auto_print = self.label_auto_print

        label_merge = self.label_merge

        notify_channel: None | str | Unset
        if isinstance(self.notify_channel, Unset):
            notify_channel = UNSET
        else:
            notify_channel = self.notify_channel

        notify_staff_pickup = self.notify_staff_pickup

        notify_staff_delivered = self.notify_staff_delivered

        notify_staff_failed = self.notify_staff_failed

        has_branch_row = self.has_branch_row

        partner_mode: None | str | Unset
        if isinstance(self.partner_mode, Unset):
            partner_mode = UNSET
        else:
            partner_mode = self.partner_mode

        auto_create_shipment = self.auto_create_shipment

        cancel_order_on_carrier_cancel = self.cancel_order_on_carrier_cancel


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if default_carrier_code is not UNSET:
            field_dict["defaultCarrierCode"] = default_carrier_code
        if auto_assign_enabled is not UNSET:
            field_dict["autoAssignEnabled"] = auto_assign_enabled
        if cod_fee_percent is not UNSET:
            field_dict["codFeePercent"] = cod_fee_percent
        if label_format is not UNSET:
            field_dict["labelFormat"] = label_format
        if notify_pickup is not UNSET:
            field_dict["notifyPickup"] = notify_pickup
        if notify_delivered is not UNSET:
            field_dict["notifyDelivered"] = notify_delivered
        if notify_failed is not UNSET:
            field_dict["notifyFailed"] = notify_failed
        if return_policy_days is not UNSET:
            field_dict["returnPolicyDays"] = return_policy_days
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if inherit_common is not UNSET:
            field_dict["inheritCommon"] = inherit_common
        if carrier_sort is not UNSET:
            field_dict["carrierSort"] = carrier_sort
        if cod_max_amount is not UNSET:
            field_dict["codMaxAmount"] = cod_max_amount
        if cod_reconcile_cycle is not UNSET:
            field_dict["codReconcileCycle"] = cod_reconcile_cycle
        if label_auto_print is not UNSET:
            field_dict["labelAutoPrint"] = label_auto_print
        if label_merge is not UNSET:
            field_dict["labelMerge"] = label_merge
        if notify_channel is not UNSET:
            field_dict["notifyChannel"] = notify_channel
        if notify_staff_pickup is not UNSET:
            field_dict["notifyStaffPickup"] = notify_staff_pickup
        if notify_staff_delivered is not UNSET:
            field_dict["notifyStaffDelivered"] = notify_staff_delivered
        if notify_staff_failed is not UNSET:
            field_dict["notifyStaffFailed"] = notify_staff_failed
        if has_branch_row is not UNSET:
            field_dict["hasBranchRow"] = has_branch_row
        if partner_mode is not UNSET:
            field_dict["partnerMode"] = partner_mode
        if auto_create_shipment is not UNSET:
            field_dict["autoCreateShipment"] = auto_create_shipment
        if cancel_order_on_carrier_cancel is not UNSET:
            field_dict["cancelOrderOnCarrierCancel"] = cancel_order_on_carrier_cancel

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_default_carrier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_carrier_code = _parse_default_carrier_code(d.pop("defaultCarrierCode", UNSET))


        auto_assign_enabled = d.pop("autoAssignEnabled", UNSET)

        cod_fee_percent = d.pop("codFeePercent", UNSET)

        def _parse_label_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_format = _parse_label_format(d.pop("labelFormat", UNSET))


        notify_pickup = d.pop("notifyPickup", UNSET)

        notify_delivered = d.pop("notifyDelivered", UNSET)

        notify_failed = d.pop("notifyFailed", UNSET)

        return_policy_days = d.pop("returnPolicyDays", UNSET)

        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        inherit_common = d.pop("inheritCommon", UNSET)

        def _parse_carrier_sort(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_sort = _parse_carrier_sort(d.pop("carrierSort", UNSET))


        def _parse_cod_max_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cod_max_amount = _parse_cod_max_amount(d.pop("codMaxAmount", UNSET))


        def _parse_cod_reconcile_cycle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cod_reconcile_cycle = _parse_cod_reconcile_cycle(d.pop("codReconcileCycle", UNSET))


        label_auto_print = d.pop("labelAutoPrint", UNSET)

        label_merge = d.pop("labelMerge", UNSET)

        def _parse_notify_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notify_channel = _parse_notify_channel(d.pop("notifyChannel", UNSET))


        notify_staff_pickup = d.pop("notifyStaffPickup", UNSET)

        notify_staff_delivered = d.pop("notifyStaffDelivered", UNSET)

        notify_staff_failed = d.pop("notifyStaffFailed", UNSET)

        has_branch_row = d.pop("hasBranchRow", UNSET)

        def _parse_partner_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_mode = _parse_partner_mode(d.pop("partnerMode", UNSET))


        auto_create_shipment = d.pop("autoCreateShipment", UNSET)

        cancel_order_on_carrier_cancel = d.pop("cancelOrderOnCarrierCancel", UNSET)

        shipping_config_dto = cls(
            default_carrier_code=default_carrier_code,
            auto_assign_enabled=auto_assign_enabled,
            cod_fee_percent=cod_fee_percent,
            label_format=label_format,
            notify_pickup=notify_pickup,
            notify_delivered=notify_delivered,
            notify_failed=notify_failed,
            return_policy_days=return_policy_days,
            branch_id=branch_id,
            inherit_common=inherit_common,
            carrier_sort=carrier_sort,
            cod_max_amount=cod_max_amount,
            cod_reconcile_cycle=cod_reconcile_cycle,
            label_auto_print=label_auto_print,
            label_merge=label_merge,
            notify_channel=notify_channel,
            notify_staff_pickup=notify_staff_pickup,
            notify_staff_delivered=notify_staff_delivered,
            notify_staff_failed=notify_staff_failed,
            has_branch_row=has_branch_row,
            partner_mode=partner_mode,
            auto_create_shipment=auto_create_shipment,
            cancel_order_on_carrier_cancel=cancel_order_on_carrier_cancel,
        )

        return shipping_config_dto

