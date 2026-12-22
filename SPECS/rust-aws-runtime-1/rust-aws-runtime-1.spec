# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-runtime
%global full_version 1.6.0
%global pkgname aws-runtime-1

Name:           rust-aws-runtime-1
Version:        1.6.0
Release:        %autorelease
Summary:        Rust crate "aws-runtime"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:c635c2dc792cb4a11ce1a4f392a925340d1bdf499289b5ec1ec6810954eb43f5
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-credential-types-1/default) >= 1.2.11
Requires:       crate(aws-sigv4-1/default) >= 1.3.8
Requires:       crate(aws-sigv4-1/http0-compat) >= 1.3.8
Requires:       crate(aws-smithy-async-1/default) >= 1.2.11
Requires:       crate(aws-smithy-http-0.63/default) >= 0.63.3
Requires:       crate(aws-smithy-runtime-1/client) >= 1.10.0
Requires:       crate(aws-smithy-runtime-1/default) >= 1.10.0
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.3
Requires:       crate(aws-smithy-runtime-api-1/http-1x) >= 1.11.3
Requires:       crate(aws-smithy-types-1/default) >= 1.4.3
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.3
Requires:       crate(aws-types-1/default) >= 1.3.11
Requires:       crate(bytes-1/default) >= 1.10.0
Requires:       crate(fastrand-2/default) >= 2.3.0
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(http-body-1/default) >= 1.0.1
Requires:       crate(percent-encoding-2/default) >= 2.3.1
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(tracing-0.1/default) >= 0.1.40
Requires:       crate(uuid-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/http-1x) = %{version}

%description
This crate isn't intended to be used directly.
Source code for takopackized Rust crate "aws-runtime"

%package     -n %{name}+event-stream
Summary:        Runtime support code for the AWS SDK - feature "event-stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-sigv4-1/http0-compat) >= 1.3.8
Requires:       crate(aws-sigv4-1/sign-eventstream) >= 1.3.8
Requires:       crate(aws-smithy-eventstream-0.60/default) >= 0.60.18
Provides:       crate(%{pkgname}/event-stream) = %{version}

%description -n %{name}+event-stream
This crate isn't intended to be used directly.
This metapackage enables feature "event-stream" for the Rust aws-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http-02x
Summary:        Runtime support code for the AWS SDK - feature "http-02x"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-0.2/default) >= 0.2.12
Requires:       crate(http-body-0.4/default) >= 0.4.6
Provides:       crate(%{pkgname}/http-02x) = %{version}

%description -n %{name}+http-02x
This crate isn't intended to be used directly.
This metapackage enables feature "http-02x" for the Rust aws-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sigv4a
Summary:        Runtime support code for the AWS SDK - feature "sigv4a"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-sigv4-1/http0-compat) >= 1.3.8
Requires:       crate(aws-sigv4-1/sigv4a) >= 1.3.8
Provides:       crate(%{pkgname}/sigv4a) = %{version}

%description -n %{name}+sigv4a
This crate isn't intended to be used directly.
This metapackage enables feature "sigv4a" for the Rust aws-runtime crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        Runtime support code for the AWS SDK - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(regex-lite-0.1/default) >= 0.1.5
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This crate isn't intended to be used directly.
This metapackage enables feature "test-util" for the Rust aws-runtime crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
