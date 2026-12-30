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
  from ..models.integration_branch_ref_dto import IntegrationBranchRefDto





T = TypeVar("T", bound="IntegrationTrainerDto")



@_attrs_define
class IntegrationTrainerDto:
    

    id: UUID
    """ Id bản ghi """
    full_name: None | str
    """ Họ và tên """
    work_status: None | str
    """ Tình trạng làm việc """
    is_working: bool
    """ Đang làm việc """
    branches: list[IntegrationBranchRefDto] | None
    """ Các chi nhánh """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    code: None | str | Unset = UNSET
    """ Mã """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    slogan: None | str | Unset = UNSET
    """ Câu giới thiệu """
    experience: None | str | Unset = UNSET
    """ Kinh nghiệm """
    certifications: None | str | Unset = UNSET
    """ Các chứng chỉ """
    skills: None | str | Unset = UNSET
    """ Kỹ năng """
    favorite_sports: None | str | Unset = UNSET
    """ Môn yêu thích """





    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_branch_ref_dto import IntegrationBranchRefDto # noqa: PLC0415
        id = str(self.id)

        full_name: None | str
        full_name = self.full_name

        work_status: None | str
        work_status = self.work_status

        is_working = self.is_working

        branches: list[dict[str, Any]] | None
        if isinstance(self.branches, list):
            branches = []
            for branches_type_0_item_data in self.branches:
                branches_type_0_item = branches_type_0_item_data.to_dict()
                branches.append(branches_type_0_item)


        else:
            branches = self.branches

        updated_at = self.updated_at.isoformat()

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        slogan: None | str | Unset
        if isinstance(self.slogan, Unset):
            slogan = UNSET
        else:
            slogan = self.slogan

        experience: None | str | Unset
        if isinstance(self.experience, Unset):
            experience = UNSET
        else:
            experience = self.experience

        certifications: None | str | Unset
        if isinstance(self.certifications, Unset):
            certifications = UNSET
        else:
            certifications = self.certifications

        skills: None | str | Unset
        if isinstance(self.skills, Unset):
            skills = UNSET
        else:
            skills = self.skills

        favorite_sports: None | str | Unset
        if isinstance(self.favorite_sports, Unset):
            favorite_sports = UNSET
        else:
            favorite_sports = self.favorite_sports


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "fullName": full_name,
            "workStatus": work_status,
            "isWorking": is_working,
            "branches": branches,
            "updatedAt": updated_at,
        })
        if code is not UNSET:
            field_dict["code"] = code
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if slogan is not UNSET:
            field_dict["slogan"] = slogan
        if experience is not UNSET:
            field_dict["experience"] = experience
        if certifications is not UNSET:
            field_dict["certifications"] = certifications
        if skills is not UNSET:
            field_dict["skills"] = skills
        if favorite_sports is not UNSET:
            field_dict["favoriteSports"] = favorite_sports

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_branch_ref_dto import IntegrationBranchRefDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        def _parse_work_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        work_status = _parse_work_status(d.pop("workStatus"))


        is_working = d.pop("isWorking")

        def _parse_branches(data: object) -> list[IntegrationBranchRefDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                branches_type_0 = []
                _branches_type_0 = data
                for branches_type_0_item_data in (_branches_type_0):
                    branches_type_0_item = IntegrationBranchRefDto.from_dict(branches_type_0_item_data)



                    branches_type_0.append(branches_type_0_item)

                return branches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IntegrationBranchRefDto] | None, data)

        branches = _parse_branches(d.pop("branches"))


        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        def _parse_slogan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slogan = _parse_slogan(d.pop("slogan", UNSET))


        def _parse_experience(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        experience = _parse_experience(d.pop("experience", UNSET))


        def _parse_certifications(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        certifications = _parse_certifications(d.pop("certifications", UNSET))


        def _parse_skills(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        skills = _parse_skills(d.pop("skills", UNSET))


        def _parse_favorite_sports(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        favorite_sports = _parse_favorite_sports(d.pop("favoriteSports", UNSET))


        integration_trainer_dto = cls(
            id=id,
            full_name=full_name,
            work_status=work_status,
            is_working=is_working,
            branches=branches,
            updated_at=updated_at,
            code=code,
            avatar_url=avatar_url,
            slogan=slogan,
            experience=experience,
            certifications=certifications,
            skills=skills,
            favorite_sports=favorite_sports,
        )

        return integration_trainer_dto

