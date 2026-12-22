# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name bytes-utils
%global full_version 0.1.4
%global pkgname bytes-utils-0.1

Name:           rust-bytes-utils-0.1
Version:        0.1.4
Release:        %autorelease
Summary:        Rust crate "bytes-utils"
License:        Apache-2.0 OR MIT
URL:            https://github.com/vorner/bytes-utils
#!RemoteAsset:  sha256:7dafe3a8757b027e2be6e4e5601ed563c55989fcf1546e933c66c8eb3a058d35
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bytes-1) >= 1.0.0
Requires:       crate(either-1) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "bytes-utils"

%package     -n %{name}+serde
Summary:        Additional utilities for working with the bytes crate - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytes-1/serde) >= 1.0.0
Requires:       crate(serde-1) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust bytes-utils crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Additional utilities for working with the bytes crate - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytes-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust bytes-utils crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
