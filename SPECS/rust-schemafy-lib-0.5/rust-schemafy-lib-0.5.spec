# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name schemafy_lib
%global full_version 0.5.2
%global pkgname schemafy-lib-0.5

Name:           rust-schemafy-lib-0.5
Version:        0.5.2
Release:        %autorelease
Summary:        Rust crate "schemafy_lib"
License:        MIT
URL:            https://github.com/Marwes/schemafy
#!RemoteAsset:  sha256:e953db32579999ca98c451d80801b6f6a7ecba6127196c5387ec0774c528befa
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(inflector-0.11/default) >= 0.11.0
Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(schemafy-core-0.5/default) >= 0.5.2
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-derive-1/default) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(syn-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "schemafy_lib"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
