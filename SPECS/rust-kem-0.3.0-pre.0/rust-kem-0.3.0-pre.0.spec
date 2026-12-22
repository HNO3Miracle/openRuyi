# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name kem
%global full_version 0.3.0-pre.0
%global pkgname kem-0.3.0-pre.0

Name:           rust-kem-0.3.0-pre.0
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "kem"
License:        Apache-2.0 OR MIT
URL:            https://github.com/RustCrypto/traits/tree/master/kem
#!RemoteAsset:  sha256:2b8645470337db67b01a7f966decf7d0bafedbae74147d33e641c67a91df239f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(rand-core-0.6/default) >= 0.6.0
Requires:       crate(zeroize-1) >= 1.7.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "kem"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
