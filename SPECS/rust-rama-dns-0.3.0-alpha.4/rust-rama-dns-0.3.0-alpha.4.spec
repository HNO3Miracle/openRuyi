# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-dns
%global full_version 0.3.0-alpha.4
%global pkgname rama-dns-0.3.0-alpha.4

Name:           rust-rama-dns-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-dns"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:e340fef2799277e204260b17af01bc23604712092eacd6defe40167f304baed8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(hickory-resolver-0.25/system-config) >= 0.25.0
Requires:       crate(hickory-resolver-0.25/tokio) >= 0.25.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(tokio-1/net) >= 1.48.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-dns"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
