# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-sdk-sts
%global full_version 1.97.0
%global pkgname aws-sdk-sts-1

Name:           rust-aws-sdk-sts-1
Version:        1.97.0
Release:        %autorelease
Summary:        Rust crate "aws-sdk-sts"
License:        Apache-2.0
URL:            https://github.com/awslabs/aws-sdk-rust
#!RemoteAsset:  sha256:e6443ccadc777095d5ed13e21f5c364878c9f5bad4e35187a6cdbd863b0afcad
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-credential-types-1/default) >= 1.2.11
Requires:       crate(aws-runtime-1/default) >= 1.6.0
Requires:       crate(aws-smithy-async-1/default) >= 1.2.11
Requires:       crate(aws-smithy-http-0.63/default) >= 0.63.3
Requires:       crate(aws-smithy-json-0.62/default) >= 0.62.3
Requires:       crate(aws-smithy-observability-0.2/default) >= 0.2.4
Requires:       crate(aws-smithy-query-0.60/default) >= 0.60.13
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/default) >= 1.10.0
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/http-1x) >= 1.11.3
Requires:       crate(aws-smithy-types-1/default) >= 1.4.3
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.3
Requires:       crate(aws-smithy-xml-0.60/default) >= 0.60.13
Requires:       crate(aws-types-1/default) >= 1.3.11
Requires:       crate(fastrand-2/default) >= 2.0.0
Requires:       crate(http-0.2/default) >= 0.2.9
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(regex-lite-0.1/default) >= 0.1.5
Requires:       crate(tracing-0.1/default) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/behavior-version-latest) = %{version}
Provides:       crate(%{pkgname}/gated-tests) = %{version}

%description
Source code for takopackized Rust crate "aws-sdk-sts"

%package     -n %{name}+default
Summary:        AWS SDK for AWS Security Token Service - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-https-client) = %{version}
Requires:       crate(%{pkgname}/rt-tokio) = %{version}
Requires:       crate(%{pkgname}/rustls) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust aws-sdk-sts crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default-https-client
Summary:        AWS SDK for AWS Security Token Service - feature "default-https-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/default-https-client) >= 1.10.0
Provides:       crate(%{pkgname}/default-https-client) = %{version}

%description -n %{name}+default-https-client
This metapackage enables feature "default-https-client" for the Rust aws-sdk-sts crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio
Summary:        AWS SDK for AWS Security Token Service - feature "rt-tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-async-1/rt-tokio) >= 1.2.11
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.3
Requires:       crate(aws-smithy-types-1/rt-tokio) >= 1.4.3
Provides:       crate(%{pkgname}/rt-tokio) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust aws-sdk-sts crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rustls
Summary:        AWS SDK for AWS Security Token Service - feature "rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/tls-rustls) >= 1.10.0
Provides:       crate(%{pkgname}/rustls) = %{version}

%description -n %{name}+rustls
This metapackage enables feature "rustls" for the Rust aws-sdk-sts crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        AWS SDK for AWS Security Token Service - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-credential-types-1/test-util) >= 1.2.11
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/test-util) >= 1.10.0
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-sdk-sts crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
