# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-http
%global full_version 0.3.0-alpha.4
%global pkgname rama-http-0.3.0-alpha.4

Name:           rust-rama-http-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-http"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:453d60af031e23af2d48995e41b17023f6150044738680508b63671f8d7417dd
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(base64-0.22/default) >= 0.22.0
Requires:       crate(bitflags-2/default) >= 2.10.0
Requires:       crate(chrono-0.4/clock) >= 0.4.0
Requires:       crate(chrono-0.4/oldtime) >= 0.4.0
Requires:       crate(chrono-0.4/serde) >= 0.4.0
Requires:       crate(const-format-0.2/default) >= 0.2.0
Requires:       crate(csv-1/default) >= 1.4.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(http-range-header-0.4/default) >= 0.4.0
Requires:       crate(httpdate-1/default) >= 1.0.0
Requires:       crate(iri-string-0.7/default) >= 0.7.0
Requires:       crate(matchit-0.9/default) >= 0.9.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(percent-encoding-2/default) >= 2.3.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(radix-trie-0.3/default) >= 0.3.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-error-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-headers-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rand-0.9/default) >= 0.9.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-html-form-0.3/default) >= 0.3.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/fs) >= 1.48.0
Requires:       crate(tokio-1/io-std) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(uuid-1/default) >= 1.18.0
Requires:       crate(uuid-1/v4) >= 1.18.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-http"

%package     -n %{name}+compression
Summary:        Rama http layers, services and other utilities - feature "compression"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-compression-0.4/brotli) >= 0.4.0
Requires:       crate(async-compression-0.4/default) >= 0.4.0
Requires:       crate(async-compression-0.4/gzip) >= 0.4.0
Requires:       crate(async-compression-0.4/tokio) >= 0.4.0
Requires:       crate(async-compression-0.4/zlib) >= 0.4.0
Requires:       crate(async-compression-0.4/zstd) >= 0.4.0
Requires:       crate(compression-codecs-0.4/brotli) >= 0.4.0
Requires:       crate(compression-codecs-0.4/default) >= 0.4.0
Requires:       crate(compression-codecs-0.4/deflate) >= 0.4.0
Requires:       crate(compression-codecs-0.4/gzip) >= 0.4.0
Requires:       crate(compression-codecs-0.4/zstd) >= 0.4.0
Requires:       crate(compression-core-0.4/default) >= 0.4.0
Requires:       crate(flate2-1/default) >= 1.1.0
Requires:       crate(rawzip-0.4/default) >= 0.4.0
Provides:       crate(%{pkgname}/compression) = %{version}

%description -n %{name}+compression
This metapackage enables feature "compression" for the Rust rama-http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+opentelemetry
Summary:        Rama http layers, services and other utilities - feature "opentelemetry"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-http-0.31) >= 0.31.0
Requires:       crate(rama-core-0.3.0-alpha.4/opentelemetry) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/opentelemetry) >= 0.3.0-alpha.4
Provides:       crate(%{pkgname}/opentelemetry) = %{version}

%description -n %{name}+opentelemetry
This metapackage enables feature "opentelemetry" for the Rust rama-http crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls
Summary:        Rama http layers, services and other utilities - feature "tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rama-net-0.3.0-alpha.4/http) >= 0.3.0-alpha.4
Requires:       crate(rama-net-0.3.0-alpha.4/tls) >= 0.3.0-alpha.4
Provides:       crate(%{pkgname}/tls) = %{version}

%description -n %{name}+tls
This metapackage enables feature "tls" for the Rust rama-http crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
