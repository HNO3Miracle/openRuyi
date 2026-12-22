# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name type-map
%global full_version 0.5.1
%global pkgname type-map-0.5

Name:           rust-type-map-0.5
Version:        0.5.1
Release:        %autorelease
Summary:        Rust crate "type-map"
License:        MIT OR Apache-2.0
URL:            https://github.com/kardeiz/type-map
#!RemoteAsset:  sha256:cb30dbbd9036155e74adad6812e9898d03ec374946234fbcebd5dfc7b9187b90
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(rustc-hash-2/default) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "type-map"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
