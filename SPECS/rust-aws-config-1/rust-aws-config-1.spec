# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-config
%global full_version 1.8.13
%global pkgname aws-config-1

Name:           rust-aws-config-1
Version:        1.8.13
Release:        %autorelease
Summary:        Rust crate "aws-config"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:c456581cb3c77fafcc8c67204a70680d40b61112d6da78c77bd31d945b65f1b5
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-credential-types-1/default) >= 1.2.11
Requires:       crate(aws-credential-types-1/test-util) >= 1.2.11
Requires:       crate(aws-runtime-1/default) >= 1.6.0
Requires:       crate(aws-sdk-sts-1) >= 1.97.0
Requires:       crate(aws-smithy-async-1/default) >= 1.2.11
Requires:       crate(aws-smithy-http-0.63/default) >= 0.63.3
Requires:       crate(aws-smithy-json-0.62/default) >= 0.62.3
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/default) >= 1.10.0
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.3
Requires:       crate(aws-smithy-types-1/default) >= 1.4.3
Requires:       crate(aws-types-1/default) >= 1.3.11
Requires:       crate(bytes-1/default) >= 1.1.0
Requires:       crate(fastrand-2/default) >= 2.3.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(time-0.3/default) >= 0.3.4
Requires:       crate(time-0.3/parsing) >= 0.3.4
Requires:       crate(tokio-1/default) >= 1.13.1
Requires:       crate(tokio-1/sync) >= 1.13.1
Requires:       crate(tracing-0.1/default) >= 0.1.0
Requires:       crate(url-2/default) >= 2.5.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/allow-compilation) = %{version}
Provides:       crate(%{pkgname}/behavior-version-latest) = %{version}

%description
Source code for takopackized Rust crate "aws-config"

%package     -n %{name}+client-hyper
Summary:        AWS SDK config and credential provider implementations - feature "client-hyper" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/default-https-client) >= 1.10.0
Provides:       crate(%{pkgname}/client-hyper) = %{version}
Provides:       crate(%{pkgname}/default-https-client) = %{version}
Provides:       crate(%{pkgname}/rustls) = %{version}

%description -n %{name}+client-hyper
This metapackage enables feature "client-hyper" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default-https-client", and "rustls" features.

%package     -n %{name}+credentials-login
Summary:        AWS SDK config and credential provider implementations - feature "credentials-login"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-sdk-signin-1) >= 1.4.0
Requires:       crate(base64-simd-0.8/default) >= 0.8.0
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(p256-0.13/arithmetic) >= 0.13.2
Requires:       crate(p256-0.13/default) >= 0.13.2
Requires:       crate(p256-0.13/pem) >= 0.13.2
Requires:       crate(rand-0.8/std) >= 0.8.5
Requires:       crate(rand-0.8/std-rng) >= 0.8.5
Requires:       crate(sha2-0.10/default) >= 0.10.9
Requires:       crate(uuid-1/default) >= 1.18.1
Requires:       crate(uuid-1/v4) >= 1.18.1
Requires:       crate(zeroize-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/credentials-login) = %{version}

%description -n %{name}+credentials-login
This metapackage enables feature "credentials-login" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+credentials-process
Summary:        AWS SDK config and credential provider implementations - feature "credentials-process"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/process) >= 1.13.1
Requires:       crate(tokio-1/sync) >= 1.13.1
Provides:       crate(%{pkgname}/credentials-process) = %{version}

%description -n %{name}+credentials-process
This metapackage enables feature "credentials-process" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        AWS SDK config and credential provider implementations - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/credentials-process) = %{version}
Requires:       crate(%{pkgname}/default-https-client) = %{version}
Requires:       crate(%{pkgname}/rt-tokio) = %{version}
Requires:       crate(%{pkgname}/sso) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio
Summary:        AWS SDK config and credential provider implementations - feature "rt-tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-async-1/rt-tokio) >= 1.2.11
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/rt-tokio) >= 1.10.0
Requires:       crate(tokio-1/rt) >= 1.13.1
Requires:       crate(tokio-1/sync) >= 1.13.1
Provides:       crate(%{pkgname}/rt-tokio) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sso
Summary:        AWS SDK config and credential provider implementations - feature "sso"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-sdk-sso-1) >= 1.93.0
Requires:       crate(aws-sdk-ssooidc-1) >= 1.95.0
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/http-auth) >= 1.11.3
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(ring-0.17/default) >= 0.17.5
Requires:       crate(zeroize-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/sso) = %{version}

%description -n %{name}+sso
This metapackage enables feature "sso" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        AWS SDK config and credential provider implementations - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-runtime-1/test-util) >= 1.6.0
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-config crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
