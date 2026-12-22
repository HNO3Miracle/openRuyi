# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name deno_core_icudata
%global full_version 0.78.0
%global pkgname deno-core-icudata-0.78

Name:           rust-deno-core-icudata-0.78
Version:        0.78.0
Release:        %autorelease
Summary:        Rust crate "deno_core_icudata"
License:        MIT
URL:            https://github.com/denoland/deno_core_icudata
#!RemoteAsset:  sha256:b963d2d79672b4c379e4511acccd27bb35b4c1b32a93f596d52ff14a064293bc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "deno_core_icudata"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
