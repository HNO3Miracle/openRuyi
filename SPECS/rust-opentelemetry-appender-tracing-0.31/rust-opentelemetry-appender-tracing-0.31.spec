# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry-appender-tracing
%global full_version 0.31.1
%global pkgname opentelemetry-appender-tracing-0.31

Name:           rust-opentelemetry-appender-tracing-0.31
Version:        0.31.1
Release:        %autorelease
Summary:        Rust crate "opentelemetry-appender-tracing"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry-appender-tracing
#!RemoteAsset:  sha256:ef6a1ac5ca3accf562b8c306fa8483c85f4390f768185ab775f242f7fe8fdcc2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(opentelemetry-0.31/logs) >= 0.31.0
Requires:       crate(tracing-0.1/std) >= 0.1.40
Requires:       crate(tracing-core-0.1) >= 0.1.33
Requires:       crate(tracing-subscriber-0.3/registry) >= 0.3.0
Requires:       crate(tracing-subscriber-0.3/std) >= 0.3.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "opentelemetry-appender-tracing"

%package     -n %{name}+experimental-metadata-attributes
Summary:        OpenTelemetry log appender for the tracing crate - feature "experimental_metadata_attributes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-log-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/experimental-metadata-attributes) = %{version}

%description -n %{name}+experimental-metadata-attributes
This metapackage enables feature "experimental_metadata_attributes" for the Rust opentelemetry-appender-tracing crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+log
Summary:        OpenTelemetry log appender for the tracing crate - feature "log"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(log-0.4/default) >= 0.4.21
Provides:       crate(%{pkgname}/log) = %{version}

%description -n %{name}+log
This metapackage enables feature "log" for the Rust opentelemetry-appender-tracing crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+spec-unstable-logs-enabled
Summary:        OpenTelemetry log appender for the tracing crate - feature "spec_unstable_logs_enabled"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/logs) >= 0.31.0
Requires:       crate(opentelemetry-0.31/spec-unstable-logs-enabled) >= 0.31.0
Provides:       crate(%{pkgname}/spec-unstable-logs-enabled) = %{version}

%description -n %{name}+spec-unstable-logs-enabled
This metapackage enables feature "spec_unstable_logs_enabled" for the Rust opentelemetry-appender-tracing crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing-opentelemetry
Summary:        OpenTelemetry log appender for the tracing crate - feature "tracing-opentelemetry" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-opentelemetry-0.32/default) >= 0.32.0
Provides:       crate(%{pkgname}/experimental-use-tracing-span-context) = %{version}
Provides:       crate(%{pkgname}/tracing-opentelemetry) = %{version}

%description -n %{name}+tracing-opentelemetry
This metapackage enables feature "tracing-opentelemetry" for the Rust opentelemetry-appender-tracing crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "experimental_use_tracing_span_context" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
