# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name debugserver-types
%global full_version 0.5.0
%global pkgname debugserver-types-0.5

Name:           rust-debugserver-types-0.5
Version:        0.5.0
Release:        %autorelease
Summary:        Rust crate "debugserver-types"
License:        MIT
URL:            https://github.com/Marwes/debugserver-types
#!RemoteAsset:  sha256:2bf6834a70ed14e8e4e41882df27190bea150f1f6ecf461f1033f8739cd8af4a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(schemafy-0.5/default) >= 0.5.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "debugserver-types"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
