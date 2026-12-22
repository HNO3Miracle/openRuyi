# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-types
%global full_version 1.3.11
%global pkgname aws-types-1

Name:           rust-aws-types-1
Version:        1.3.11
Release:        %autorelease
Summary:        Rust crate "aws-types"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:1d980627d2dd7bfc32a3c025685a033eeab8d365cc840c631ef59d1b8f428164
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-credential-types-1/default) >= 1.2.11
Requires:       crate(aws-smithy-async-1/default) >= 1.2.7
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.9.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.9.3
Requires:       crate(aws-smithy-types-1/default) >= 1.3.5
Requires:       crate(rustc-version-0.4) >= 0.4.0
Requires:       crate(tracing-0.1/default) >= 0.1.40

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-types"

%package     -n %{name}+aws-smithy-runtime
Summary:        Cross-service types for the AWS SDK - feature "aws-smithy-runtime"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-1/default) >= 1.9.5
Provides:       crate(%{pkgname}/aws-smithy-runtime) = %{version}

%description -n %{name}+aws-smithy-runtime
This metapackage enables feature "aws-smithy-runtime" for the Rust aws-types crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+examples
Summary:        Cross-service types for the AWS SDK - feature "examples"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-1/client) >= 1.9.5
Requires:       crate(aws-smithy-runtime-1/connector-hyper-0-14-x) >= 1.9.5
Requires:       crate(aws-smithy-runtime-1/tls-rustls) >= 1.9.5
Requires:       crate(hyper-rustls-0.24/http2) >= 0.24.2
Requires:       crate(hyper-rustls-0.24/webpki-roots) >= 0.24.2
Provides:       crate(%{pkgname}/examples) = %{version}

%description -n %{name}+examples
This metapackage enables feature "examples" for the Rust aws-types crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
