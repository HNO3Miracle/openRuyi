# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name schemafy_core
%global full_version 0.5.2
%global pkgname schemafy-core-0.5

Name:           rust-schemafy-core-0.5
Version:        0.5.2
Release:        %autorelease
Summary:        Rust crate "schemafy_core"
License:        MIT
URL:            https://github.com/Marwes/schemafy
#!RemoteAsset:  sha256:41781ae092f4fd52c9287efb74456aea0d3b90032d2ecad272bd14dbbcb0511b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "schemafy_core"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
