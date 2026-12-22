# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name compression-core
%global full_version 0.4.34
%global pkgname compression-core-0.4

Name:           rust-compression-core-0.4
Version:        0.4.34
Release:        %autorelease
Summary:        Rust crate "compression-core"
License:        MIT OR Apache-2.0
URL:            https://github.com/Nullus157/async-compression
#!RemoteAsset:  sha256:2ebdda89edc534bf8d5dd2857562633b6495557e5846552ade994b99ed13c36a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "compression-core"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
