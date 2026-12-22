# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name bech32
%global full_version 0.11.1
%global pkgname bech32-0.11

Name:           rust-bech32-0.11
Version:        0.11.1
Release:        %autorelease
Summary:        Rust crate "bech32"
License:        MIT
URL:            https://github.com/rust-bitcoin/rust-bech32
#!RemoteAsset:  sha256:32637268377fc7b10a8c6d51de3e7fba1ce5dd371a96e342b34e6078db558e7f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "bech32"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
