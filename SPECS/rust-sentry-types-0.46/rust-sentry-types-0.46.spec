# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name sentry-types
%global full_version 0.46.1
%global pkgname sentry-types-0.46

Name:           rust-sentry-types-0.46
Version:        0.46.1
Release:        %autorelease
Summary:        Rust crate "sentry-types"
License:        MIT
URL:            https://sentry.io/welcome/
#!RemoteAsset:  sha256:eecbd63e9d15a26a40675ed180d376fcb434635d2e33de1c24003f61e3e2230d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(debugid-0.8/default) >= 0.8.0
Requires:       crate(debugid-0.8/serde) >= 0.8.0
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(rand-0.9/default) >= 0.9.0
Requires:       crate(serde-1/default) >= 1.0.104
Requires:       crate(serde-1/derive) >= 1.0.104
Requires:       crate(serde-json-1/default) >= 1.0.46
Requires:       crate(thiserror-2/default) >= 2.0.12
Requires:       crate(time-0.3/default) >= 0.3.5
Requires:       crate(time-0.3/formatting) >= 0.3.5
Requires:       crate(time-0.3/parsing) >= 0.3.5
Requires:       crate(url-2/default) >= 2.1.1
Requires:       crate(url-2/serde) >= 2.1.1
Requires:       crate(uuid-1/default) >= 1.0.0
Requires:       crate(uuid-1/serde) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/protocol) = %{version}

%description
Source code for takopackized Rust crate "sentry-types"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
