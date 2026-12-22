# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rmcp
%global full_version 3.14.0
%global pkgname rmcp-3

Name:           rust-rmcp-3
Version:        3.14.0
Release:        %autorelease
Summary:        Rust crate "rmcp"
License:        Apache-2.0
URL:            https://github.com/modelcontextprotocol/rust-sdk
#!RemoteAsset:  sha256:a06d302d2b11ffd3eba944bad952c2acf98cc0b94bbe4f892fec3400bacd109b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(futures-0.3/default) >= 0.3.0
Requires:       crate(indexmap-2/default) >= 2.0.0
Requires:       crate(indexmap-2/serde) >= 2.0.0
Requires:       crate(jiff-1/std) >= 1.0.0
Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(percent-encoding-2/alloc) >= 2.0.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-1/rc) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(sha2-0.11/default) >= 0.11.0
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Requires:       crate(tokio-util-0.7/default) >= 0.7.12
Requires:       crate(tracing-0.1/default) >= 0.1.0
Requires:       crate(unicode-general-category-1/default) >= 1.0.0
Requires:       crate(unicode-normalization-0.1) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "rmcp"

%package     -n %{name}+auth
Summary:        Rust SDK for Model Context Protocol - feature "auth"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(async-trait-0.1/default) >= 0.1.89
Requires:       crate(oauth2-5) >= 5.0.0
Requires:       crate(url-2/default) >= 2.4.0
Provides:       crate(%{pkgname}/auth) = %{version}

%description -n %{name}+auth
This metapackage enables feature "auth" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+auth-client-credentials-jwt
Summary:        Rust SDK for Model Context Protocol - feature "auth-client-credentials-jwt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/auth) = %{version}
Requires:       crate(%{pkgname}/uuid) = %{version}
Requires:       crate(jsonwebtoken-12/aws-lc-rs) >= 12.0.0
Requires:       crate(jsonwebtoken-12/default) >= 12.0.0
Provides:       crate(%{pkgname}/auth-client-credentials-jwt) = %{version}

%description -n %{name}+auth-client-credentials-jwt
This metapackage enables feature "auth-client-credentials-jwt" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+auth-enterprise-managed
Summary:        Rust SDK for Model Context Protocol - feature "auth-enterprise-managed"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/auth) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Provides:       crate(%{pkgname}/auth-enterprise-managed) = %{version}

%description -n %{name}+auth-enterprise-managed
This metapackage enables feature "auth-enterprise-managed" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+base64
Summary:        Rust SDK for Model Context Protocol - feature "base64"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(base64-0.23/default) >= 0.23.0
Provides:       crate(%{pkgname}/base64) = %{version}

%description -n %{name}+base64
This metapackage enables feature "base64" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+chrono
Summary:        Rust SDK for Model Context Protocol - feature "chrono"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(chrono-0.4/alloc) >= 0.4.38
Requires:       crate(schemars-1/chrono04) >= 1.0.0
Provides:       crate(%{pkgname}/chrono) = %{version}

%description -n %{name}+chrono
This metapackage enables feature "chrono" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+client
Summary:        Rust SDK for Model Context Protocol - feature "client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-path-to-error-0.1/default) >= 0.1.0
Requires:       crate(tokio-stream-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/client) = %{version}

%description -n %{name}+client
This metapackage enables feature "client" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+client-side-sse
Summary:        Rust SDK for Model Context Protocol - feature "client-side-sse"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(sse-stream-0.2/default) >= 0.2.4
Provides:       crate(%{pkgname}/client-side-sse) = %{version}

%description -n %{name}+client-side-sse
This metapackage enables feature "client-side-sse" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Rust SDK for Model Context Protocol - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Requires:       crate(%{pkgname}/chrono) = %{version}
Requires:       crate(%{pkgname}/macros) = %{version}
Requires:       crate(%{pkgname}/server) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+elicitation
Summary:        Rust SDK for Model Context Protocol - feature "elicitation"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(url-2/default) >= 2.4.0
Provides:       crate(%{pkgname}/elicitation) = %{version}

%description -n %{name}+elicitation
This metapackage enables feature "elicitation" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+local
Summary:        Rust SDK for Model Context Protocol - feature "local"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rmcp-macros-3/local) >= 3.14.0
Provides:       crate(%{pkgname}/local) = %{version}

