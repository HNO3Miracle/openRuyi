# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry
%global full_version 0.31.0
%global pkgname opentelemetry-0.31

Name:           rust-opentelemetry-0.31
Version:        0.31.0
Release:        %autorelease
Summary:        Rust crate "opentelemetry"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry
#!RemoteAsset:  sha256:b84bcd6ae87133e903af7ef497404dda70c60d0ea14895fc8a5e6722754fc2a0
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(js-sys-0.3/default) >= 0.3.63

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/logs) = %{version}
Provides:       crate(%{pkgname}/metrics) = %{version}
Provides:       crate(%{pkgname}/spec-unstable-logs-enabled) = %{version}

%description
Source code for takopackized Rust crate "opentelemetry"

%package     -n %{name}+default
Summary:        OpenTelemetry API for Rust - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures) = %{version}
Requires:       crate(%{pkgname}/internal-logs) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures
Summary:        OpenTelemetry API for Rust - feature "futures"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures-core) = %{version}
Requires:       crate(%{pkgname}/futures-sink) = %{version}
Requires:       crate(%{pkgname}/pin-project-lite) = %{version}
Provides:       crate(%{pkgname}/futures) = %{version}

%description -n %{name}+futures
This metapackage enables feature "futures" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-core
Summary:        OpenTelemetry API for Rust - feature "futures-core"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-core-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/futures-core) = %{version}

%description -n %{name}+futures-core
This metapackage enables feature "futures-core" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-sink
Summary:        OpenTelemetry API for Rust - feature "futures-sink"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-sink-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/futures-sink) = %{version}

%description -n %{name}+futures-sink
This metapackage enables feature "futures-sink" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pin-project-lite
Summary:        OpenTelemetry API for Rust - feature "pin-project-lite"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/pin-project-lite) = %{version}

%description -n %{name}+pin-project-lite
This metapackage enables feature "pin-project-lite" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+thiserror
Summary:        OpenTelemetry API for Rust - feature "thiserror"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(thiserror-2) >= 2.0.0
Provides:       crate(%{pkgname}/thiserror) = %{version}

%description -n %{name}+thiserror
This metapackage enables feature "thiserror" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+trace
Summary:        OpenTelemetry API for Rust - feature "trace" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures) = %{version}
Requires:       crate(%{pkgname}/thiserror) = %{version}
Provides:       crate(%{pkgname}/testing) = %{version}
Provides:       crate(%{pkgname}/trace) = %{version}

%description -n %{name}+trace
This metapackage enables feature "trace" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "testing" feature.

%package     -n %{name}+tracing
Summary:        OpenTelemetry API for Rust - feature "tracing" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1) >= 0.1.40
Provides:       crate(%{pkgname}/internal-logs) = %{version}
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust opentelemetry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "internal-logs" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
