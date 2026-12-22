# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name sentry
%global full_version 0.46.1
%global pkgname sentry-0.46

Name:           rust-sentry-0.46
Version:        0.46.1
Release:        %autorelease
Summary:        Rust crate "sentry"
License:        MIT
URL:            https://sentry.io/welcome/
#!RemoteAsset:  sha256:2f925d575b468e88b079faf590a8dd0c9c99e2ec29e9bab663ceb8b45056312f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(sentry-core-0.46/client) >= 0.46.1
Requires:       crate(sentry-core-0.46/default) >= 0.46.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "sentry"

%package     -n %{name}+backtrace
Summary:        Sentry (sentry.io) client for Rust - feature "backtrace"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/sentry-backtrace) = %{version}
Requires:       crate(sentry-tracing-0.46/backtrace) >= 0.46.1
Provides:       crate(%{pkgname}/backtrace) = %{version}

%description -n %{name}+backtrace
This metapackage enables feature "backtrace" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+curl
Summary:        Sentry (sentry.io) client for Rust - feature "curl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/httpdate) = %{version}
Requires:       crate(curl-0.4/default) >= 0.4.25
Provides:       crate(%{pkgname}/curl) = %{version}

%description -n %{name}+curl
This metapackage enables feature "curl" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Sentry (sentry.io) client for Rust - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/backtrace) = %{version}
Requires:       crate(%{pkgname}/contexts) = %{version}
Requires:       crate(%{pkgname}/debug-images) = %{version}
Requires:       crate(%{pkgname}/panic) = %{version}
Requires:       crate(%{pkgname}/release-health) = %{version}
Requires:       crate(%{pkgname}/transport) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+embedded-svc-http
Summary:        Sentry (sentry.io) client for Rust - feature "embedded-svc-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(embedded-svc-0.28/default) >= 0.28.1
Requires:       crate(esp-idf-svc-0.51/default) >= 0.51.0
Provides:       crate(%{pkgname}/embedded-svc-http) = %{version}

%description -n %{name}+embedded-svc-http
This metapackage enables feature "embedded-svc-http" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+httpdate
Summary:        Sentry (sentry.io) client for Rust - feature "httpdate"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(httpdate-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/httpdate) = %{version}

%description -n %{name}+httpdate
This metapackage enables feature "httpdate" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+logs
Summary:        Sentry (sentry.io) client for Rust - feature "logs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-core-0.46/client) >= 0.46.1
Requires:       crate(sentry-core-0.46/logs) >= 0.46.1
Requires:       crate(sentry-log-0.46/logs) >= 0.46.1
Requires:       crate(sentry-tracing-0.46/logs) >= 0.46.1
Provides:       crate(%{pkgname}/logs) = %{version}

%description -n %{name}+logs
This metapackage enables feature "logs" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+native-tls
Summary:        Sentry (sentry.io) client for Rust - feature "native-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(native-tls-0.2/default) >= 0.2.8
Requires:       crate(reqwest-0.12/blocking) >= 0.12.25
Requires:       crate(reqwest-0.12/default-tls) >= 0.12.25
Requires:       crate(reqwest-0.12/json) >= 0.12.25
Requires:       crate(ureq-3/native-tls) >= 3.0.11
Provides:       crate(%{pkgname}/native-tls) = %{version}

%description -n %{name}+native-tls
This metapackage enables feature "native-tls" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+release-health
Summary:        Sentry (sentry.io) client for Rust - feature "release-health"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-actix-0.46/release-health) >= 0.46.1
Requires:       crate(sentry-core-0.46/client) >= 0.46.1
Requires:       crate(sentry-core-0.46/release-health) >= 0.46.1
Provides:       crate(%{pkgname}/release-health) = %{version}

%description -n %{name}+release-health
This metapackage enables feature "release-health" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        Sentry (sentry.io) client for Rust - feature "reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/httpdate) = %{version}
Requires:       crate(%{pkgname}/tokio) = %{version}
Requires:       crate(reqwest-0.12/blocking) >= 0.12.25
Requires:       crate(reqwest-0.12/json) >= 0.12.25
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls
Summary:        Sentry (sentry.io) client for Rust - feature "rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.12/blocking) >= 0.12.25
Requires:       crate(reqwest-0.12/json) >= 0.12.25
Requires:       crate(reqwest-0.12/rustls-tls) >= 0.12.25
Requires:       crate(rustls-0.23) >= 0.23.18
Requires:       crate(ureq-3/rustls) >= 3.0.11
Provides:       crate(%{pkgname}/rustls) = %{version}

%description -n %{name}+rustls
This metapackage enables feature "rustls" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sentry-actix
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-actix" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-actix-0.46) >= 0.46.1
Provides:       crate(%{pkgname}/actix) = %{version}
Provides:       crate(%{pkgname}/sentry-actix) = %{version}

