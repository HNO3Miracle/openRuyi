# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name spiffe
%global full_version 0.18.0
%global pkgname spiffe-0.18

Name:           rust-spiffe-0.18
Version:        0.18.0
Release:        %autorelease
Summary:        Rust crate "spiffe"
License:        Apache-2.0
URL:            https://github.com/maxlambrecht/rust-spiffe
#!RemoteAsset:  sha256:539d8f20779006e7e078d8ac7f30a7d7d77fdbbf1f343e1d4416c22772850fbf
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(thiserror-2/default) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "spiffe"

%package     -n %{name}+broker-api
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "broker-api"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prost-0.14/default) >= 0.14.0
Requires:       crate(prost-types-0.14/default) >= 0.14.0
Requires:       crate(tonic-0.14/codegen) >= 0.14.0
Requires:       crate(tonic-0.14/transport) >= 0.14.0
Requires:       crate(tonic-prost-0.14/default) >= 0.14.0
Provides:       crate(%{pkgname}/broker-api) = %{version}

%description -n %{name}+broker-api
This metapackage enables feature "broker-api" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+jwt
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "jwt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(base64ct-1/alloc) >= 1.8.0
Requires:       crate(base64ct-1/default) >= 1.8.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(time-0.3/default) >= 0.3.47
Requires:       crate(zeroize-1/default) >= 1.0.0
Requires:       crate(zeroize-1/zeroize-derive) >= 1.0.0
Provides:       crate(%{pkgname}/jwt) = %{version}

%description -n %{name}+jwt
This metapackage enables feature "jwt" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+jwt-verify-aws-lc-rs
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "jwt-verify-aws-lc-rs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/jwt) = %{version}
Requires:       crate(jsonwebtoken-11) >= 11.0.0
Requires:       crate(jsonwebtoken-11/aws-lc-rs) >= 11.0.0
Provides:       crate(%{pkgname}/jwt-verify-aws-lc-rs) = %{version}

%description -n %{name}+jwt-verify-aws-lc-rs
This metapackage enables feature "jwt-verify-aws-lc-rs" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+jwt-verify-rust-crypto
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "jwt-verify-rust-crypto"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/jwt) = %{version}
Requires:       crate(jsonwebtoken-11) >= 11.0.0
Requires:       crate(jsonwebtoken-11/rust-crypto) >= 11.0.0
Provides:       crate(%{pkgname}/jwt-verify-rust-crypto) = %{version}

%description -n %{name}+jwt-verify-rust-crypto
This metapackage enables feature "jwt-verify-rust-crypto" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+logging
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "logging"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(log-0.4/default) >= 0.4.0
Provides:       crate(%{pkgname}/logging) = %{version}

%description -n %{name}+logging
This metapackage enables feature "logging" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/logging) = %{version}
Requires:       crate(tracing-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "transport"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(url-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/transport) = %{version}

%description -n %{name}+transport
This metapackage enables feature "transport" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+transport-grpc
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "transport-grpc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/transport) = %{version}
Requires:       crate(hyper-util-0.1/default) >= 0.1.0
Requires:       crate(hyper-util-0.1/tokio) >= 0.1.0
Requires:       crate(tokio-1/net) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Requires:       crate(tonic-0.14/codegen) >= 0.14.0
Requires:       crate(tonic-0.14/transport) >= 0.14.0
Requires:       crate(tower-0.5/default) >= 0.5.0
Requires:       crate(tower-0.5/util) >= 0.5.0
Provides:       crate(%{pkgname}/transport-grpc) = %{version}

%description -n %{name}+transport-grpc
This metapackage enables feature "transport-grpc" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+workload-api
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "workload-api"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/workload-api-jwt) = %{version}
Requires:       crate(%{pkgname}/workload-api-x509) = %{version}
Provides:       crate(%{pkgname}/workload-api) = %{version}

%description -n %{name}+workload-api
This metapackage enables feature "workload-api" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+workload-api-core
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "workload-api-core"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/transport-grpc) = %{version}
Requires:       crate(arc-swap-1/default) >= 1.0.0
Requires:       crate(fastrand-2/default) >= 2.0.0
Requires:       crate(futures-0.3) >= 0.3.0
Requires:       crate(prost-0.14/default) >= 0.14.0
Requires:       crate(prost-types-0.14/default) >= 0.14.0
Requires:       crate(tokio-1/net) >= 1.0.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Requires:       crate(tokio-1/time) >= 1.0.0
Requires:       crate(tokio-util-0.7/default) >= 0.7.0
Requires:       crate(tonic-prost-0.14/default) >= 0.14.0
Provides:       crate(%{pkgname}/workload-api-core) = %{version}

%description -n %{name}+workload-api-core
This metapackage enables feature "workload-api-core" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+workload-api-jwt
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "workload-api-jwt" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/jwt) = %{version}
Requires:       crate(%{pkgname}/workload-api-core) = %{version}
Provides:       crate(%{pkgname}/jwt-source) = %{version}
Provides:       crate(%{pkgname}/workload-api-jwt) = %{version}

%description -n %{name}+workload-api-jwt
This metapackage enables feature "workload-api-jwt" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "jwt-source" feature.

%package     -n %{name}+workload-api-x509
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "workload-api-x509" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/workload-api-core) = %{version}
Requires:       crate(%{pkgname}/x509) = %{version}
Provides:       crate(%{pkgname}/workload-api-x509) = %{version}
Provides:       crate(%{pkgname}/x509-source) = %{version}

%description -n %{name}+workload-api-x509
This metapackage enables feature "workload-api-x509" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "x509-source" feature.

%package     -n %{name}+x509
Summary:        Core SPIFFE identity types, Workload API sources, and experimental Broker API bindings - feature "x509"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pkcs8-0.11/default) >= 0.11.0
Requires:       crate(x509-parser-0.18/default) >= 0.18.0
Requires:       crate(zeroize-1/default) >= 1.0.0
Requires:       crate(zeroize-1/zeroize-derive) >= 1.0.0
Provides:       crate(%{pkgname}/x509) = %{version}

%description -n %{name}+x509
This metapackage enables feature "x509" for the Rust spiffe crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
