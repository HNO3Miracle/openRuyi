# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry-otlp
%global full_version 0.31.0
%global pkgname opentelemetry-otlp-0.31

Name:           rust-opentelemetry-otlp-0.31
Version:        0.31.0
Release:        %autorelease
Summary:        Rust crate "opentelemetry-otlp"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry-otlp
#!RemoteAsset:  sha256:7a2366db2dca4d2ad033cad11e6ee42844fd727007af5ad04a1730f4cb8163bf
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(opentelemetry-0.31) >= 0.31.0
Requires:       crate(opentelemetry-proto-0.31) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31) >= 0.31.0
Requires:       crate(thiserror-2) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "opentelemetry-otlp"

%package     -n %{name}+default
Summary:        Exporter for the OpenTelemetry Collector - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http-proto) = %{version}
Requires:       crate(%{pkgname}/internal-logs) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/reqwest-blocking-client) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+flate2
Summary:        Exporter for the OpenTelemetry Collector - feature "flate2" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(flate2-1/default) >= 1.1.2
Provides:       crate(%{pkgname}/flate2) = %{version}
Provides:       crate(%{pkgname}/gzip-http) = %{version}

%description -n %{name}+flate2
This metapackage enables feature "flate2" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "gzip-http" feature.

%package     -n %{name}+grpc-tonic
Summary:        Exporter for the OpenTelemetry Collector - feature "grpc-tonic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http) = %{version}
Requires:       crate(%{pkgname}/prost) = %{version}
Requires:       crate(%{pkgname}/tokio) = %{version}
Requires:       crate(%{pkgname}/tonic) = %{version}
Requires:       crate(opentelemetry-proto-0.31/gen-tonic) >= 0.31.0
Provides:       crate(%{pkgname}/grpc-tonic) = %{version}

%description -n %{name}+grpc-tonic
This metapackage enables feature "grpc-tonic" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gzip-tonic
Summary:        Exporter for the OpenTelemetry Collector - feature "gzip-tonic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tonic-0.14/gzip) >= 0.14.1
Provides:       crate(%{pkgname}/gzip-tonic) = %{version}

%description -n %{name}+gzip-tonic
This metapackage enables feature "gzip-tonic" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http
Summary:        Exporter for the OpenTelemetry Collector - feature "http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-1/std) >= 1.1.0
Provides:       crate(%{pkgname}/http) = %{version}

%description -n %{name}+http
This metapackage enables feature "http" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http-json
Summary:        Exporter for the OpenTelemetry Collector - feature "http-json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/opentelemetry-http) = %{version}
Requires:       crate(%{pkgname}/prost) = %{version}
Requires:       crate(%{pkgname}/serde-json) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(opentelemetry-proto-0.31/gen-tonic-messages) >= 0.31.0
Requires:       crate(opentelemetry-proto-0.31/with-serde) >= 0.31.0
Provides:       crate(%{pkgname}/http-json) = %{version}

%description -n %{name}+http-json
This metapackage enables feature "http-json" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http-proto
Summary:        Exporter for the OpenTelemetry Collector - feature "http-proto"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/opentelemetry-http) = %{version}
Requires:       crate(%{pkgname}/prost) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(opentelemetry-proto-0.31/gen-tonic-messages) >= 0.31.0
Provides:       crate(%{pkgname}/http-proto) = %{version}

%description -n %{name}+http-proto
This metapackage enables feature "http-proto" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+hyper-client
Summary:        Exporter for the OpenTelemetry Collector - feature "hyper-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-http-0.31/hyper) >= 0.31.0
Provides:       crate(%{pkgname}/hyper-client) = %{version}

%description -n %{name}+hyper-client
This metapackage enables feature "hyper-client" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+integration-testing
Summary:        Exporter for the OpenTelemetry Collector - feature "integration-testing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(%{pkgname}/prost) = %{version}
Requires:       crate(%{pkgname}/tonic) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(tokio-1/full) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Provides:       crate(%{pkgname}/integration-testing) = %{version}

%description -n %{name}+integration-testing
This metapackage enables feature "integration-testing" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+internal-logs
Summary:        Exporter for the OpenTelemetry Collector - feature "internal-logs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tracing) = %{version}
Requires:       crate(opentelemetry-http-0.31/internal-logs) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/internal-logs) >= 0.31.0
Provides:       crate(%{pkgname}/internal-logs) = %{version}

%description -n %{name}+internal-logs
This metapackage enables feature "internal-logs" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+logs
Summary:        Exporter for the OpenTelemetry Collector - feature "logs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/logs) >= 0.31.0
Requires:       crate(opentelemetry-proto-0.31/logs) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/logs) >= 0.31.0
Provides:       crate(%{pkgname}/logs) = %{version}

%description -n %{name}+logs
This metapackage enables feature "logs" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+metrics
Summary:        Exporter for the OpenTelemetry Collector - feature "metrics"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/metrics) >= 0.31.0
Requires:       crate(opentelemetry-proto-0.31/metrics) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/metrics) >= 0.31.0
Provides:       crate(%{pkgname}/metrics) = %{version}

