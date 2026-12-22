# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name h3
%global full_version 0.0.9
%global pkgname h3-0.0.9

Name:           rust-h3-0.0.9
Version:        0.0.9
Release:        %autorelease
Summary:        Rust crate "h3"
License:        MIT
URL:            https://github.com/hyperium/h3
#!RemoteAsset:  sha256:1f4e2c6a913fc1792a3f22d0e4b6f48378956aec17a6dc5a59b52c2e7138944e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(fastrand-2/default) >= 2.0.1
Requires:       crate(futures-util-0.3/io) >= 0.3.0
Requires:       crate(http-1/default) >= 1.1.0
Requires:       crate(pin-project-lite-0.2) >= 0.2.0
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/i-implement-a-third-party-backend-and-opt-into-breaking-changes) = %{version}

%description
Source code for takopackized Rust crate "h3"

%package     -n %{name}+tracing
Summary:        Async HTTP/3 implementation - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1/default) >= 0.1.40
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust h3 crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
