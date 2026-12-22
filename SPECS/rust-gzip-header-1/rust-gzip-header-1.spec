# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gzip-header
%global full_version 1.0.0
%global pkgname gzip-header-1

Name:           rust-gzip-header-1
Version:        1.0.0
Release:        %autorelease
Summary:        Rust crate "gzip-header"
License:        MIT OR Apache-2.0
URL:            https://github.com/oyvindln/gzip-header
#!RemoteAsset:  sha256:95cc527b92e6029a62960ad99aa8a6660faa4555fe5f731aab13aa6a921795a2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(crc32fast-1/default) >= 1.2.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gzip-header"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