%description -n %{name}+metrics
This metapackage enables feature "metrics" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+opentelemetry-http
Summary:        Exporter for the OpenTelemetry Collector - feature "opentelemetry-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-http-0.31) >= 0.31.0
Provides:       crate(%{pkgname}/opentelemetry-http) = %{version}

%description -n %{name}+opentelemetry-http
This metapackage enables feature "opentelemetry-http" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+prost
Summary:        Exporter for the OpenTelemetry Collector - feature "prost"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prost-0.14/default) >= 0.14.0
Provides:       crate(%{pkgname}/prost) = %{version}

%description -n %{name}+prost
This metapackage enables feature "prost" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        Exporter for the OpenTelemetry Collector - feature "reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-blocking-client
Summary:        Exporter for the OpenTelemetry Collector - feature "reqwest-blocking-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-http-0.31/reqwest-blocking) >= 0.31.0
Requires:       crate(reqwest-0.12/blocking) >= 0.12.0
Provides:       crate(%{pkgname}/reqwest-blocking-client) = %{version}

%description -n %{name}+reqwest-blocking-client
This metapackage enables feature "reqwest-blocking-client" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-client
Summary:        Exporter for the OpenTelemetry Collector - feature "reqwest-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(opentelemetry-http-0.31/reqwest) >= 0.31.0
Provides:       crate(%{pkgname}/reqwest-client) = %{version}

%description -n %{name}+reqwest-client
This metapackage enables feature "reqwest-client" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-rustls
Summary:        Exporter for the OpenTelemetry Collector - feature "reqwest-rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(opentelemetry-http-0.31/reqwest-rustls) >= 0.31.0
Provides:       crate(%{pkgname}/reqwest-rustls) = %{version}

%description -n %{name}+reqwest-rustls
This metapackage enables feature "reqwest-rustls" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-rustls-webpki-roots
Summary:        Exporter for the OpenTelemetry Collector - feature "reqwest-rustls-webpki-roots"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(opentelemetry-http-0.31/reqwest-rustls-webpki-roots) >= 0.31.0
Provides:       crate(%{pkgname}/reqwest-rustls-webpki-roots) = %{version}

%description -n %{name}+reqwest-rustls-webpki-roots
This metapackage enables feature "reqwest-rustls-webpki-roots" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Exporter for the OpenTelemetry Collector - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-json
Summary:        Exporter for the OpenTelemetry Collector - feature "serde_json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serialize
Summary:        Exporter for the OpenTelemetry Collector - feature "serialize"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-json) = %{version}
Provides:       crate(%{pkgname}/serialize) = %{version}

%description -n %{name}+serialize
This metapackage enables feature "serialize" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls
Summary:        Exporter for the OpenTelemetry Collector - feature "tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tonic-0.14/tls-ring) >= 0.14.1
Provides:       crate(%{pkgname}/tls) = %{version}

%description -n %{name}+tls
This metapackage enables feature "tls" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls-roots
Summary:        Exporter for the OpenTelemetry Collector - feature "tls-roots"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tls) = %{version}
Requires:       crate(tonic-0.14/tls-native-roots) >= 0.14.1
Provides:       crate(%{pkgname}/tls-roots) = %{version}

%description -n %{name}+tls-roots
This metapackage enables feature "tls-roots" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls-webpki-roots
Summary:        Exporter for the OpenTelemetry Collector - feature "tls-webpki-roots"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tls) = %{version}
Requires:       crate(tonic-0.14/tls-webpki-roots) >= 0.14.1
Provides:       crate(%{pkgname}/tls-webpki-roots) = %{version}

%description -n %{name}+tls-webpki-roots
This metapackage enables feature "tls-webpki-roots" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio
Summary:        Exporter for the OpenTelemetry Collector - feature "tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tonic
Summary:        Exporter for the OpenTelemetry Collector - feature "tonic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tonic-0.14) >= 0.14.1
Provides:       crate(%{pkgname}/tonic) = %{version}

%description -n %{name}+tonic
This metapackage enables feature "tonic" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+trace
Summary:        Exporter for the OpenTelemetry Collector - feature "trace"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Requires:       crate(opentelemetry-proto-0.31/trace) >= 0.31.0
Requires:       crate(opentelemetry-sdk-0.31/trace) >= 0.31.0
Provides:       crate(%{pkgname}/trace) = %{version}

%description -n %{name}+trace
This metapackage enables feature "trace" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        Exporter for the OpenTelemetry Collector - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1) >= 0.1.40
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zstd
Summary:        Exporter for the OpenTelemetry Collector - feature "zstd" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zstd-0.13/default) >= 0.13.0
Provides:       crate(%{pkgname}/zstd) = %{version}
Provides:       crate(%{pkgname}/zstd-http) = %{version}

%description -n %{name}+zstd
This metapackage enables feature "zstd" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "zstd-http" feature.

%package     -n %{name}+zstd-tonic
Summary:        Exporter for the OpenTelemetry Collector - feature "zstd-tonic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tonic-0.14/zstd) >= 0.14.1
Provides:       crate(%{pkgname}/zstd-tonic) = %{version}

%description -n %{name}+zstd-tonic
This metapackage enables feature "zstd-tonic" for the Rust opentelemetry-otlp crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
