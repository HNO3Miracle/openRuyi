# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name h3-datagram
%global full_version 0.0.3
%global pkgname h3-datagram-0.0.3

Name:           rust-h3-datagram-0.0.3
Version:        0.0.3
Release:        %autorelease
Summary:        Rust crate "h3-datagram"
License:        MIT
URL:            https://github.com/hyperium/h3
#!RemoteAsset:  sha256:33506259bf069eb8ea1163917f9712bcb0826a8f347ea8d56eba19a3c6f00640
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bytes-1/default) >= 1.4.0
Requires:       crate(h3-0.0.9/default) >= 0.0.9
Requires:       crate(h3-0.0.9/i-implement-a-third-party-backend-and-opt-into-breaking-changes) >= 0.0.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "h3-datagram"

%package     -n %{name}+tracing
Summary:        Rfc9297 extension for the h3 crate - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1/default) >= 0.1.40
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust h3-datagram crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
