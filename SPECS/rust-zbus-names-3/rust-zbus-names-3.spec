# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name zbus_names
%global full_version 3.0.0
%global pkgname zbus-names-3

Name:           rust-zbus-names-3
Version:        3.0.0
Release:        %autorelease
Summary:        Rust crate "zbus_names"
License:        MIT
URL:            https://github.com/dbus2/zbus/
#!RemoteAsset:  sha256:4b9b1fef7d021261cc16cba64c351d291b715febe0fa10dc3a443ac5a5022e6c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(static-assertions-1/default) >= 1.1.0
Requires:       crate(zvariant-4/enumflags2) >= 4.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "zbus_names"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
