# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-http-backend
%global full_version 0.3.0-alpha.4
%global pkgname rama-http-backend-0.3.0-alpha.4

Name:           rust-rama-http-backend-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-http-backend"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:f3ff6a3c8ae690be8167e43777ba0bf6b0c8c2f6de165c538666affe2a32fd81
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(h2-0.4/default) >= 0.4.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-headers-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-tcp-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-tcp-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-unix-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-http-backend"

%package     -n %{name}+tls
Summary:        Error types and utilities for rama - feature "tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/tls) >= 0.3.0-alpha.4
Provides:       crate(%{pkgname}/tls) = %{version}

%description -n %{name}+tls
This metapackage enables feature "tls" for the Rust rama-http-backend crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
