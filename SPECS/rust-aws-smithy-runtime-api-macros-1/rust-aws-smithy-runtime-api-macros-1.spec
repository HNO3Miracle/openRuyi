# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-runtime-api-macros
%global full_version 1.0.0
%global pkgname aws-smithy-runtime-api-macros-1

Name:           rust-aws-smithy-runtime-api-macros-1
Version:        1.0.0
Release:        %autorelease
Summary:        Rust crate "aws-smithy-runtime-api-macros"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:8d7396fd9500589e62e460e987ecb671bad374934e55ec3b5f498cc7a8a8a7b7
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.106
Requires:       crate(quote-1/default) >= 1.0.44
Requires:       crate(syn-2/default) >= 2.0.114
Requires:       crate(syn-2/full) >= 2.0.114

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-runtime-api-macros"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
