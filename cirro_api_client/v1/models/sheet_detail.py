from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sheet_creation_mode import SheetCreationMode
from ..models.sheet_type import SheetType
from ..models.status import Status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column_def import ColumnDef
    from ..models.entity import Entity
    from ..models.named_item import NamedItem
    from ..models.raw_view_query_request import RawViewQueryRequest
    from ..models.structured_view_query_request import StructuredViewQueryRequest
    from ..models.tag import Tag


T = TypeVar("T", bound="SheetDetail")


@_attrs_define
class SheetDetail:
    """
    Attributes:
        id (str):
        name (str):
        description (str):
        project_id (str):
        namespace_name (str):
        table_name (str):
        sheet_type (SheetType):
        status (Status):
        created_by (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        tags (list[Tag]):
        mapping_targets (list[Entity]): Targets with a saved column mapping from this sheet; the mappings themselves
            come from the mappings endpoints
        originating_project_id (str | Unset): The originating project ID might be different if the sheet was shared from
            another project.
        resource_arn (None | str | Unset): The S3 Tables ARN of the sheet's table.
        sheet_creation_mode (None | SheetCreationMode | Unset): How the sheet was initialized. SYSTEM for Cirro-managed
            sheets, including system views; null for user-created VIEW sheets.
        columns (list[ColumnDef] | None | Unset): Column definitions for the sheet's schema. For VIEW sheets, a snapshot
            derived from the view definition.
        view_definition (None | RawViewQueryRequest | StructuredViewQueryRequest | Unset): View definition for VIEW
            sheets. Null for TABLE sheets.
        virtual (bool | Unset): True only for virtual (non-materialized) VIEW sheets.
        last_refreshed_at (datetime.datetime | None | Unset): When the view was last materialized. Null for TABLE
            sheets.
        staging_upload_path (str | Unset): S3 upload path for files to be ingested into this sheet.
        total_row_count (int | None | Unset): Stored row count, maintained on writes. Null for virtual views, whose rows
            are only counted at query time.
        cached_file_path (None | str | Unset): S3 path of the sheet's cached Parquet file, in the originating project's
            bucket. Null until a file is built; it can briefly lag the latest edits.
        schema_version_id (int | Unset): Current table schema version (starts at 0). Used for optimistic concurrency
            control. New tables can omit this, but updates should include this to prevent overwriting due to stale table
            schema metadata.
        min_snapshots_to_keep (int | None | Unset): Number of the table's most recent snapshots always kept. Null for
            VIEW sheets; null on a TABLE sheet means the default of 1.
        max_snapshot_age_hours (int | None | Unset): Hours after which a snapshot can expire. Null for VIEW sheets; null
            on a TABLE sheet means the default of 1.
        share (NamedItem | None | Unset):
    """

    id: str
    name: str
    description: str
    project_id: str
    namespace_name: str
    table_name: str
    sheet_type: SheetType
    status: Status
    created_by: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    tags: list[Tag]
    mapping_targets: list[Entity]
    originating_project_id: str | Unset = UNSET
    resource_arn: None | str | Unset = UNSET
    sheet_creation_mode: None | SheetCreationMode | Unset = UNSET
    columns: list[ColumnDef] | None | Unset = UNSET
    view_definition: None | RawViewQueryRequest | StructuredViewQueryRequest | Unset = UNSET
    virtual: bool | Unset = UNSET
    last_refreshed_at: datetime.datetime | None | Unset = UNSET
    staging_upload_path: str | Unset = UNSET
    total_row_count: int | None | Unset = UNSET
    cached_file_path: None | str | Unset = UNSET
    schema_version_id: int | Unset = UNSET
    min_snapshots_to_keep: int | None | Unset = UNSET
    max_snapshot_age_hours: int | None | Unset = UNSET
    share: NamedItem | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.named_item import NamedItem
        from ..models.raw_view_query_request import RawViewQueryRequest
        from ..models.structured_view_query_request import StructuredViewQueryRequest

        id = self.id

        name = self.name

        description = self.description

        project_id = self.project_id

        namespace_name = self.namespace_name

        table_name = self.table_name

        sheet_type = self.sheet_type.value

        status = self.status.value

        created_by = self.created_by

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        tags = []
        for tags_item_data in self.tags:
            tags_item = tags_item_data.to_dict()
            tags.append(tags_item)

        mapping_targets = []
        for mapping_targets_item_data in self.mapping_targets:
            mapping_targets_item = mapping_targets_item_data.to_dict()
            mapping_targets.append(mapping_targets_item)

        originating_project_id = self.originating_project_id

        resource_arn: None | str | Unset
        if isinstance(self.resource_arn, Unset):
            resource_arn = UNSET
        else:
            resource_arn = self.resource_arn

        sheet_creation_mode: None | str | Unset
        if isinstance(self.sheet_creation_mode, Unset):
            sheet_creation_mode = UNSET
        elif isinstance(self.sheet_creation_mode, SheetCreationMode):
            sheet_creation_mode = self.sheet_creation_mode.value
        else:
            sheet_creation_mode = self.sheet_creation_mode

        columns: list[dict[str, Any]] | None | Unset
        if isinstance(self.columns, Unset):
            columns = UNSET
        elif isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        view_definition: dict[str, Any] | None | Unset
        if isinstance(self.view_definition, Unset):
            view_definition = UNSET
        elif isinstance(self.view_definition, RawViewQueryRequest):
            view_definition = self.view_definition.to_dict()
        elif isinstance(self.view_definition, StructuredViewQueryRequest):
            view_definition = self.view_definition.to_dict()
        else:
            view_definition = self.view_definition

        virtual = self.virtual

        last_refreshed_at: None | str | Unset
        if isinstance(self.last_refreshed_at, Unset):
            last_refreshed_at = UNSET
        elif isinstance(self.last_refreshed_at, datetime.datetime):
            last_refreshed_at = self.last_refreshed_at.isoformat()
        else:
            last_refreshed_at = self.last_refreshed_at

        staging_upload_path = self.staging_upload_path

        total_row_count: int | None | Unset
        if isinstance(self.total_row_count, Unset):
            total_row_count = UNSET
        else:
            total_row_count = self.total_row_count

        cached_file_path: None | str | Unset
        if isinstance(self.cached_file_path, Unset):
            cached_file_path = UNSET
        else:
            cached_file_path = self.cached_file_path

        schema_version_id = self.schema_version_id

        min_snapshots_to_keep: int | None | Unset
        if isinstance(self.min_snapshots_to_keep, Unset):
            min_snapshots_to_keep = UNSET
        else:
            min_snapshots_to_keep = self.min_snapshots_to_keep

        max_snapshot_age_hours: int | None | Unset
        if isinstance(self.max_snapshot_age_hours, Unset):
            max_snapshot_age_hours = UNSET
        else:
            max_snapshot_age_hours = self.max_snapshot_age_hours

        share: dict[str, Any] | None | Unset
        if isinstance(self.share, Unset):
            share = UNSET
        elif isinstance(self.share, NamedItem):
            share = self.share.to_dict()
        else:
            share = self.share

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "projectId": project_id,
                "namespaceName": namespace_name,
                "tableName": table_name,
                "sheetType": sheet_type,
                "status": status,
                "createdBy": created_by,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "tags": tags,
                "mappingTargets": mapping_targets,
            }
        )
        if originating_project_id is not UNSET:
            field_dict["originatingProjectId"] = originating_project_id
        if resource_arn is not UNSET:
            field_dict["resourceArn"] = resource_arn
        if sheet_creation_mode is not UNSET:
            field_dict["sheetCreationMode"] = sheet_creation_mode
        if columns is not UNSET:
            field_dict["columns"] = columns
        if view_definition is not UNSET:
            field_dict["viewDefinition"] = view_definition
        if virtual is not UNSET:
            field_dict["virtual"] = virtual
        if last_refreshed_at is not UNSET:
            field_dict["lastRefreshedAt"] = last_refreshed_at
        if staging_upload_path is not UNSET:
            field_dict["stagingUploadPath"] = staging_upload_path
        if total_row_count is not UNSET:
            field_dict["totalRowCount"] = total_row_count
        if cached_file_path is not UNSET:
            field_dict["cachedFilePath"] = cached_file_path
        if schema_version_id is not UNSET:
            field_dict["schemaVersionId"] = schema_version_id
        if min_snapshots_to_keep is not UNSET:
            field_dict["minSnapshotsToKeep"] = min_snapshots_to_keep
        if max_snapshot_age_hours is not UNSET:
            field_dict["maxSnapshotAgeHours"] = max_snapshot_age_hours
        if share is not UNSET:
            field_dict["share"] = share

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column_def import ColumnDef
        from ..models.entity import Entity
        from ..models.named_item import NamedItem
        from ..models.raw_view_query_request import RawViewQueryRequest
        from ..models.structured_view_query_request import StructuredViewQueryRequest
        from ..models.tag import Tag

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        description = d.pop("description")

        project_id = d.pop("projectId")

        namespace_name = d.pop("namespaceName")

        table_name = d.pop("tableName")

        sheet_type = SheetType(d.pop("sheetType"))

        status = Status(d.pop("status"))

        created_by = d.pop("createdBy")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        tags = []
        _tags = d.pop("tags")
        for tags_item_data in _tags:
            tags_item = Tag.from_dict(tags_item_data)

            tags.append(tags_item)

        mapping_targets = []
        _mapping_targets = d.pop("mappingTargets")
        for mapping_targets_item_data in _mapping_targets:
            mapping_targets_item = Entity.from_dict(mapping_targets_item_data)

            mapping_targets.append(mapping_targets_item)

        originating_project_id = d.pop("originatingProjectId", UNSET)

        def _parse_resource_arn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_arn = _parse_resource_arn(d.pop("resourceArn", UNSET))

        def _parse_sheet_creation_mode(data: object) -> None | SheetCreationMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sheet_creation_mode_type_1 = SheetCreationMode(data)

                return sheet_creation_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SheetCreationMode | Unset, data)

        sheet_creation_mode = _parse_sheet_creation_mode(d.pop("sheetCreationMode", UNSET))

        def _parse_columns(data: object) -> list[ColumnDef] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = []
                _columns_type_0 = data
                for columns_type_0_item_data in _columns_type_0:
                    columns_type_0_item = ColumnDef.from_dict(columns_type_0_item_data)

                    columns_type_0.append(columns_type_0_item)

                return columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ColumnDef] | None | Unset, data)

        columns = _parse_columns(d.pop("columns", UNSET))

        def _parse_view_definition(data: object) -> None | RawViewQueryRequest | StructuredViewQueryRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_view_query_request_type_0 = RawViewQueryRequest.from_dict(data)

                return componentsschemas_view_query_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_view_query_request_type_1 = StructuredViewQueryRequest.from_dict(data)

                return componentsschemas_view_query_request_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RawViewQueryRequest | StructuredViewQueryRequest | Unset, data)

        view_definition = _parse_view_definition(d.pop("viewDefinition", UNSET))

        virtual = d.pop("virtual", UNSET)

        def _parse_last_refreshed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_refreshed_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_refreshed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_refreshed_at = _parse_last_refreshed_at(d.pop("lastRefreshedAt", UNSET))

        staging_upload_path = d.pop("stagingUploadPath", UNSET)

        def _parse_total_row_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_row_count = _parse_total_row_count(d.pop("totalRowCount", UNSET))

        def _parse_cached_file_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cached_file_path = _parse_cached_file_path(d.pop("cachedFilePath", UNSET))

        schema_version_id = d.pop("schemaVersionId", UNSET)

        def _parse_min_snapshots_to_keep(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_snapshots_to_keep = _parse_min_snapshots_to_keep(d.pop("minSnapshotsToKeep", UNSET))

        def _parse_max_snapshot_age_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_snapshot_age_hours = _parse_max_snapshot_age_hours(d.pop("maxSnapshotAgeHours", UNSET))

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

        sheet_detail = cls(
            id=id,
            name=name,
            description=description,
            project_id=project_id,
            namespace_name=namespace_name,
            table_name=table_name,
            sheet_type=sheet_type,
            status=status,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            tags=tags,
            mapping_targets=mapping_targets,
            originating_project_id=originating_project_id,
            resource_arn=resource_arn,
            sheet_creation_mode=sheet_creation_mode,
            columns=columns,
            view_definition=view_definition,
            virtual=virtual,
            last_refreshed_at=last_refreshed_at,
            staging_upload_path=staging_upload_path,
            total_row_count=total_row_count,
            cached_file_path=cached_file_path,
            schema_version_id=schema_version_id,
            min_snapshots_to_keep=min_snapshots_to_keep,
            max_snapshot_age_hours=max_snapshot_age_hours,
            share=share,
        )

        sheet_detail.additional_properties = d
        return sheet_detail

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
