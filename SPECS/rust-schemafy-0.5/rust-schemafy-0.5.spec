# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name schemafy
%global full_version 0.5.2
%global pkgname schemafy-0.5

Name:           rust-schemafy-0.5
Version:        0.5.2
Release:        %autorelease
Summary:        Rust crate "schemafy"
License:        MIT
URL:            https://github.com/Marwes/schemafy
#!RemoteAsset:  sha256:8aea5ba40287dae331f2c48b64dbc8138541f5e97ee8793caa7948c1f31d86d5
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(inflector-0.11/default) >= 0.11.0
Requires:       crate(schemafy-core-0.5/default) >= 0.5.2
Requires:       crate(schemafy-lib-0.5/default) >= 0.5.2
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-derive-1/default) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(serde-repr-0.1/default) >= 0.1.6
Requires:       crate(syn-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/generate-tests) = %{version}
Provides:       crate(%{pkgname}/internal-regenerate) = %{version}

%description
Source code for takopackized Rust crate "schemafy"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
