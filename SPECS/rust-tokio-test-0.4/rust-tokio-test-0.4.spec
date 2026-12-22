# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tokio-test
%global full_version 0.4.5
%global pkgname tokio-test-0.4

Name:           rust-tokio-test-0.4
Version:        0.4.5
Release:        %autorelease
Summary:        Rust crate "tokio-test"
License:        MIT
URL:            https://tokio.rs
#!RemoteAsset:  sha256:3f6d24790a10a7af737693a3e8f1d03faef7e6ca0cc99aae5066f533766de545
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(futures-core-0.3/default) >= 0.3.0
Requires:       crate(tokio-1/default) >= 1.2.0
Requires:       crate(tokio-1/rt) >= 1.2.0
Requires:       crate(tokio-1/sync) >= 1.2.0
Requires:       crate(tokio-1/test-util) >= 1.2.0
Requires:       crate(tokio-1/time) >= 1.2.0
Requires:       crate(tokio-stream-0.1/default) >= 0.1.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "tokio-test"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
