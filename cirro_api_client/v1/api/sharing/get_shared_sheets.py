from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import Client
from ...models.sheet import Sheet
from ...types import Response


def _get_kwargs(
    project_id: str,
    share_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/projects/{project_id}/shares/{share_id}/sheets".format(
            project_id=quote(str(project_id), safe=""),
            share_id=quote(str(share_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: Client, response: httpx.Response) -> list[Sheet] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Sheet.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    errors.handle_error_response(response, client.raise_on_unexpected_status)


def _build_response(*, client: Client, response: httpx.Response) -> Response[list[Sheet]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    share_id: str,
    *,
    client: Client,
) -> Response[list[Sheet]]:
    """Get share sheets

     Get sheet listing for a share

    Args:
        project_id (str):
        share_id (str):
        client (Client): instance of the API client

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[Sheet]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        share_id=share_id,
    )

    response = client.get_httpx_client().request(
        auth=client.get_auth(),
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    share_id: str,
    *,
    client: Client,
) -> list[Sheet] | None:
    """Get share sheets

     Get sheet listing for a share

    Args:
        project_id (str):
        share_id (str):
        client (Client): instance of the API client

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[Sheet]
    """

    try:
        return sync_detailed(
            project_id=project_id,
            share_id=share_id,
            client=client,
        ).parsed
    except errors.NotFoundException:
        return None


async def asyncio_detailed(
    project_id: str,
    share_id: str,
    *,
    client: Client,
) -> Response[list[Sheet]]:
    """Get share sheets

     Get sheet listing for a share

    Args:
        project_id (str):
        share_id (str):
        client (Client): instance of the API client

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[Sheet]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        share_id=share_id,
    )

    response = await client.get_async_httpx_client().request(auth=client.get_auth(), **kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    share_id: str,
    *,
    client: Client,
) -> list[Sheet] | None:
    """Get share sheets

     Get sheet listing for a share

    Args:
        project_id (str):
        share_id (str):
        client (Client): instance of the API client

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[Sheet]
    """

    try:
        return (
            await asyncio_detailed(
                project_id=project_id,
                share_id=share_id,
                client=client,
            )
        ).parsed
    except errors.NotFoundException:
        return None
