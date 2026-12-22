# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ascii
%global full_version 1.1.0
%global pkgname ascii-1

Name:           rust-ascii-1
Version:        1.1.0
Release:        %autorelease
Summary:        Rust crate "ascii"
License:        Apache-2.0 OR MIT
URL:            https://github.com/tomprogrammer/rust-ascii
#!RemoteAsset:  sha256:d92bec98840b8f03a5ff5413de5293bfcd8bf96467cf5452609f939ec6f5de16
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "ascii"

%package     -n %{name}+serde
Summary:        ASCII-only equivalents to `char`, `str` and `String` - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.25
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust ascii crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-test
Summary:        ASCII-only equivalents to `char`, `str` and `String` - feature "serde_test"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-test-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-test) = %{version}

%description -n %{name}+serde-test
This metapackage enables feature "serde_test" for the Rust ascii crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
