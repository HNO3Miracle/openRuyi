# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name age-core
%global full_version 0.12.0
%global pkgname age-core-0.12

Name:           rust-age-core-0.12
Version:        0.12.0
Release:        %autorelease
Summary:        Rust crate "age-core"
License:        MIT OR Apache-2.0
URL:            https://github.com/str4d/rage
#!RemoteAsset:  sha256:01d4375964d1501e5f1b32aef2ead573913893ff238448d4e9fdf1522d828656
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(base64-0.22/default) >= 0.22.0
Requires:       crate(bech32-0.11/default) >= 0.11.0
Requires:       crate(chacha20poly1305-0.10/alloc) >= 0.10.0
Requires:       crate(cookie-factory-0.3/default) >= 0.3.1
Requires:       crate(hkdf-0.12/default) >= 0.12.0
Requires:       crate(hpke-0.12/alloc) >= 0.12.0
Requires:       crate(io-tee-0.1/default) >= 0.1.1
Requires:       crate(nom-8/alloc) >= 8.0.0
Requires:       crate(rand-0.8/default) >= 0.8.0
Requires:       crate(secrecy-0.10/default) >= 0.10.0
Requires:       crate(sha2-0.10/default) >= 0.10.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "age-core"

%package     -n %{name}+tempfile
Summary:        [BETA] Common functions used across the age crates - feature "tempfile" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tempfile-3/default) >= 3.2.0
Provides:       crate(%{pkgname}/plugin) = %{version}
Provides:       crate(%{pkgname}/tempfile) = %{version}

%description -n %{name}+tempfile
This metapackage enables feature "tempfile" for the Rust age-core crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "plugin" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
