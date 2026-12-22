# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-tcp
%global full_version 0.3.0-alpha.4
%global pkgname rama-tcp-0.3.0-alpha.4

Name:           rust-rama-tcp-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-tcp"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:fe60cd604f91196b3659a1b28945add2e8b10bd0b4e6373c93d024fb3197704b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-dns-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rand-0.9/default) >= 0.9.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(tokio-1/net) >= 1.48.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-tcp"

%package     -n %{name}+http
Summary:        TCP support for rama - feature "http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Provides:       crate(%{pkgname}/http) = %{version}

%description -n %{name}+http
This metapackage enables feature "http" for the Rust rama-tcp crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
