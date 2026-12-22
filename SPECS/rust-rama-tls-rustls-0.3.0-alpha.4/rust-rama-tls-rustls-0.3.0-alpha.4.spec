# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-tls-rustls
%global full_version 0.3.0-alpha.4
%global pkgname rama-tls-rustls-0.3.0-alpha.4

Name:           rust-rama-tls-rustls-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-tls-rustls"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:536d47f6b269fb20dffd45e4c04aa8b340698b3509326e3c36e444b4f33ce0d6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/tls) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rcgen-0.14/aws-lc-rs) >= 0.14.0
Requires:       crate(rcgen-0.14/pem) >= 0.14.0
Requires:       crate(rcgen-0.14/x509-parser) >= 0.14.0
Requires:       crate(rustls-0.23/aws-lc-rs) >= 0.23.0
Requires:       crate(rustls-0.23/logging) >= 0.23.0
Requires:       crate(rustls-0.23/std) >= 0.23.0
Requires:       crate(rustls-0.23/tls12) >= 0.23.0
Requires:       crate(rustls-native-certs-0.8/default) >= 0.8.0
Requires:       crate(rustls-pki-types-1/default) >= 1.0.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/io-std) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(tokio-rustls-0.26/aws-lc-rs) >= 0.26.0
Requires:       crate(tokio-rustls-0.26/logging) >= 0.26.0
Requires:       crate(tokio-rustls-0.26/tls12) >= 0.26.0
Requires:       crate(webpki-roots-1/default) >= 1.0.0
Requires:       crate(x509-parser-0.18/aws-lc-rs) >= 0.18.0
Requires:       crate(x509-parser-0.18/verify) >= 0.18.0
Requires:       crate(x509-parser-0.18/verify-aws) >= 0.18.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-tls-rustls"

%package     -n %{name}+http
Summary:        Tls implementations for rama using rustls - feature "http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Provides:       crate(%{pkgname}/http) = %{version}

%description -n %{name}+http
This metapackage enables feature "http" for the Rust rama-tls-rustls crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
