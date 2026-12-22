# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry-proto
%global full_version 0.31.0
%global pkgname opentelemetry-proto-0.31

Name:           rust-opentelemetry-proto-0.31
Version:        0.31.0
Release:        %autorelease
Summary:        Rust crate "opentelemetry-proto"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry-proto
#!RemoteAsset:  sha256:a7175df06de5eaee9909d4805a3d07e28bb752c34cab57fa9cff549da596b30f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(opentelemetry-0.31) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31) >= 0.31.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/profiles) = %{version}

%description
Source code for takopackized Rust crate "opentelemetry-proto"

%package     -n %{name}+base64
Summary:        Protobuf generated files and transformations - feature "base64"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(base64-0.22/default) >= 0.22.1
Provides:       crate(%{pkgname}/base64) = %{version}

%description -n %{name}+base64
This metapackage enables feature "base64" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+const-hex
Summary:        Protobuf generated files and transformations - feature "const-hex"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(const-hex-1/default) >= 1.14.1
Provides:       crate(%{pkgname}/const-hex) = %{version}

%description -n %{name}+const-hex
This metapackage enables feature "const-hex" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+full
Summary:        Protobuf generated files and transformations - feature "full" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/gen-tonic) = %{version}
Requires:       crate(%{pkgname}/internal-logs) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(%{pkgname}/with-serde) = %{version}
Requires:       crate(%{pkgname}/zpages) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/full) = %{version}

%description -n %{name}+full
This metapackage enables feature "full" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+gen-tonic
Summary:        Protobuf generated files and transformations - feature "gen-tonic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/gen-tonic-messages) = %{version}
Requires:       crate(tonic-0.14/channel) >= 0.14.1
Requires:       crate(tonic-0.14/codegen) >= 0.14.1
Provides:       crate(%{pkgname}/gen-tonic) = %{version}

%description -n %{name}+gen-tonic
This metapackage enables feature "gen-tonic" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gen-tonic-messages
Summary:        Protobuf generated files and transformations - feature "gen-tonic-messages"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/prost) = %{version}
Requires:       crate(%{pkgname}/tonic) = %{version}
Requires:       crate(%{pkgname}/tonic-prost) = %{version}
Provides:       crate(%{pkgname}/gen-tonic-messages) = %{version}

%description -n %{name}+gen-tonic-messages
This metapackage enables feature "gen-tonic-messages" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+internal-logs
Summary:        Protobuf generated files and transformations - feature "internal-logs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/internal-logs) >= 0.31.0
Provides:       crate(%{pkgname}/internal-logs) = %{version}

%description -n %{name}+internal-logs
This metapackage enables feature "internal-logs" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+logs
Summary:        Protobuf generated files and transformations - feature "logs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/logs) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/logs) >= 0.31.0
Provides:       crate(%{pkgname}/logs) = %{version}

%description -n %{name}+logs
This metapackage enables feature "logs" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+metrics
Summary:        Protobuf generated files and transformations - feature "metrics"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/metrics) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/metrics) >= 0.31.0
Provides:       crate(%{pkgname}/metrics) = %{version}

%description -n %{name}+metrics
This metapackage enables feature "metrics" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+prost
Summary:        Protobuf generated files and transformations - feature "prost"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prost-0.14/default) >= 0.14.0
Provides:       crate(%{pkgname}/prost) = %{version}

%description -n %{name}+prost
This metapackage enables feature "prost" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+schemars
Summary:        Protobuf generated files and transformations - feature "schemars" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(schemars-0.8/default) >= 0.8.0
Provides:       crate(%{pkgname}/schemars) = %{version}
Provides:       crate(%{pkgname}/with-schemars) = %{version}

%description -n %{name}+schemars
This metapackage enables feature "schemars" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "with-schemars" feature.

%package     -n %{name}+serde
Summary:        Protobuf generated files and transformations - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/serde-derive) >= 1.0.0
Requires:       crate(serde-1/std) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-json
Summary:        Protobuf generated files and transformations - feature "serde_json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+testing
Summary:        Protobuf generated files and transformations - feature "testing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/testing) >= 0.31.0
Provides:       crate(%{pkgname}/testing) = %{version}

%description -n %{name}+testing
This metapackage enables feature "testing" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tonic
Summary:        Protobuf generated files and transformations - feature "tonic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tonic-0.14/codegen) >= 0.14.1
Provides:       crate(%{pkgname}/tonic) = %{version}

%description -n %{name}+tonic
This metapackage enables feature "tonic" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tonic-prost
Summary:        Protobuf generated files and transformations - feature "tonic-prost"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tonic-prost-0.14/default) >= 0.14.1
Provides:       crate(%{pkgname}/tonic-prost) = %{version}

%description -n %{name}+tonic-prost
This metapackage enables feature "tonic-prost" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+trace
Summary:        Protobuf generated files and transformations - feature "trace" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/trace) >= 0.31.0
Provides:       crate(%{pkgname}/trace) = %{version}
Provides:       crate(%{pkgname}/zpages) = %{version}

%description -n %{name}+trace
This metapackage enables feature "trace" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "zpages" feature.

%package     -n %{name}+with-serde
Summary:        Protobuf generated files and transformations - feature "with-serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Requires:       crate(%{pkgname}/const-hex) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-json) = %{version}
Provides:       crate(%{pkgname}/with-serde) = %{version}

%description -n %{name}+with-serde
This metapackage enables feature "with-serde" for the Rust opentelemetry-proto crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
