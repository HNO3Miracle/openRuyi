# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name oai-statsig-rust-client
%global full_version 0.1.1
%global pkgname oai-statsig-rust-client-0.1

Name:           rust-oai-statsig-rust-client-0.1
Version:        0.1.1
Release:        %autorelease
Summary:        Rust crate "oai-statsig-rust-client"
License:        Apache-2.0
URL:            FIXME
#!RemoteAsset:  sha256:bfd7aa16fc69922f38a8b0050ca8c6855079aa68a29e3df6caf78bcce5cb5dc9
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(ahash-0.8/serde) >= 0.8.0
Requires:       crate(arc-swap-1/default) >= 1.0.0
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(dashmap-6/default) >= 6.0.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-1/rc) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(serde-with-3/default) >= 3.0.0
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/io-util) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/net) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Requires:       crate(tracing-0.1/default) >= 0.1.0
Requires:       crate(url-2/default) >= 2.0.0
Requires:       crate(uuid-1/default) >= 1.0.0
Requires:       crate(uuid-1/v4) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "oai-statsig-rust-client"

%package     -n %{name}+compression-brotli
Summary:        OAI Statsig client SDK for feature gates, dynamic configs, and experiments in Rust applications - feature "compression-brotli"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(brotli-8/default) >= 8.0.0
Requires:       crate(reqwest-0.13/brotli) >= 0.13.0
Requires:       crate(reqwest-0.13/http2) >= 0.13.0
Requires:       crate(reqwest-0.13/json) >= 0.13.0
Requires:       crate(reqwest-0.13/rustls) >= 0.13.0
Provides:       crate(%{pkgname}/compression-brotli) = %{version}

%description -n %{name}+compression-brotli
This metapackage enables feature "compression-brotli" for the Rust oai-statsig-rust-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+compression-gzip
Summary:        OAI Statsig client SDK for feature gates, dynamic configs, and experiments in Rust applications - feature "compression-gzip"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(flate2-1/rust-backend) >= 1.0.0
Requires:       crate(reqwest-0.13/gzip) >= 0.13.0
Requires:       crate(reqwest-0.13/http2) >= 0.13.0
Requires:       crate(reqwest-0.13/json) >= 0.13.0
Requires:       crate(reqwest-0.13/rustls) >= 0.13.0
Provides:       crate(%{pkgname}/compression-gzip) = %{version}

%description -n %{name}+compression-gzip
This metapackage enables feature "compression-gzip" for the Rust oai-statsig-rust-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+compression-zstd
Summary:        OAI Statsig client SDK for feature gates, dynamic configs, and experiments in Rust applications - feature "compression-zstd"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.13/http2) >= 0.13.0
Requires:       crate(reqwest-0.13/json) >= 0.13.0
Requires:       crate(reqwest-0.13/rustls) >= 0.13.0
Requires:       crate(reqwest-0.13/zstd) >= 0.13.0
Requires:       crate(zstd-0.13/default) >= 0.13.0
Provides:       crate(%{pkgname}/compression-zstd) = %{version}

%description -n %{name}+compression-zstd
This metapackage enables feature "compression-zstd" for the Rust oai-statsig-rust-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        OAI Statsig client SDK for feature gates, dynamic configs, and experiments in Rust applications - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/compression-gzip) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust oai-statsig-rust-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        OAI Statsig client SDK for feature gates, dynamic configs, and experiments in Rust applications - feature "reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.13/http2) >= 0.13.0
Requires:       crate(reqwest-0.13/json) >= 0.13.0
Requires:       crate(reqwest-0.13/rustls) >= 0.13.0
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust oai-statsig-rust-client crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
