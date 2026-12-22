# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tokio-graceful
%global full_version 0.2.2
%global pkgname tokio-graceful-0.2

Name:           rust-tokio-graceful-0.2
Version:        0.2.2
Release:        %autorelease
Summary:        Rust crate "tokio-graceful"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/tokio-graceful
#!RemoteAsset:  sha256:45740b38b48641855471cd402922e89156bdfbd97b69b45eeff170369cc18c7d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(loom-0.7/checkpoint) >= 0.7.0
Requires:       crate(loom-0.7/default) >= 0.7.0
Requires:       crate(loom-0.7/futures) >= 0.7.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(slab-0.4/default) >= 0.4.0
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/signal) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Requires:       crate(tracing-0.1/default) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "tokio-graceful"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
