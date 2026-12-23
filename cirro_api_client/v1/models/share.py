from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.share_item_type import ShareItemType
from ..models.share_type import ShareType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_condition import DatasetCondition


T = TypeVar("T", bound="Share")


@_attrs_define
class Share:
    """
    Attributes:
        id (str):
        name (str):
        description (str):
        originating_project_id (str): The ID of the project that owns the share
        share_type (ShareType):
        conditions (list[DatasetCondition]):
        classification_ids (list[str]):
        is_view_restricted (bool):
        keywords (list[str]):
        created_by (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        item_types (list[ShareItemType] | Unset): What the share's conditions select
    """

    id: str
    name: str
    description: str
    originating_project_id: str
    share_type: ShareType
    conditions: list[DatasetCondition]
    classification_ids: list[str]
    is_view_restricted: bool
    keywords: list[str]
    created_by: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    item_types: list[ShareItemType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        originating_project_id = self.originating_project_id

        share_type = self.share_type.value

        conditions = []
        for conditions_item_data in self.conditions:
            conditions_item = conditions_item_data.to_dict()
            conditions.append(conditions_item)

        classification_ids = self.classification_ids

        is_view_restricted = self.is_view_restricted

        keywords = self.keywords

        created_by = self.created_by

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        item_types: list[str] | Unset = UNSET
        if not isinstance(self.item_types, Unset):
            item_types = []
            for item_types_item_data in self.item_types:
                item_types_item = item_types_item_data.value
                item_types.append(item_types_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "originatingProjectId": originating_project_id,
                "shareType": share_type,
                "conditions": conditions,
                "classificationIds": classification_ids,
                "isViewRestricted": is_view_restricted,
                "keywords": keywords,
                "createdBy": created_by,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )
        if item_types is not UNSET:
            field_dict["itemTypes"] = item_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_condition import DatasetCondition

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        description = d.pop("description")

        originating_project_id = d.pop("originatingProjectId")

        share_type = ShareType(d.pop("shareType"))

        conditions = []
        _conditions = d.pop("conditions")
        for conditions_item_data in _conditions:
            conditions_item = DatasetCondition.from_dict(conditions_item_data)

            conditions.append(conditions_item)

        classification_ids = cast(list[str], d.pop("classificationIds"))

        is_view_restricted = d.pop("isViewRestricted")

        keywords = cast(list[str], d.pop("keywords"))

        created_by = d.pop("createdBy")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        _item_types = d.pop("itemTypes", UNSET)
        item_types: list[ShareItemType] | Unset = UNSET
        if _item_types is not UNSET:
            item_types = []
            for item_types_item_data in _item_types:
                item_types_item = ShareItemType(item_types_item_data)

                item_types.append(item_types_item)

        share = cls(
            id=id,
            name=name,
            description=description,
            originating_project_id=originating_project_id,
            share_type=share_type,
            conditions=conditions,
            classification_ids=classification_ids,
            is_view_restricted=is_view_restricted,
            keywords=keywords,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            item_types=item_types,
        )

        share.additional_properties = d
        return share

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
