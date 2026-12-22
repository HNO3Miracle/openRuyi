# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cidr
%global full_version 0.3.2
%global pkgname cidr-0.3

Name:           rust-cidr-0.3
Version:        0.3.2
Release:        %autorelease
Summary:        Rust crate "cidr"
License:        MIT
URL:            https://github.com/stbuehler/rust-cidr
#!RemoteAsset:  sha256:579504560394e388085d0c080ea587dfa5c15f7e251b4d5247d1e1a61d1d6928
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/no-unsafe) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "cidr"

%package     -n %{name}+bitstring
Summary:        IP network and IP host within network types - feature "bitstring"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bitstring-0.2/default) >= 0.2.0
Requires:       crate(bitstring-0.2/net) >= 0.2.0
Provides:       crate(%{pkgname}/bitstring) = %{version}

%description -n %{name}+bitstring
This metapackage enables feature "bitstring" for the Rust cidr crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        IP network and IP host within network types - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1) >= 1.0.210
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust cidr crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
