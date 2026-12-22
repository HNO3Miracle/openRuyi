# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry-http
%global full_version 0.31.0
%global pkgname opentelemetry-http-0.31

Name:           rust-opentelemetry-http-0.31
Version:        0.31.0
Release:        %autorelease
Summary:        Rust crate "opentelemetry-http"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry-http
#!RemoteAsset:  sha256:d7a6d09a73194e6b66df7c8f1b680f156d916a1a942abf2de06823dd02b7855d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(async-trait-0.1/default) >= 0.1.0
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(http-1/std) >= 1.1.0
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0

Provides:       crate(%{pkgname}) = %{version}

%description
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
Source code for takopackized Rust crate "opentelemetry-http"

%package     -n %{name}+hyper
Summary:        Helper implementations for sending HTTP requests - feature "hyper"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-body-util-0.1/default) >= 0.1.0
Requires:       crate(hyper-1) >= 1.3.0
Requires:       crate(hyper-util-0.1/client-legacy) >= 0.1.0
Requires:       crate(hyper-util-0.1/default) >= 0.1.0
Requires:       crate(hyper-util-0.1/http1) >= 0.1.0
Requires:       crate(hyper-util-0.1/http2) >= 0.1.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/hyper) = %{version}

%description -n %{name}+hyper
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
This metapackage enables feature "hyper" for the Rust opentelemetry-http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+internal-logs
Summary:        Helper implementations for sending HTTP requests - feature "internal-logs" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/internal-logs) >= 0.31.0
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/internal-logs) = %{version}

%description -n %{name}+internal-logs
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
This metapackage enables feature "internal-logs" for the Rust opentelemetry-http crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+reqwest
Summary:        Helper implementations for sending HTTP requests - feature "reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
This metapackage enables feature "reqwest" for the Rust opentelemetry-http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-blocking
Summary:        Helper implementations for sending HTTP requests - feature "reqwest-blocking"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12) >= 0.12.0
Requires:       crate(reqwest-0.12/blocking) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest-blocking) = %{version}

%description -n %{name}+reqwest-blocking
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
This metapackage enables feature "reqwest-blocking" for the Rust opentelemetry-http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-rustls
Summary:        Helper implementations for sending HTTP requests - feature "reqwest-rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12) >= 0.12.0
Requires:       crate(reqwest-0.12/rustls-tls-native-roots) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest-rustls) = %{version}

%description -n %{name}+reqwest-rustls
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
This metapackage enables feature "reqwest-rustls" for the Rust opentelemetry-http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-rustls-webpki-roots
Summary:        Helper implementations for sending HTTP requests - feature "reqwest-rustls-webpki-roots"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12) >= 0.12.0
Requires:       crate(reqwest-0.12/rustls-tls-webpki-roots) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest-rustls-webpki-roots) = %{version}

%description -n %{name}+reqwest-rustls-webpki-roots
Uses include propagating and extracting context over http, exporting telemetry, requesting sampling strategies.
This metapackage enables feature "reqwest-rustls-webpki-roots" for the Rust opentelemetry-http crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
