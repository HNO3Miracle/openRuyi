# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name fixed_decimal
%global full_version 0.7.3
%global pkgname fixed-decimal-0.7

Name:           rust-fixed-decimal-0.7
Version:        0.7.3
Release:        %autorelease
Summary:        Rust crate "fixed_decimal"
License:        Unicode-3.0
URL:            https://github.com/unicode-org/icu4x
#!RemoteAsset:  sha256:2214fb00f669ee96bee5bb29dfb1ddabe058b2bc426817efc79afa03c9bc55ae
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(displaydoc-0.2) >= 0.2.3
Requires:       crate(smallvec-1/const-new) >= 1.10.0
Requires:       crate(writeable-0.6/alloc) >= 0.6.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "fixed_decimal"

%package     -n %{name}+ryu
Summary:        API for representing numbers in a human-readable form - feature "ryu"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ryu-1/small) >= 1.0.5
Provides:       crate(%{pkgname}/ryu) = %{version}

%description -n %{name}+ryu
This metapackage enables feature "ryu" for the Rust fixed_decimal crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
