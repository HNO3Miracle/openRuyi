# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-http-headers
%global full_version 0.3.0-alpha.4
%global pkgname rama-http-headers-0.3.0-alpha.4

Name:           rust-rama-http-headers-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-http-headers"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:9d74fe0cd9bd4440827dc6dc0f504cf66065396532e798891dee2c1b740b2285
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(base64-0.22/default) >= 0.22.0
Requires:       crate(chrono-0.4/clock) >= 0.4.0
Requires:       crate(chrono-0.4/oldtime) >= 0.4.0
Requires:       crate(chrono-0.4/serde) >= 0.4.0
Requires:       crate(const-format-0.2/default) >= 0.2.0
Requires:       crate(httpdate-1/default) >= 1.0.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-error-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-macros-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rand-0.9/default) >= 0.9.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(sha1-0.10/default) >= 0.10.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-http-headers"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
