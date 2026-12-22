# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-types
%global full_version 1.9.0
%global pkgname aws-smithy-types-1

Name:           rust-aws-smithy-types-1
Version:        1.9.0
Release:        %autorelease
Summary:        Rust crate "aws-smithy-types"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:55752025c39c0e094962fd73f1c57014b191f678612e517f219468e575af9822
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(base64-simd-0.8/default) >= 0.8.0
Requires:       crate(bytes-1/default) >= 1.11.1
Requires:       crate(bytes-utils-0.1/default) >= 0.1.0
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(itoa-1/default) >= 1.0.17
Requires:       crate(num-integer-0.1/default) >= 0.1.46
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(ryu-1/default) >= 1.0.22
Requires:       crate(serde-1/default) >= 1.0.228
Requires:       crate(serde-1/derive) >= 1.0.228
Requires:       crate(time-0.3/default) >= 0.3.4
Requires:       crate(time-0.3/parsing) >= 0.3.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/byte-stream-poll-next) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/serde-deserialize) = %{version}
Provides:       crate(%{pkgname}/serde-serialize) = %{version}
Provides:       crate(%{pkgname}/test-util) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-types"

%package     -n %{name}+http-body-0-4-x
Summary:        Types for smithy-rs codegen - feature "http-body-0-4-x"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-0.2/default) >= 0.2.12
Requires:       crate(http-body-0.4/default) >= 0.4.6
Provides:       crate(%{pkgname}/http-body-0-4-x) = %{version}

%description -n %{name}+http-body-0-4-x
This metapackage enables feature "http-body-0-4-x" for the Rust aws-smithy-types crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http-body-1-x
Summary:        Types for smithy-rs codegen - feature "http-body-1-x"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(http-body-1/default) >= 1.0.1
Requires:       crate(http-body-util-0.1/default) >= 0.1.3
Provides:       crate(%{pkgname}/http-body-1-x) = %{version}

%description -n %{name}+http-body-1-x
This metapackage enables feature "http-body-1-x" for the Rust aws-smithy-types crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+hyper-0-14-x
Summary:        Types for smithy-rs codegen - feature "hyper-0-14-x"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(hyper-0.14/default) >= 0.14.26
Provides:       crate(%{pkgname}/hyper-0-14-x) = %{version}

%description -n %{name}+hyper-0-14-x
This metapackage enables feature "hyper-0-14-x" for the Rust aws-smithy-types crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rt-tokio
Summary:        Types for smithy-rs codegen - feature "rt-tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/http-body-1-x) = %{version}
Requires:       crate(futures-core-0.3/default) >= 0.3.31
Requires:       crate(tokio-1/default) >= 1.49.0
Requires:       crate(tokio-1/fs) >= 1.49.0
Requires:       crate(tokio-1/io-util) >= 1.49.0
Requires:       crate(tokio-1/rt) >= 1.49.0
Requires:       crate(tokio-util-0.7/default) >= 0.7.18
Requires:       crate(tokio-util-0.7/io) >= 0.7.18
Provides:       crate(%{pkgname}/rt-tokio) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust aws-smithy-types crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
