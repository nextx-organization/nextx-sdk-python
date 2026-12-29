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

if TYPE_CHECKING:
  from ..models.integration_checkin_contract_dto import IntegrationCheckinContractDto
  from ..models.integration_checkin_member_dto import IntegrationCheckinMemberDto
  from ..models.integration_warning_dto import IntegrationWarningDto





T = TypeVar("T", bound="IntegrationCheckinResultDto")



@_attrs_define
class IntegrationCheckinResultDto:
    

    checkin_id: UUID
    """ Id lượt vào hoặc lượt ghé điểm bán """
    is_new: bool
    """ Vừa được tạo mới """
    external_id: None | str
    """ Id bản ghi bên hệ thống của bạn; dùng để tránh tạo trùng """
    checked_in_at: datetime.datetime
    """ Thời điểm vào """
    member: IntegrationCheckinMemberDto
    warnings: list[IntegrationWarningDto] | None
    """ Các cảnh báo """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """
    contract: IntegrationCheckinContractDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_checkin_contract_dto import IntegrationCheckinContractDto # noqa: PLC0415
        from ..models.integration_checkin_member_dto import IntegrationCheckinMemberDto # noqa: PLC0415
        from ..models.integration_warning_dto import IntegrationWarningDto # noqa: PLC0415
        checkin_id = str(self.checkin_id)

        is_new = self.is_new

        external_id: None | str
        external_id = self.external_id

        checked_in_at = self.checked_in_at.isoformat()

        member = self.member.to_dict()

        warnings: list[dict[str, Any]] | None
        if isinstance(self.warnings, list):
            warnings = []
            for warnings_type_0_item_data in self.warnings:
                warnings_type_0_item = warnings_type_0_item_data.to_dict()
                warnings.append(warnings_type_0_item)


        else:
            warnings = self.warnings

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code

        contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contract, Unset):
            contract = self.contract.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "checkinId": checkin_id,
            "isNew": is_new,
            "externalId": external_id,
            "checkedInAt": checked_in_at,
            "member": member,
            "warnings": warnings,
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code
        if contract is not UNSET:
            field_dict["contract"] = contract

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_checkin_contract_dto import IntegrationCheckinContractDto # noqa: PLC0415
        from ..models.integration_checkin_member_dto import IntegrationCheckinMemberDto # noqa: PLC0415
        from ..models.integration_warning_dto import IntegrationWarningDto # noqa: PLC0415
        d = dict(src_dict)
        checkin_id = UUID(d.pop("checkinId"))




        is_new = d.pop("isNew")

        def _parse_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_id = _parse_external_id(d.pop("externalId"))


        checked_in_at = datetime.datetime.fromisoformat(d.pop("checkedInAt"))




        member = IntegrationCheckinMemberDto.from_dict(d.pop("member"))




        def _parse_warnings(data: object) -> list[IntegrationWarningDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = []
                _warnings_type_0 = data
                for warnings_type_0_item_data in (_warnings_type_0):
                    warnings_type_0_item = IntegrationWarningDto.from_dict(warnings_type_0_item_data)



                    warnings_type_0.append(warnings_type_0_item)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IntegrationWarningDto] | None, data)

        warnings = _parse_warnings(d.pop("warnings"))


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


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        _contract = d.pop("contract", UNSET)
        contract: IntegrationCheckinContractDto | Unset
        if isinstance(_contract,  Unset):
            contract = UNSET
        else:
            contract = IntegrationCheckinContractDto.from_dict(_contract)




        integration_checkin_result_dto = cls(
            checkin_id=checkin_id,
            is_new=is_new,
            external_id=external_id,
            checked_in_at=checked_in_at,
            member=member,
            warnings=warnings,
            branch_id=branch_id,
            branch_code=branch_code,
            contract=contract,
        )

        return integration_checkin_result_dto

