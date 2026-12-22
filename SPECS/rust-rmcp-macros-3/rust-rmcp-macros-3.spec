# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rmcp-macros
%global full_version 3.14.0
%global pkgname rmcp-macros-3

Name:           rust-rmcp-macros-3
Version:        3.14.0
Release:        %autorelease
Summary:        Rust crate "rmcp-macros"
License:        Apache-2.0
URL:            https://github.com/modelcontextprotocol/rust-sdk
#!RemoteAsset:  sha256:cb56facdba9ee409a2c1a251513a14f49620cfc2abc1827734bc86f25518f752
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(darling-0.24/default) >= 0.24.0
Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(syn-3/default) >= 3.0.0
Requires:       crate(syn-3/full) >= 3.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/local) = %{version}

%description
Source code for takopackized Rust crate "rmcp-macros"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
