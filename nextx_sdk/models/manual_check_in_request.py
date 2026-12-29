from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ManualCheckInRequest")



@_attrs_define
class ManualCheckInRequest:
    

    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    checkin_type: None | str
    """ Loại lượt vào, ví dụ `PT` """
    subscription_id: None | Unset | UUID = UNSET
    """ Id gói đã đăng ký """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    service_code: None | str | Unset = UNSET
    """ Mã dịch vụ """
    pt_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên """
    count_for_commission: bool | Unset = UNSET
    """ Tính công cho huấn luyện viên; `false` vẫn trừ buổi của hội viên """
    save_invalid_no_pt: bool | Unset = UNSET
    """ `true` để vẫn lưu lượt vào ở dạng không hợp lệ khi thiếu huấn luyện viên """
    scan_proof: None | str | Unset = UNSET
    trainer_chosen_with_booking: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        gym_profile_id = str(self.gym_profile_id)

        checkin_type: None | str
        checkin_type = self.checkin_type

        subscription_id: None | str | Unset
        if isinstance(self.subscription_id, Unset):
            subscription_id = UNSET
        elif isinstance(self.subscription_id, UUID):
            subscription_id = str(self.subscription_id)
        else:
            subscription_id = self.subscription_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        service_code: None | str | Unset
        if isinstance(self.service_code, Unset):
            service_code = UNSET
        else:
            service_code = self.service_code

        pt_id: None | str | Unset
        if isinstance(self.pt_id, Unset):
            pt_id = UNSET
        elif isinstance(self.pt_id, UUID):
            pt_id = str(self.pt_id)
        else:
            pt_id = self.pt_id

        count_for_commission = self.count_for_commission

        save_invalid_no_pt = self.save_invalid_no_pt

        scan_proof: None | str | Unset
        if isinstance(self.scan_proof, Unset):
            scan_proof = UNSET
        else:
            scan_proof = self.scan_proof

        trainer_chosen_with_booking = self.trainer_chosen_with_booking


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "gymProfileId": gym_profile_id,
            "checkinType": checkin_type,
        })
        if subscription_id is not UNSET:
            field_dict["subscriptionId"] = subscription_id
        if note is not UNSET:
            field_dict["note"] = note
        if service_code is not UNSET:
            field_dict["serviceCode"] = service_code
        if pt_id is not UNSET:
            field_dict["ptId"] = pt_id
        if count_for_commission is not UNSET:
            field_dict["countForCommission"] = count_for_commission
        if save_invalid_no_pt is not UNSET:
            field_dict["saveInvalidNoPt"] = save_invalid_no_pt
        if scan_proof is not UNSET:
            field_dict["scanProof"] = scan_proof
        if trainer_chosen_with_booking is not UNSET:
            field_dict["trainerChosenWithBooking"] = trainer_chosen_with_booking

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_checkin_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        checkin_type = _parse_checkin_type(d.pop("checkinType"))


        def _parse_subscription_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                subscription_id_type_0 = UUID(data)



                return subscription_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        subscription_id = _parse_subscription_id(d.pop("subscriptionId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_service_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_code = _parse_service_code(d.pop("serviceCode", UNSET))


        def _parse_pt_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pt_id_type_0 = UUID(data)



                return pt_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pt_id = _parse_pt_id(d.pop("ptId", UNSET))


        count_for_commission = d.pop("countForCommission", UNSET)

        save_invalid_no_pt = d.pop("saveInvalidNoPt", UNSET)

        def _parse_scan_proof(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scan_proof = _parse_scan_proof(d.pop("scanProof", UNSET))


        trainer_chosen_with_booking = d.pop("trainerChosenWithBooking", UNSET)

        manual_check_in_request = cls(
            gym_profile_id=gym_profile_id,
            checkin_type=checkin_type,
            subscription_id=subscription_id,
            note=note,
            service_code=service_code,
            pt_id=pt_id,
            count_for_commission=count_for_commission,
            save_invalid_no_pt=save_invalid_no_pt,
            scan_proof=scan_proof,
            trainer_chosen_with_booking=trainer_chosen_with_booking,
        )

        return manual_check_in_request

