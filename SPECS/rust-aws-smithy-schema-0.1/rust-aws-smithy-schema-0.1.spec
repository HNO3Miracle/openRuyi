# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-schema
%global full_version 0.1.0
%global pkgname aws-smithy-schema-0.1

Name:           rust-aws-smithy-schema-0.1
Version:        0.1.0
Release:        %autorelease
Summary:        Rust crate "aws-smithy-schema"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:7442cb268338f0eb8278140a107c046756aa01093d8ef5e99628d34ae09c94f5
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.12.1
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.12.1
Requires:       crate(aws-smithy-types-1) >= 1.4.8
Requires:       crate(http-1/default) >= 1.3.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-schema"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
