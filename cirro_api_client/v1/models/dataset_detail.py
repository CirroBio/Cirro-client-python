from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_type import EnvironmentType
from ..models.status import Status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_copy_origin import DatasetCopyOrigin
    from ..models.dataset_detail_info import DatasetDetailInfo
    from ..models.dataset_detail_params import DatasetDetailParams
    from ..models.dataset_detail_source_sample_files_map import DatasetDetailSourceSampleFilesMap
    from ..models.named_item import NamedItem
    from ..models.tag import Tag


T = TypeVar("T", bound="DatasetDetail")


@_attrs_define
class DatasetDetail:
    """
    Attributes:
        id (str): Dataset ID
        name (str): Dataset name
        s3 (str):
        process_id (str): Process ID
        project_id (str): Project ID
        source_dataset_ids (list[str]): Source dataset IDs
        source_datasets (list[NamedItem]):
        source_sample_ids (list[str]):
        source_sample_files_map (DatasetDetailSourceSampleFilesMap): Keys are sampleIds, and the lists are file paths to
            include.
        status (Status):
        status_message (str):
        tags (list[Tag]): Tags
        params (DatasetDetailParams):
        info (DatasetDetailInfo):
        is_view_restricted (bool):
        created_by (str): User who created the dataset
        created_at (datetime.datetime): Timestamp when the dataset was created
        updated_at (datetime.datetime): Timestamp when the dataset was last updated
        description (str | Unset): Dataset description
        originating_project_id (str | Unset): The originating project ID might be different if the dataset was shared
            from another project.
        copied_from (list[DatasetCopyOrigin] | Unset): The datasets this dataset copied its files from, empty if it is
            not a copy
        compute_environment_type (EnvironmentType | None | Unset):
        share (NamedItem | None | Unset):
        total_size_bytes (int | None | Unset): Total size of dataset files (in bytes)
        file_count (int | None | Unset): Total number of dataset files
    """

    id: str
    name: str
    s3: str
    process_id: str
    project_id: str
    source_dataset_ids: list[str]
    source_datasets: list[NamedItem]
    source_sample_ids: list[str]
    source_sample_files_map: DatasetDetailSourceSampleFilesMap
    status: Status
    status_message: str
    tags: list[Tag]
    params: DatasetDetailParams
    info: DatasetDetailInfo
    is_view_restricted: bool
    created_by: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET
    originating_project_id: str | Unset = UNSET
    copied_from: list[DatasetCopyOrigin] | Unset = UNSET
    compute_environment_type: EnvironmentType | None | Unset = UNSET
    share: NamedItem | None | Unset = UNSET
    total_size_bytes: int | None | Unset = UNSET
    file_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.named_item import NamedItem

        id = self.id

        name = self.name

        s3 = self.s3

        process_id = self.process_id

        project_id = self.project_id

        source_dataset_ids = self.source_dataset_ids

        source_datasets = []
        for source_datasets_item_data in self.source_datasets:
            source_datasets_item = source_datasets_item_data.to_dict()
            source_datasets.append(source_datasets_item)

        source_sample_ids = self.source_sample_ids

        source_sample_files_map = self.source_sample_files_map.to_dict()

        status = self.status.value

        status_message = self.status_message

        tags = []
        for tags_item_data in self.tags:
            tags_item = tags_item_data.to_dict()
            tags.append(tags_item)

        params = self.params.to_dict()

        info = self.info.to_dict()

        is_view_restricted = self.is_view_restricted

        created_by = self.created_by

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        originating_project_id = self.originating_project_id

        copied_from: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.copied_from, Unset):
            copied_from = []
            for copied_from_item_data in self.copied_from:
                copied_from_item = copied_from_item_data.to_dict()
                copied_from.append(copied_from_item)

        compute_environment_type: None | str | Unset
        if isinstance(self.compute_environment_type, Unset):
            compute_environment_type = UNSET
        elif isinstance(self.compute_environment_type, EnvironmentType):
            compute_environment_type = self.compute_environment_type.value
        else:
            compute_environment_type = self.compute_environment_type

        share: dict[str, Any] | None | Unset
        if isinstance(self.share, Unset):
            share = UNSET
        elif isinstance(self.share, NamedItem):
            share = self.share.to_dict()
        else:
            share = self.share

        total_size_bytes: int | None | Unset
        if isinstance(self.total_size_bytes, Unset):
            total_size_bytes = UNSET
        else:
            total_size_bytes = self.total_size_bytes

        file_count: int | None | Unset
        if isinstance(self.file_count, Unset):
            file_count = UNSET
        else:
            file_count = self.file_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "s3": s3,
                "processId": process_id,
                "projectId": project_id,
                "sourceDatasetIds": source_dataset_ids,
                "sourceDatasets": source_datasets,
                "sourceSampleIds": source_sample_ids,
                "sourceSampleFilesMap": source_sample_files_map,
                "status": status,
                "statusMessage": status_message,
                "tags": tags,
                "params": params,
                "info": info,
                "isViewRestricted": is_view_restricted,
                "createdBy": created_by,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if originating_project_id is not UNSET:
            field_dict["originatingProjectId"] = originating_project_id
        if copied_from is not UNSET:
            field_dict["copiedFrom"] = copied_from
        if compute_environment_type is not UNSET:
            field_dict["computeEnvironmentType"] = compute_environment_type
        if share is not UNSET:
            field_dict["share"] = share
        if total_size_bytes is not UNSET:
            field_dict["totalSizeBytes"] = total_size_bytes
        if file_count is not UNSET:
            field_dict["fileCount"] = file_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_copy_origin import DatasetCopyOrigin
        from ..models.dataset_detail_info import DatasetDetailInfo
        from ..models.dataset_detail_params import DatasetDetailParams
        from ..models.dataset_detail_source_sample_files_map import DatasetDetailSourceSampleFilesMap
        from ..models.named_item import NamedItem
        from ..models.tag import Tag

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        s3 = d.pop("s3")

        process_id = d.pop("processId")

        project_id = d.pop("projectId")

        source_dataset_ids = cast(list[str], d.pop("sourceDatasetIds"))

        source_datasets = []
        _source_datasets = d.pop("sourceDatasets")
        for source_datasets_item_data in _source_datasets:
            source_datasets_item = NamedItem.from_dict(source_datasets_item_data)

            source_datasets.append(source_datasets_item)

        source_sample_ids = cast(list[str], d.pop("sourceSampleIds"))

        source_sample_files_map = DatasetDetailSourceSampleFilesMap.from_dict(d.pop("sourceSampleFilesMap"))

        status = Status(d.pop("status"))

        status_message = d.pop("statusMessage")

        tags = []
        _tags = d.pop("tags")
        for tags_item_data in _tags:
            tags_item = Tag.from_dict(tags_item_data)

            tags.append(tags_item)

        params = DatasetDetailParams.from_dict(d.pop("params"))

        info = DatasetDetailInfo.from_dict(d.pop("info"))

        is_view_restricted = d.pop("isViewRestricted")

        created_by = d.pop("createdBy")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        description = d.pop("description", UNSET)

        originating_project_id = d.pop("originatingProjectId", UNSET)

        _copied_from = d.pop("copiedFrom", UNSET)
        copied_from: list[DatasetCopyOrigin] | Unset = UNSET
        if _copied_from is not UNSET:
            copied_from = []
            for copied_from_item_data in _copied_from:
                copied_from_item = DatasetCopyOrigin.from_dict(copied_from_item_data)

                copied_from.append(copied_from_item)

        def _parse_compute_environment_type(data: object) -> EnvironmentType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                compute_environment_type_type_1 = EnvironmentType(data)

                return compute_environment_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnvironmentType | None | Unset, data)

        compute_environment_type = _parse_compute_environment_type(d.pop("computeEnvironmentType", UNSET))

        def _parse_share(data: object) -> NamedItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                share_type_1 = NamedItem.from_dict(data)

                return share_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NamedItem | None | Unset, data)

        share = _parse_share(d.pop("share", UNSET))

        def _parse_total_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_size_bytes = _parse_total_size_bytes(d.pop("totalSizeBytes", UNSET))

        def _parse_file_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        file_count = _parse_file_count(d.pop("fileCount", UNSET))

        dataset_detail = cls(
            id=id,
            name=name,
            s3=s3,
            process_id=process_id,
            project_id=project_id,
            source_dataset_ids=source_dataset_ids,
            source_datasets=source_datasets,
            source_sample_ids=source_sample_ids,
            source_sample_files_map=source_sample_files_map,
            status=status,
            status_message=status_message,
            tags=tags,
            params=params,
            info=info,
            is_view_restricted=is_view_restricted,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            originating_project_id=originating_project_id,
            copied_from=copied_from,
            compute_environment_type=compute_environment_type,
            share=share,
            total_size_bytes=total_size_bytes,
            file_count=file_count,
        )

        dataset_detail.additional_properties = d
        return dataset_detail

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
