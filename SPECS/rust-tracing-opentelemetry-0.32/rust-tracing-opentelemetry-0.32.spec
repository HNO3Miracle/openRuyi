# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tracing-opentelemetry
%global full_version 0.32.1
%global pkgname tracing-opentelemetry-0.32

Name:           rust-tracing-opentelemetry-0.32
Version:        0.32.1
Release:        %autorelease
Summary:        Rust crate "tracing-opentelemetry"
License:        MIT
URL:            https://github.com/tokio-rs/tracing-opentelemetry
#!RemoteAsset:  sha256:1ac28f2d093c6c477eaa76b23525478f38de514fa9aeb1285738d4b97a9552fc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(js-sys-0.3/default) >= 0.3.64
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Requires:       crate(tracing-0.1/std) >= 0.1.35
Requires:       crate(tracing-core-0.1/default) >= 0.1.28
Requires:       crate(tracing-subscriber-0.3/registry) >= 0.3.22
Requires:       crate(tracing-subscriber-0.3/std) >= 0.3.22
Requires:       crate(web-time-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "tracing-opentelemetry"

%package     -n %{name}+default
Summary:        OpenTelemetry integration for tracing - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/tracing-log) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust tracing-opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+lazy-static
Summary:        OpenTelemetry integration for tracing - feature "lazy_static"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lazy-static-1/default) >= 1.0.2
Provides:       crate(%{pkgname}/lazy-static) = %{version}

%description -n %{name}+lazy-static
This metapackage enables feature "lazy_static" for the Rust tracing-opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+metrics
Summary:        OpenTelemetry integration for tracing - feature "metrics"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/smallvec) = %{version}
Requires:       crate(opentelemetry-0.31/metrics) >= 0.31.0
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Provides:       crate(%{pkgname}/metrics) = %{version}

%description -n %{name}+metrics
This metapackage enables feature "metrics" for the Rust tracing-opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+smallvec
Summary:        OpenTelemetry integration for tracing - feature "smallvec"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(smallvec-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/smallvec) = %{version}

%description -n %{name}+smallvec
This metapackage enables feature "smallvec" for the Rust tracing-opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing-log
Summary:        OpenTelemetry integration for tracing - feature "tracing-log"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-log-0.2) >= 0.2.0
Provides:       crate(%{pkgname}/tracing-log) = %{version}

%description -n %{name}+tracing-log
This metapackage enables feature "tracing-log" for the Rust tracing-opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
