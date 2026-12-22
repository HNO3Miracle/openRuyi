# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-credential-types
%global full_version 1.2.11
%global pkgname aws-credential-types-1

Name:           rust-aws-credential-types-1
Version:        1.2.11
Release:        %autorelease
Summary:        Rust crate "aws-credential-types"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:3cd362783681b15d136480ad555a099e82ecd8e2d10a841e14dfd0078d67fee3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-async-1/default) >= 1.2.7
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.9.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.9.3
Requires:       crate(aws-smithy-runtime-api-1/http-auth) >= 1.9.3
Requires:       crate(aws-smithy-types-1/default) >= 1.3.5
Requires:       crate(zeroize-1/default) >= 1.7.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/hardcoded-credentials) = %{version}

%description
Source code for takopackized Rust crate "aws-credential-types"

%package     -n %{name}+test-util
Summary:        Types for AWS SDK credentials - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.9.3
Requires:       crate(aws-smithy-runtime-api-1/http-auth) >= 1.9.3
Requires:       crate(aws-smithy-runtime-api-1/test-util) >= 1.9.3
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-credential-types crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
