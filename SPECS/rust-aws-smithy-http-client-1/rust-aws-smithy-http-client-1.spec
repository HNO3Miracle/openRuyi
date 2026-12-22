# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-http-client
%global full_version 1.1.12
%global pkgname aws-smithy-http-client-1

Name:           rust-aws-smithy-http-client-1
Version:        1.1.12
Release:        %autorelease
Summary:        Rust crate "aws-smithy-http-client"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:6a2f165a7feee6f263028b899d0a181987f4fa7179a6411a32a439fba7c5f769
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-async-1/default) >= 1.2.14
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.6
Requires:       crate(aws-smithy-types-1/default) >= 1.4.6
Requires:       crate(h2-0.4) >= 0.4.11
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(tokio-1/default) >= 1.49.0
Requires:       crate(tracing-0.1/default) >= 0.1.44

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-http-client"

%package     -n %{name}+default-client
Summary:        HTTP client abstractions for generated smithy clients - feature "default-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/http-1x) >= 1.11.6
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.6
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(hyper-1/client) >= 1.6.0
Requires:       crate(hyper-1/default) >= 1.6.0
Requires:       crate(hyper-1/http1) >= 1.6.0
Requires:       crate(hyper-1/http2) >= 1.6.0
Requires:       crate(hyper-util-0.1/client-legacy) >= 0.1.16
Requires:       crate(hyper-util-0.1/client-proxy) >= 0.1.16
Requires:       crate(hyper-util-0.1/default) >= 0.1.16
Requires:       crate(hyper-util-0.1/http1) >= 0.1.16
Requires:       crate(hyper-util-0.1/http2) >= 0.1.16
Requires:       crate(rustls-native-certs-0.8/default) >= 0.8.1
Requires:       crate(rustls-pki-types-1/default) >= 1.12.0
Requires:       crate(rustls-pki-types-1/std) >= 1.12.0
Requires:       crate(tower-0.5/default) >= 0.5.2
Provides:       crate(%{pkgname}/default-client) = %{version}

%description -n %{name}+default-client
This metapackage enables feature "default-client" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+hyper-014
Summary:        HTTP client abstractions for generated smithy clients - feature "hyper-014"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/http-02x) >= 1.11.6
Requires:       crate(aws-smithy-types-1/http-body-0-4-x) >= 1.4.6
Requires:       crate(h2-0.3/default) >= 0.3.24
Requires:       crate(http-0.2/default) >= 0.2.12
Requires:       crate(http-body-0.4/default) >= 0.4.6
Requires:       crate(hyper-0.14/client) >= 0.14.26
Requires:       crate(hyper-0.14/http1) >= 0.14.26
Requires:       crate(hyper-0.14/http2) >= 0.14.26
Requires:       crate(hyper-0.14/stream) >= 0.14.26
Requires:       crate(hyper-0.14/tcp) >= 0.14.26
Provides:       crate(%{pkgname}/hyper-014) = %{version}

%description -n %{name}+hyper-014
This metapackage enables feature "hyper-014" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+legacy-rustls-ring
Summary:        HTTP client abstractions for generated smithy clients - feature "legacy-rustls-ring"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/hyper-014) = %{version}
Requires:       crate(hyper-rustls-0.24/acceptor) >= 0.24.2
Requires:       crate(hyper-rustls-0.24/http1) >= 0.24.2
Requires:       crate(hyper-rustls-0.24/http2) >= 0.24.2
Requires:       crate(hyper-rustls-0.24/logging) >= 0.24.2
Requires:       crate(hyper-rustls-0.24/tls12) >= 0.24.2
Requires:       crate(hyper-rustls-0.24/tokio-runtime) >= 0.24.2
Requires:       crate(rustls-0.21/default) >= 0.21.8
Requires:       crate(rustls-native-certs-0.8/default) >= 0.8.1
Provides:       crate(%{pkgname}/legacy-rustls-ring) = %{version}

%description -n %{name}+legacy-rustls-ring
This metapackage enables feature "legacy-rustls-ring" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+legacy-test-util
Summary:        HTTP client abstractions for generated smithy clients - feature "legacy-test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/test-util) = %{version}
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/http-02x) >= 1.11.6
Requires:       crate(aws-smithy-types-1/http-body-0-4-x) >= 1.4.6
Requires:       crate(http-0.2/default) >= 0.2.12
Provides:       crate(%{pkgname}/legacy-test-util) = %{version}

