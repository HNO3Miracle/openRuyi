# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-runtime-api
%global full_version 1.12.3
%global pkgname aws-smithy-runtime-api-1

Name:           rust-aws-smithy-runtime-api-1
Version:        1.12.3
Release:        %autorelease
Summary:        Rust crate "aws-smithy-runtime-api"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:9db177daa6ba8afb9ee1aefcf548c907abcf52065e394ee11a92780057fe0e8c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-async-1/default) >= 1.2.14
Requires:       crate(aws-smithy-runtime-api-macros-1/default) >= 1.0.0
Requires:       crate(aws-smithy-types-1/default) >= 1.4.9
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.9
Requires:       crate(bytes-1/default) >= 1.11.1
Requires:       crate(http-0.2/default) >= 0.2.12
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(tokio-1/default) >= 1.49.0
Requires:       crate(tokio-1/sync) >= 1.49.0
Requires:       crate(tracing-0.1/default) >= 0.1.44

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/client) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/http-02x) = %{version}
Provides:       crate(%{pkgname}/http-1x) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-runtime-api"

%package     -n %{name}+http-auth
Summary:        Smithy runtime types - feature "http-auth"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zeroize-1/default) >= 1.7.0
Provides:       crate(%{pkgname}/http-auth) = %{version}

%description -n %{name}+http-auth
This metapackage enables feature "http-auth" for the Rust aws-smithy-runtime-api crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        Smithy runtime types - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http-1x) = %{version}
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.9
Requires:       crate(aws-smithy-types-1/test-util) >= 1.4.9
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-smithy-runtime-api crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
