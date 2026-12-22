# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry_sdk
%global full_version 0.31.0
%global pkgname opentelemetry-sdk-0.31

Name:           rust-opentelemetry-sdk-0.31
Version:        0.31.0
Release:        %autorelease
Summary:        Rust crate "opentelemetry_sdk"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry-sdk
#!RemoteAsset:  sha256:e14ae4f5991976fd48df6d843de219ca6d31b01daaab2dad5af2badeded372bd
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(futures-channel-0.3/default) >= 0.3.0
Requires:       crate(futures-executor-0.3/default) >= 0.3.0
Requires:       crate(futures-util-0.3/async-await-macro) >= 0.3.0
Requires:       crate(futures-util-0.3/sink) >= 0.3.0
Requires:       crate(futures-util-0.3/std) >= 0.3.0
Requires:       crate(opentelemetry-0.31) >= 0.31.0
Requires:       crate(thiserror-2) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/experimental-async-runtime) = %{version}

%description
Source code for takopackized Rust crate "opentelemetry_sdk"

%package     -n %{name}+default
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/internal-logs) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+experimental-logs-batch-log-processor-with-async-runtime
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "experimental_logs_batch_log_processor_with_async_runtime"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/experimental-async-runtime) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Provides:       crate(%{pkgname}/experimental-logs-batch-log-processor-with-async-runtime) = %{version}

%description -n %{name}+experimental-logs-batch-log-processor-with-async-runtime
This metapackage enables feature "experimental_logs_batch_log_processor_with_async_runtime" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+experimental-metrics-periodicreader-with-async-runtime
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "experimental_metrics_periodicreader_with_async_runtime"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/experimental-async-runtime) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Provides:       crate(%{pkgname}/experimental-metrics-periodicreader-with-async-runtime) = %{version}

%description -n %{name}+experimental-metrics-periodicreader-with-async-runtime
This metapackage enables feature "experimental_metrics_periodicreader_with_async_runtime" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+experimental-trace-batch-span-processor-with-async-runtime
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "experimental_trace_batch_span_processor_with_async_runtime"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/experimental-async-runtime) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(tokio-1/sync) >= 1.0.0
Provides:       crate(%{pkgname}/experimental-trace-batch-span-processor-with-async-runtime) = %{version}

%description -n %{name}+experimental-trace-batch-span-processor-with-async-runtime
This metapackage enables feature "experimental_trace_batch_span_processor_with_async_runtime" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-1/std) >= 1.1.0
Provides:       crate(%{pkgname}/http) = %{version}

%description -n %{name}+http
This metapackage enables feature "http" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+internal-logs
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "internal-logs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/internal-logs) >= 0.31.0
Provides:       crate(%{pkgname}/internal-logs) = %{version}

%description -n %{name}+internal-logs
This metapackage enables feature "internal-logs" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+jaeger-remote-sampler
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "jaeger_remote_sampler"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/experimental-async-runtime) = %{version}
Requires:       crate(%{pkgname}/http) = %{version}
Requires:       crate(%{pkgname}/opentelemetry-http) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-json) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(%{pkgname}/url) = %{version}
Provides:       crate(%{pkgname}/jaeger-remote-sampler) = %{version}

%description -n %{name}+jaeger-remote-sampler
This metapackage enables feature "jaeger_remote_sampler" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+logs
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "logs" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/logs) >= 0.31.0
Provides:       crate(%{pkgname}/experimental-logs-concurrent-log-processor) = %{version}
Provides:       crate(%{pkgname}/logs) = %{version}

%description -n %{name}+logs
This metapackage enables feature "logs" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "experimental_logs_concurrent_log_processor" feature.

%package     -n %{name}+metrics
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "metrics" and 3 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-0.31/metrics) >= 0.31.0
Provides:       crate(%{pkgname}/experimental-metrics-custom-reader) = %{version}
Provides:       crate(%{pkgname}/experimental-metrics-disable-name-validation) = %{version}
Provides:       crate(%{pkgname}/metrics) = %{version}
Provides:       crate(%{pkgname}/spec-unstable-metrics-views) = %{version}

%description -n %{name}+metrics
This metapackage enables feature "metrics" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "experimental_metrics_custom_reader", "experimental_metrics_disable_name_validation", and "spec_unstable_metrics_views" features.

%package     -n %{name}+opentelemetry-http
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "opentelemetry-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(opentelemetry-http-0.31) >= 0.31.0
Provides:       crate(%{pkgname}/opentelemetry-http) = %{version}

%description -n %{name}+opentelemetry-http
This metapackage enables feature "opentelemetry-http" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+percent-encoding
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "percent-encoding"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(percent-encoding-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/percent-encoding) = %{version}

%description -n %{name}+percent-encoding
This metapackage enables feature "percent-encoding" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rand
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "rand"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-0.9/os-rng) >= 0.9.0
Requires:       crate(rand-0.9/small-rng) >= 0.9.0
Requires:       crate(rand-0.9/std) >= 0.9.0
Requires:       crate(rand-0.9/std-rng) >= 0.9.0
Requires:       crate(rand-0.9/thread-rng) >= 0.9.0
Provides:       crate(%{pkgname}/rand) = %{version}

%description -n %{name}+rand
This metapackage enables feature "rand" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "rt-tokio" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/experimental-async-runtime) = %{version}
Requires:       crate(%{pkgname}/tokio-stream) = %{version}
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/rt-tokio) = %{version}
Provides:       crate(%{pkgname}/rt-tokio-current-thread) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "rt-tokio-current-thread" feature.

%package     -n %{name}+serde
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-1/rc) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-json
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "serde_json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+spec-unstable-logs-enabled
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "spec_unstable_logs_enabled"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(opentelemetry-0.31/spec-unstable-logs-enabled) >= 0.31.0
Provides:       crate(%{pkgname}/spec-unstable-logs-enabled) = %{version}

%description -n %{name}+spec-unstable-logs-enabled
This metapackage enables feature "spec_unstable_logs_enabled" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+testing
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "testing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/logs) = %{version}
Requires:       crate(%{pkgname}/metrics) = %{version}
Requires:       crate(%{pkgname}/rt-tokio) = %{version}
Requires:       crate(%{pkgname}/rt-tokio-current-thread) = %{version}
Requires:       crate(%{pkgname}/trace) = %{version}
Requires:       crate(opentelemetry-0.31/testing) >= 0.31.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/rt-multi-thread) >= 1.0.0
Provides:       crate(%{pkgname}/testing) = %{version}

%description -n %{name}+testing
This metapackage enables feature "testing" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1) >= 1.0.0
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio-stream
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "tokio-stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-stream-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/tokio-stream) = %{version}

%description -n %{name}+tokio-stream
This metapackage enables feature "tokio-stream" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+trace
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "trace"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/percent-encoding) = %{version}
Requires:       crate(%{pkgname}/rand) = %{version}
Requires:       crate(opentelemetry-0.31/trace) >= 0.31.0
Provides:       crate(%{pkgname}/trace) = %{version}

%description -n %{name}+trace
This metapackage enables feature "trace" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+url
Summary:        SDK for the OpenTelemetry metrics collection and distributed tracing framework - feature "url"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(url-2) >= 2.5.0
Provides:       crate(%{pkgname}/url) = %{version}

%description -n %{name}+url
This metapackage enables feature "url" for the Rust opentelemetry_sdk crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
