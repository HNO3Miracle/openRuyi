# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-async
%global full_version 1.2.14
%global pkgname aws-smithy-async-1

Name:           rust-aws-smithy-async-1
Version:        1.2.14
Release:        %autorelease
Summary:        Rust crate "aws-smithy-async"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:2ffcaf626bdda484571968400c326a244598634dc75fd451325a54ad1a59acfc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(futures-util-0.3) >= 0.3.29
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(tokio-1/default) >= 1.49.0
Requires:       crate(tokio-1/sync) >= 1.49.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-async"

%package     -n %{name}+rt-tokio
Summary:        Async runtime agnostic abstractions for smithy-rs - feature "rt-tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/sync) >= 1.49.0
Requires:       crate(tokio-1/time) >= 1.49.0
Provides:       crate(%{pkgname}/rt-tokio) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust aws-smithy-async crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+test-util
Summary:        Async runtime agnostic abstractions for smithy-rs - feature "test-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rt-tokio) = %{version}
Requires:       crate(tokio-1/rt) >= 1.49.0
Requires:       crate(tokio-1/sync) >= 1.49.0
Provides:       crate(%{pkgname}/test-util) = %{version}

%description -n %{name}+test-util
This metapackage enables feature "test-util" for the Rust aws-smithy-async crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