%description -n %{name}+local
This metapackage enables feature "local" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+macros
Summary:        Rust SDK for Model Context Protocol - feature "macros"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pastey-0.2/default) >= 0.2.0
Requires:       crate(rmcp-macros-3/default) >= 3.14.0
Provides:       crate(%{pkgname}/macros) = %{version}

%description -n %{name}+macros
This metapackage enables feature "macros" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+request-state
Summary:        Rust SDK for Model Context Protocol - feature "request-state"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Requires:       crate(hmac-0.13/default) >= 0.13.0
Requires:       crate(zeroize-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/request-state) = %{version}

%description -n %{name}+request-state
This metapackage enables feature "request-state" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        Rust SDK for Model Context Protocol - feature "reqwest" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.13/json) >= 0.13.2
Requires:       crate(reqwest-0.13/rustls) >= 0.13.2
Requires:       crate(reqwest-0.13/stream) >= 0.13.2
# Also covers the internal "__reqwest" feature, which maps to the same name.
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-native-tls
Summary:        Rust SDK for Model Context Protocol - feature "reqwest-native-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(reqwest-0.13/json) >= 0.13.2
Requires:       crate(reqwest-0.13/native-tls) >= 0.13.2
Requires:       crate(reqwest-0.13/stream) >= 0.13.2
Provides:       crate(%{pkgname}/reqwest-native-tls) = %{version}

%description -n %{name}+reqwest-native-tls
This metapackage enables feature "reqwest-native-tls" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest-tls-no-provider
Summary:        Rust SDK for Model Context Protocol - feature "reqwest-tls-no-provider"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(reqwest-0.13/json) >= 0.13.2
Requires:       crate(reqwest-0.13/rustls-no-provider) >= 0.13.2
Requires:       crate(reqwest-0.13/stream) >= 0.13.2
Provides:       crate(%{pkgname}/reqwest-tls-no-provider) = %{version}

%description -n %{name}+reqwest-tls-no-provider
This metapackage enables feature "reqwest-tls-no-provider" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+schemars
Summary:        Rust SDK for Model Context Protocol - feature "schemars"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(schemars-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/schemars) = %{version}

%description -n %{name}+schemars
This metapackage enables feature "schemars" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+server
Summary:        Rust SDK for Model Context Protocol - feature "server"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/schemars) = %{version}
Requires:       crate(%{pkgname}/transport-async-rw) = %{version}
Requires:       crate(%{pkgname}/uuid) = %{version}
Requires:       crate(pastey-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/server) = %{version}

%description -n %{name}+server
This metapackage enables feature "server" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+server-side-http
Summary:        Rust SDK for Model Context Protocol - feature "server-side-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Requires:       crate(%{pkgname}/tower) = %{version}
Requires:       crate(%{pkgname}/uuid) = %{version}
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(http-body-1/default) >= 1.0.0
Requires:       crate(http-body-util-0.1/default) >= 0.1.0
Requires:       crate(rand-0.10/default) >= 0.10.0
Requires:       crate(sse-stream-0.2/default) >= 0.2.4
Requires:       crate(tokio-stream-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/server-side-http) = %{version}

%description -n %{name}+server-side-http
This metapackage enables feature "server-side-http" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+skills-fs
Summary:        Rust SDK for Model Context Protocol - feature "skills-fs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/base64) = %{version}
Requires:       crate(%{pkgname}/server) = %{version}
Requires:       crate(cap-fs-ext-4/default) >= 4.0.0
Requires:       crate(cap-std-4/default) >= 4.0.0
Requires:       crate(windows-sys-0.61/default) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.0
Requires:       crate(yaml-serde-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/skills-fs) = %{version}

%description -n %{name}+skills-fs
This metapackage enables feature "skills-fs" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tower
Summary:        Rust SDK for Model Context Protocol - feature "tower"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tower-service-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/tower) = %{version}

%description -n %{name}+tower
This metapackage enables feature "tower" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-async-rw
Summary:        Rust SDK for Model Context Protocol - feature "transport-async-rw"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/io-util) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Requires:       crate(tokio-util-0.7/codec) >= 0.7.12
Provides:       crate(%{pkgname}/transport-async-rw) = %{version}

%description -n %{name}+transport-async-rw
This metapackage enables feature "transport-async-rw" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-child-process
Summary:        Rust SDK for Model Context Protocol - feature "transport-child-process"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/client) = %{version}
Requires:       crate(%{pkgname}/transport-async-rw) = %{version}
Requires:       crate(process-wrap-11/default) >= 11.0.0
Requires:       crate(process-wrap-11/tokio1) >= 11.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/process) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/transport-child-process) = %{version}