%description -n %{name}+legacy-test-util
This metapackage enables feature "legacy-test-util" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls-aws-lc
Summary:        HTTP client abstractions for generated smithy clients - feature "rustls-aws-lc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-client) = %{version}
Requires:       crate(hyper-rustls-0.27/http1) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/http2) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/native-tokio) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/tls12) >= 0.27.0
Requires:       crate(rustls-0.23) >= 0.23.31
Requires:       crate(rustls-0.23/aws-lc-rs) >= 0.23.31
Requires:       crate(rustls-0.23/prefer-post-quantum) >= 0.23.31
Requires:       crate(tokio-rustls-0.26) >= 0.26.2
Provides:       crate(%{pkgname}/rustls-aws-lc) = %{version}

%description -n %{name}+rustls-aws-lc
This metapackage enables feature "rustls-aws-lc" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls-aws-lc-fips
Summary:        HTTP client abstractions for generated smithy clients - feature "rustls-aws-lc-fips"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-client) = %{version}
Requires:       crate(hyper-rustls-0.27/http1) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/http2) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/native-tokio) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/tls12) >= 0.27.0
Requires:       crate(rustls-0.23) >= 0.23.31
Requires:       crate(rustls-0.23/fips) >= 0.23.31
Requires:       crate(rustls-0.23/prefer-post-quantum) >= 0.23.31
Requires:       crate(tokio-rustls-0.26) >= 0.26.2
Provides:       crate(%{pkgname}/rustls-aws-lc-fips) = %{version}

%description -n %{name}+rustls-aws-lc-fips
This metapackage enables feature "rustls-aws-lc-fips" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls-ring
Summary:        HTTP client abstractions for generated smithy clients - feature "rustls-ring"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-client) = %{version}
Requires:       crate(hyper-rustls-0.27/http1) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/http2) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/native-tokio) >= 0.27.0
Requires:       crate(hyper-rustls-0.27/tls12) >= 0.27.0
Requires:       crate(rustls-0.23) >= 0.23.31
Requires:       crate(rustls-0.23/ring) >= 0.23.31
Requires:       crate(tokio-rustls-0.26) >= 0.26.2
Provides:       crate(%{pkgname}/rustls-ring) = %{version}

%description -n %{name}+rustls-ring
This metapackage enables feature "rustls-ring" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+s2n-tls
Summary:        HTTP client abstractions for generated smithy clients - feature "s2n-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-client) = %{version}
Requires:       crate(s2n-tls-0.3/default) >= 0.3.33
Requires:       crate(s2n-tls-hyper-0.1/default) >= 0.1.0
Requires:       crate(s2n-tls-tokio-0.3/default) >= 0.3.33
Provides:       crate(%{pkgname}/s2n-tls) = %{version}

%description -n %{name}+s2n-tls
This metapackage enables feature "s2n-tls" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        HTTP client abstractions for generated smithy clients - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-protocol-test-0.63/default) >= 0.63.14
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/http-1x) >= 1.11.6
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.6
Requires:       crate(bytes-1/default) >= 1.11.1
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(http-body-1/default) >= 1.0.1
Requires:       crate(indexmap-2/default) >= 2.10.0
Requires:       crate(indexmap-2/serde) >= 2.10.0
Requires:       crate(serde-1/default) >= 1.0.228
Requires:       crate(serde-1/derive) >= 1.0.228
Requires:       crate(serde-json-1/default) >= 1.0.146
Requires:       crate(serde-json-1/preserve-order) >= 1.0.146
Requires:       crate(tokio-1/rt) >= 1.49.0
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wire-mock
Summary:        HTTP client abstractions for generated smithy clients - feature "wire-mock"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-client) = %{version}
Requires:       crate(%{pkgname}/test-util) = %{version}
Requires:       crate(http-body-util-0.1/default) >= 0.1.3
Requires:       crate(hyper-util-0.1/http1) >= 0.1.16
Requires:       crate(hyper-util-0.1/http2) >= 0.1.16
Requires:       crate(hyper-util-0.1/server) >= 0.1.16
Requires:       crate(hyper-util-0.1/server-auto) >= 0.1.16
Requires:       crate(hyper-util-0.1/server-graceful) >= 0.1.16
Requires:       crate(hyper-util-0.1/service) >= 0.1.16
Requires:       crate(tokio-1/macros) >= 1.49.0
Provides:       crate(%{pkgname}/wire-mock) = %{version}

%description -n %{name}+wire-mock
This metapackage enables feature "wire-mock" for the Rust aws-smithy-http-client crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
