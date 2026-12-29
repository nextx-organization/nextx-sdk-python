from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.journal_line_detail import JournalLineDetail
  from ..models.journal_line_fx import JournalLineFx
  from ..models.voucher_line_dto_dims_type_0 import VoucherLineDtoDimsType0





T = TypeVar("T", bound="VoucherLineDto")



@_attrs_define
class VoucherLineDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    line_no: int | Unset = UNSET
    """ Số thứ tự dòng """
    account_id: None | Unset | UUID = UNSET
    """ Id tài khoản kế toán hoặc tài khoản tiền """
    account_number: None | str | Unset = UNSET
    """ Số tài khoản """
    account_name: None | str | Unset = UNSET
    """ Tên tài khoản """
    debit: float | Unset = UNSET
    """ Bên nợ, VND """
    credit: float | Unset = UNSET
    """ Bên có, VND """
    object_type: None | str | Unset = UNSET
    """ Loại đối tượng công nợ """
    object_id: None | Unset | UUID = UNSET
    """ Id đối tượng công nợ """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    budget_item_id: None | Unset | UUID = UNSET
    """ Id khoản mục ngân sách """
    dept_id: None | Unset | UUID = UNSET
    """ Id phòng ban """
    project_id: None | Unset | UUID = UNSET
    """ Id dự án """
    dims: None | Unset | VoucherLineDtoDimsType0 = UNSET
    description: None | str | Unset = UNSET
    """ Mô tả """
    detail: JournalLineDetail | Unset = UNSET
    fx: JournalLineFx | Unset = UNSET
    is_borrowing_cost: bool | Unset = UNSET
    """ Là chi phí đi vay """





    def to_dict(self) -> dict[str, Any]:
        from ..models.journal_line_detail import JournalLineDetail # noqa: PLC0415
        from ..models.journal_line_fx import JournalLineFx # noqa: PLC0415
        from ..models.voucher_line_dto_dims_type_0 import VoucherLineDtoDimsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        line_no = self.line_no

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        elif isinstance(self.account_id, UUID):
            account_id = str(self.account_id)
        else:
            account_id = self.account_id

        account_number: None | str | Unset
        if isinstance(self.account_number, Unset):
            account_number = UNSET
        else:
            account_number = self.account_number

        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name

        debit = self.debit

        credit = self.credit

        object_type: None | str | Unset
        if isinstance(self.object_type, Unset):
            object_type = UNSET
        else:
            object_type = self.object_type

        object_id: None | str | Unset
        if isinstance(self.object_id, Unset):
            object_id = UNSET
        elif isinstance(self.object_id, UUID):
            object_id = str(self.object_id)
        else:
            object_id = self.object_id

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        budget_item_id: None | str | Unset
        if isinstance(self.budget_item_id, Unset):
            budget_item_id = UNSET
        elif isinstance(self.budget_item_id, UUID):
            budget_item_id = str(self.budget_item_id)
        else:
            budget_item_id = self.budget_item_id

        dept_id: None | str | Unset
        if isinstance(self.dept_id, Unset):
            dept_id = UNSET
        elif isinstance(self.dept_id, UUID):
            dept_id = str(self.dept_id)
        else:
            dept_id = self.dept_id

        project_id: None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        elif isinstance(self.project_id, UUID):
            project_id = str(self.project_id)
        else:
            project_id = self.project_id

        dims: dict[str, Any] | None | Unset
        if isinstance(self.dims, Unset):
            dims = UNSET
        elif isinstance(self.dims, VoucherLineDtoDimsType0):
            dims = self.dims.to_dict()
        else:
            dims = self.dims

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detail, Unset):
            detail = self.detail.to_dict()

        fx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fx, Unset):
            fx = self.fx.to_dict()

        is_borrowing_cost = self.is_borrowing_cost


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if line_no is not UNSET:
            field_dict["lineNo"] = line_no
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if account_number is not UNSET:
            field_dict["accountNumber"] = account_number
        if account_name is not UNSET:
            field_dict["accountName"] = account_name
        if debit is not UNSET:
            field_dict["debit"] = debit
        if credit is not UNSET:
            field_dict["credit"] = credit
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_id is not UNSET:
            field_dict["objectId"] = object_id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if budget_item_id is not UNSET:
            field_dict["budgetItemId"] = budget_item_id
        if dept_id is not UNSET:
            field_dict["deptId"] = dept_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if dims is not UNSET:
            field_dict["dims"] = dims
        if description is not UNSET:
            field_dict["description"] = description
        if detail is not UNSET:
            field_dict["detail"] = detail
        if fx is not UNSET:
            field_dict["fx"] = fx
        if is_borrowing_cost is not UNSET:
            field_dict["isBorrowingCost"] = is_borrowing_cost

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.journal_line_detail import JournalLineDetail # noqa: PLC0415
        from ..models.journal_line_fx import JournalLineFx # noqa: PLC0415
        from ..models.voucher_line_dto_dims_type_0 import VoucherLineDtoDimsType0 # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        line_no = d.pop("lineNo", UNSET)

        def _parse_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                account_id_type_0 = UUID(data)



                return account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))


        def _parse_account_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_number = _parse_account_number(d.pop("accountNumber", UNSET))


        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        debit = d.pop("debit", UNSET)

        credit = d.pop("credit", UNSET)

        def _parse_object_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_type = _parse_object_type(d.pop("objectType", UNSET))


        def _parse_object_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                object_id_type_0 = UUID(data)



                return object_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        object_id = _parse_object_id(d.pop("objectId", UNSET))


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


        def _parse_budget_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                budget_item_id_type_0 = UUID(data)



                return budget_item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        budget_item_id = _parse_budget_item_id(d.pop("budgetItemId", UNSET))


        def _parse_dept_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                dept_id_type_0 = UUID(data)



                return dept_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        dept_id = _parse_dept_id(d.pop("deptId", UNSET))


        def _parse_project_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_id_type_0 = UUID(data)



                return project_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))


        def _parse_dims(data: object) -> None | Unset | VoucherLineDtoDimsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dims_type_0 = VoucherLineDtoDimsType0.from_dict(data)



                return dims_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VoucherLineDtoDimsType0, data)

        dims = _parse_dims(d.pop("dims", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _detail = d.pop("detail", UNSET)
        detail: JournalLineDetail | Unset
        if isinstance(_detail,  Unset):
            detail = UNSET
        else:
            detail = JournalLineDetail.from_dict(_detail)




        _fx = d.pop("fx", UNSET)
        fx: JournalLineFx | Unset
        if isinstance(_fx,  Unset):
            fx = UNSET
        else:
            fx = JournalLineFx.from_dict(_fx)




        is_borrowing_cost = d.pop("isBorrowingCost", UNSET)

        voucher_line_dto = cls(
            id=id,
            line_no=line_no,
            account_id=account_id,
            account_number=account_number,
            account_name=account_name,
            debit=debit,
            credit=credit,
            object_type=object_type,
            object_id=object_id,
            branch_id=branch_id,
            budget_item_id=budget_item_id,
            dept_id=dept_id,
            project_id=project_id,
            dims=dims,
            description=description,
            detail=detail,
            fx=fx,
            is_borrowing_cost=is_borrowing_cost,
        )

        return voucher_line_dto

