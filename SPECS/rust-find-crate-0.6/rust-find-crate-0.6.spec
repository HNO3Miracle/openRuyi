# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name find-crate
%global full_version 0.6.3
%global pkgname find-crate-0.6

Name:           rust-find-crate-0.6
Version:        0.6.3
Release:        %autorelease
Summary:        Rust crate "find-crate"
License:        Apache-2.0 OR MIT
URL:            https://github.com/taiki-e/find-crate
#!RemoteAsset:  sha256:59a98bbaacea1c0eb6a0876280051b892eb73594fd90cf3b20e9c817029c57d2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(toml-0.5/default) >= 0.5.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "find-crate"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