%description -n %{name}+transport-child-process
This metapackage enables feature "transport-child-process" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-io
Summary:        Rust SDK for Model Context Protocol - feature "transport-io"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/transport-async-rw) = %{version}
Requires:       crate(tokio-1/io-std) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/net) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/transport-io) = %{version}

%description -n %{name}+transport-io
This metapackage enables feature "transport-io" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-streamable-http-client
Summary:        Rust SDK for Model Context Protocol - feature "transport-streamable-http-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/client) = %{version}
Requires:       crate(%{pkgname}/client-side-sse) = %{version}
Requires:       crate(%{pkgname}/transport-worker) = %{version}
Provides:       crate(%{pkgname}/transport-streamable-http-client) = %{version}

%description -n %{name}+transport-streamable-http-client
This metapackage enables feature "transport-streamable-http-client" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-streamable-http-client-reqwest
Summary:        Rust SDK for Model Context Protocol - feature "transport-streamable-http-client-reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(%{pkgname}/transport-streamable-http-client) = %{version}
Provides:       crate(%{pkgname}/transport-streamable-http-client-reqwest) = %{version}

%description -n %{name}+transport-streamable-http-client-reqwest
This metapackage enables feature "transport-streamable-http-client-reqwest" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-streamable-http-client-unix-socket
Summary:        Rust SDK for Model Context Protocol - feature "transport-streamable-http-client-unix-socket"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/transport-streamable-http-client) = %{version}
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(http-body-util-0.1/default) >= 0.1.0
Requires:       crate(hyper-1/client) >= 1.0.0
Requires:       crate(hyper-1/default) >= 1.0.0
Requires:       crate(hyper-1/http1) >= 1.0.0
Requires:       crate(hyper-util-0.1/default) >= 0.1.0
Requires:       crate(hyper-util-0.1/tokio) >= 0.1.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/net) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Provides:       crate(%{pkgname}/transport-streamable-http-client-unix-socket) = %{version}

%description -n %{name}+transport-streamable-http-client-unix-socket
This metapackage enables feature "transport-streamable-http-client-unix-socket" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-streamable-http-server
Summary:        Rust SDK for Model Context Protocol - feature "transport-streamable-http-server"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/server-side-http) = %{version}
Requires:       crate(%{pkgname}/transport-streamable-http-server-session) = %{version}
Requires:       crate(%{pkgname}/transport-worker) = %{version}
Provides:       crate(%{pkgname}/transport-streamable-http-server) = %{version}

%description -n %{name}+transport-streamable-http-server
This metapackage enables feature "transport-streamable-http-server" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-streamable-http-server-session
Summary:        Rust SDK for Model Context Protocol - feature "transport-streamable-http-server-session"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/server) = %{version}
Requires:       crate(%{pkgname}/transport-async-rw) = %{version}
Requires:       crate(%{pkgname}/transport-worker) = %{version}
Requires:       crate(%{pkgname}/uuid) = %{version}
Requires:       crate(async-trait-0.1/default) >= 0.1.89
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(http-body-1/default) >= 1.0.0
Requires:       crate(http-body-util-0.1/default) >= 0.1.0
Requires:       crate(sse-stream-0.2/default) >= 0.2.4
Requires:       crate(tokio-stream-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/transport-streamable-http-server-session) = %{version}

%description -n %{name}+transport-streamable-http-server-session
This metapackage enables feature "transport-streamable-http-server-session" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-worker
Summary:        Rust SDK for Model Context Protocol - feature "transport-worker"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-stream-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/transport-worker) = %{version}

%description -n %{name}+transport-worker
This metapackage enables feature "transport-worker" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+uuid
Summary:        Rust SDK for Model Context Protocol - feature "uuid"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(uuid-1/default) >= 1.0.0
Requires:       crate(uuid-1/v4) >= 1.0.0
Provides:       crate(%{pkgname}/uuid) = %{version}

%description -n %{name}+uuid
This metapackage enables feature "uuid" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+which-command
Summary:        Rust SDK for Model Context Protocol - feature "which-command"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/transport-child-process) = %{version}
Requires:       crate(which-8/default) >= 8.0.0
Provides:       crate(%{pkgname}/which-command) = %{version}

%description -n %{name}+which-command
This metapackage enables feature "which-command" for the Rust rmcp crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
