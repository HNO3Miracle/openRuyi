# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-sigv4
%global full_version 1.3.8
%global pkgname aws-sigv4-1

Name:           rust-aws-sigv4-1
Version:        1.3.8
Release:        %autorelease
Summary:        Rust crate "aws-sigv4"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:efa49f3c607b92daae0c078d48a4571f599f966dce3caee5f1ea55c4d9073f99
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-credential-types-1/default) >= 1.2.11
Requires:       crate(aws-smithy-http-0.63/default) >= 0.63.3
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.3
Requires:       crate(aws-smithy-types-1/default) >= 1.4.3
Requires:       crate(bytes-1/default) >= 1.10.0
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(hmac-0.12/default) >= 0.12.0
Requires:       crate(sha2-0.10/default) >= 0.10.0
Requires:       crate(time-0.3/default) >= 0.3.5
Requires:       crate(tracing-0.1/default) >= 0.1.40

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "aws-sigv4"

%package     -n %{name}+default
Summary:        SigV4 signer for HTTP requests and Event Stream messages - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http1) = %{version}
Requires:       crate(%{pkgname}/sign-http) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust aws-sigv4 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http0-compat
Summary:        SigV4 signer for HTTP requests and Event Stream messages - feature "http0-compat"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-0.2/default) >= 0.2.12
Provides:       crate(%{pkgname}/http0-compat) = %{version}

%description -n %{name}+http0-compat
This metapackage enables feature "http0-compat" for the Rust aws-sigv4 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http1
Summary:        SigV4 signer for HTTP requests and Event Stream messages - feature "http1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-1/default) >= 1.3.1
Provides:       crate(%{pkgname}/http1) = %{version}

%description -n %{name}+http1
This metapackage enables feature "http1" for the Rust aws-sigv4 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sign-eventstream
Summary:        SigV4 signer for HTTP requests and Event Stream messages - feature "sign-eventstream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-eventstream-0.60/default) >= 0.60.18
Provides:       crate(%{pkgname}/sign-eventstream) = %{version}

%description -n %{name}+sign-eventstream
This metapackage enables feature "sign-eventstream" for the Rust aws-sigv4 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sign-http
Summary:        SigV4 signer for HTTP requests and Event Stream messages - feature "sign-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(form-urlencoded-1/default) >= 1.2.1
Requires:       crate(http-0.2/default) >= 0.2.12
Requires:       crate(percent-encoding-2/default) >= 2.3.1
Provides:       crate(%{pkgname}/sign-http) = %{version}

%description -n %{name}+sign-http
This metapackage enables feature "sign-http" for the Rust aws-sigv4 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sigv4a
Summary:        SigV4 signer for HTTP requests and Event Stream messages - feature "sigv4a"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(crypto-bigint-0.5/default) >= 0.5.4
Requires:       crate(p256-0.11/default) >= 0.11.0
Requires:       crate(p256-0.11/ecdsa) >= 0.11.0
Requires:       crate(ring-0.17/default) >= 0.17.5
Requires:       crate(subtle-2/default) >= 2.5.0
Requires:       crate(zeroize-1/default) >= 1.7.0
Provides:       crate(%{pkgname}/sigv4a) = %{version}

%description -n %{name}+sigv4a
This metapackage enables feature "sigv4a" for the Rust aws-sigv4 crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
