# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-socks5
%global full_version 0.3.0-alpha.4
%global pkgname rama-socks5-0.3.0-alpha.4

Name:           rust-rama-socks5-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-socks5"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:5468b263516daaf258de32542c1974b7cbe962363ad913dcb669f5d46db0ef3e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(byteorder-1/default) >= 1.5.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-tcp-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-tcp-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-udp-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(tokio-1/default) >= 1.48.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-socks5"

%package     -n %{name}+dns
Summary:        SOCKS5 support for rama - feature "dns"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rama-dns-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rand-0.9/default) >= 0.9.0
Provides:       crate(%{pkgname}/dns) = %{version}

%description -n %{name}+dns
This metapackage enables feature "dns" for the Rust rama-socks5 crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