%description -n %{name}+sentry-actix
This metapackage enables feature "sentry-actix" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "actix" feature.

%package     -n %{name}+sentry-anyhow
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-anyhow" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-anyhow-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/anyhow) = %{version}
Provides:       crate(%{pkgname}/sentry-anyhow) = %{version}

%description -n %{name}+sentry-anyhow
This metapackage enables feature "sentry-anyhow" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "anyhow" feature.

%package     -n %{name}+sentry-backtrace
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-backtrace"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-backtrace-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/sentry-backtrace) = %{version}

%description -n %{name}+sentry-backtrace
This metapackage enables feature "sentry-backtrace" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sentry-contexts
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-contexts" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-contexts-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/contexts) = %{version}
Provides:       crate(%{pkgname}/sentry-contexts) = %{version}

%description -n %{name}+sentry-contexts
This metapackage enables feature "sentry-contexts" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "contexts" feature.

%package     -n %{name}+sentry-debug-images
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-debug-images" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-debug-images-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/debug-images) = %{version}
Provides:       crate(%{pkgname}/sentry-debug-images) = %{version}

%description -n %{name}+sentry-debug-images
This metapackage enables feature "sentry-debug-images" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "debug-images" feature.

%package     -n %{name}+sentry-log
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-log" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-log-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/log) = %{version}
Provides:       crate(%{pkgname}/sentry-log) = %{version}

%description -n %{name}+sentry-log
This metapackage enables feature "sentry-log" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "log" feature.

%package     -n %{name}+sentry-opentelemetry
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-opentelemetry" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-opentelemetry-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/opentelemetry) = %{version}
Provides:       crate(%{pkgname}/sentry-opentelemetry) = %{version}

%description -n %{name}+sentry-opentelemetry
This metapackage enables feature "sentry-opentelemetry" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "opentelemetry" feature.

%package     -n %{name}+sentry-panic
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-panic" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-panic-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/panic) = %{version}
Provides:       crate(%{pkgname}/sentry-panic) = %{version}

%description -n %{name}+sentry-panic
This metapackage enables feature "sentry-panic" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "panic" feature.

%package     -n %{name}+sentry-slog
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-slog" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-slog-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/sentry-slog) = %{version}
Provides:       crate(%{pkgname}/slog) = %{version}

%description -n %{name}+sentry-slog
This metapackage enables feature "sentry-slog" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "slog" feature.

%package     -n %{name}+sentry-tower
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-tower" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-tower-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/sentry-tower) = %{version}
Provides:       crate(%{pkgname}/tower) = %{version}

%description -n %{name}+sentry-tower
This metapackage enables feature "sentry-tower" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "tower" feature.

%package     -n %{name}+sentry-tracing
Summary:        Sentry (sentry.io) client for Rust - feature "sentry-tracing" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-tracing-0.46/default) >= 0.46.1
Provides:       crate(%{pkgname}/sentry-tracing) = %{version}
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+sentry-tracing
This metapackage enables feature "sentry-tracing" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "tracing" feature.

%package     -n %{name}+serde-json
Summary:        Sentry (sentry.io) client for Rust - feature "serde_json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.48
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test
Summary:        Sentry (sentry.io) client for Rust - feature "test"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sentry-core-0.46/client) >= 0.46.1
Requires:       crate(sentry-core-0.46/test) >= 0.46.1
Provides:       crate(%{pkgname}/test) = %{version}

%description -n %{name}+test
This metapackage enables feature "test" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tokio
Summary:        Sentry (sentry.io) client for Rust - feature "tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.44.0
Requires:       crate(tokio-1/rt) >= 1.44.0
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tower-axum-matched-path
Summary:        Sentry (sentry.io) client for Rust - feature "tower-axum-matched-path"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tower-http) = %{version}
Requires:       crate(sentry-tower-0.46/axum-matched-path) >= 0.46.1
Provides:       crate(%{pkgname}/tower-axum-matched-path) = %{version}

%description -n %{name}+tower-axum-matched-path
This metapackage enables feature "tower-axum-matched-path" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tower-http
Summary:        Sentry (sentry.io) client for Rust - feature "tower-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tower) = %{version}
Requires:       crate(sentry-tower-0.46/http) >= 0.46.1
Provides:       crate(%{pkgname}/tower-http) = %{version}

%description -n %{name}+tower-http
This metapackage enables feature "tower-http" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport
Summary:        Sentry (sentry.io) client for Rust - feature "transport"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/native-tls) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Provides:       crate(%{pkgname}/transport) = %{version}

%description -n %{name}+transport
This metapackage enables feature "transport" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ureq
Summary:        Sentry (sentry.io) client for Rust - feature "ureq"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/httpdate) = %{version}
Requires:       crate(ureq-3) >= 3.0.11
Provides:       crate(%{pkgname}/ureq) = %{version}

%description -n %{name}+ureq
This metapackage enables feature "ureq" for the Rust sentry crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
