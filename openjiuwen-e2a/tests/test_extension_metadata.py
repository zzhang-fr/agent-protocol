# Copyright (c) Huawei Technologies Co., Ltd. 2026. All rights reserved.

"""Extension metadata carries the desktop grants a plugin's manifest names."""

from dataclasses import fields

from e2a.types import ExtensionMetadata


def _metadata(**extra):
    return ExtensionMetadata(
        id="pages-plugin",
        name="Pages plugin",
        version="1.0.0",
        description="Opens native pages beside its frame",
        author="Example",
        min_jiuwenswarm_version="0.2.5",
        dependencies={},
        config_schema=None,
        **extra,
    )


def test_desktop_grants_default_to_none():
    metadata = _metadata()

    assert metadata.desktop_pages == ()
    assert metadata.external_links == ()
    assert metadata.session_files is False
    assert metadata.commands is False


def test_desktop_grants_keep_the_values_given():
    metadata = _metadata(
        package_type="application",
        desktop_pages=("http://127.0.0.1", "https://example.com:8443"),
        external_links=("https://example.com",),
        session_files=True,
        commands=True,
    )

    assert metadata.desktop_pages == ("http://127.0.0.1", "https://example.com:8443")
    assert metadata.external_links == ("https://example.com",)
    assert metadata.session_files is True
    assert metadata.commands is True


def test_desktop_grants_follow_the_existing_fields():
    names = [field.name for field in fields(ExtensionMetadata)]

    assert names[names.index("frontend") + 1:] == [
        "desktop_pages",
        "external_links",
        "session_files",
        "commands",
    ]
