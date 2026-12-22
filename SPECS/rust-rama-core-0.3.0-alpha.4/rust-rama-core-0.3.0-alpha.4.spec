# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-core
%global full_version 0.3.0-alpha.4
%global pkgname rama-core-0.3.0-alpha.4

Name:           rust-rama-core-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-core"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:0b93751ab27c9d151e84c1100057eab3f2a6a1378bc31b62abd416ecb1847658
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(asynk-strim-0.1/default) >= 0.1.0
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(futures-0.3/default) >= 0.3.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-error-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-macros-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/fs) >= 1.48.0
Requires:       crate(tokio-1/io-std) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(tokio-graceful-0.2/default) >= 0.2.0
Requires:       crate(tokio-util-0.7/codec) >= 0.7.0
Requires:       crate(tokio-util-0.7/default) >= 0.7.0
Requires:       crate(tokio-util-0.7/io) >= 0.7.0
Requires:       crate(tokio-util-0.7/io-util) >= 0.7.0
Requires:       crate(tracing-0.1/default) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-core"

%package     -n %{name}+opentelemetry
Summary:        Rama service core code, used by rama and service authors - feature "opentelemetry"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/rt-tokio) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/trace) >= 0.31.0
Requires:       crate(opentelemetry-semantic-conventions-0.31/default) >= 0.31.0
Requires:       crate(opentelemetry-semantic-conventions-0.31/semconv-experimental) >= 0.31.0
Requires:       crate(tracing-opentelemetry-0.32/default) >= 0.32.0
Provides:       crate(%{pkgname}/opentelemetry) = %{version}

%description -n %{name}+opentelemetry
This metapackage enables feature "opentelemetry" for the Rust rama-core crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
