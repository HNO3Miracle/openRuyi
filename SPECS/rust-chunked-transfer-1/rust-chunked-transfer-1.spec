# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name chunked_transfer
%global full_version 1.5.0
%global pkgname chunked-transfer-1

Name:           rust-chunked-transfer-1
Version:        1.5.0
Release:        %autorelease
Summary:        Rust crate "chunked_transfer"
License:        MIT OR Apache-2.0
URL:            https://github.com/frewsxcv/rust-chunked-transfer
#!RemoteAsset:  sha256:6e4de3bc4ea267985becf712dc6d9eed8b04c953b3fcfb339ebc87acd9804901
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "chunked_transfer"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
